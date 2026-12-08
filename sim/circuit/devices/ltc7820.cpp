/**
 * @file ltc7820.cpp
 * @brief Analog Devices LTC7820 2:1 Fixed-Ratio Switched-Capacitor Controller model for Nihil (kind "ltc7820").
 *
 * Physics and architecture (Analog Devices LTC7820 Datasheet Rev. C [REF-001]; DC2543B User Guide [REF-002]):
 *   Drives four external N-channel power MOSFETs (Q1..Q4) arranged in a 2:1 charge-pump divider stack:
 *     - Q1 (VIN  -> SW1): floating gate TG1 referenced to SW1 (active in Phase A)
 *     - Q2 (SW1  -> VOUT): floating gate BG1 referenced to VOUT (active in Phase B)
 *     - Q3 (VOUT -> SW2): floating gate TG2 referenced to SW2 (active in Phase A)
 *     - Q4 (SW2  -> GND): ground-referenced gate BG2 referenced to GND (active in Phase B)
 *
 * Dual fidelity (matches Nihil converter conventions):
 *   1. Switching fidelity ("switching", fidelity = 1):
 *      Generates non-overlapping 50% duty trapezoidal gate drives referenced to each MOSFET's
 *      floating source node (V_gs = V_drv when ON, 0 V during dead time and OFF phase) with exact
 *      MNA breakpoints at every edge corner (8 corners per period) and slew-controlled rise/fall
 *      times through finite gate-driver resistance r_drv_hi / r_drv_lo. Supports arbitrary phase
 *      offset in [0, 1) for 2-phase / 3-phase interleaved 40A bus architectures!
 *   2. Averaged fidelity ("averaged", fidelity = 0):
 *      Holds all four external MOSFET gates quietly at 0 V V_gs (zero switching edges, strictly
 *      at rest!) and stamps the exact symmetric linear 2:1 switched-capacitor transformer with
 *      equivalent output resistance r_eq_avg between (vin, vout, gnd). Strictly time-invariant
 *      and linear so Nihil's `dc_op`, `ac` small-signal transfer, `loop ... interface` Middlebrook
 *      input-filter stability, and long thermal-soak scenarios run natively without edge refusal!
 *
 * Thermal coupling:
 *   Accounts for quiescent bias power (V_in * i_q) plus internal INTVCC linear-regulator gate-drive
 *   drop ((V_in - v_drv) * I_gate_avg) and driver output stage I^2*R dissipation, passed to Nihil's
 *   2-D thermal grid via power().
 *
 * Model keys (JSON "model" object):
 *   f_sw        Hz, required, (1e3, 2e6]      Switching frequency (LTC7820: 100 kHz - 1 MHz)
 *   t_dead_s    s, required, [1e-9, 2e-6]     Non-overlap dead time between Phase A and Phase B
 *   v_drv       V, optional, [3.0, 12.0]      Gate drive voltage (default 5.6 V, LTC7820 INTVCC typ [REF-001])
 *   t_rise_s    s, optional, [1e-9, 5e-7]     Gate command rise time (default 15 ns)
 *   t_fall_s    s, optional, [1e-9, 5e-7]     Gate command fall time (default 12 ns)
 *   r_drv_hi    ohm, optional, [0.1, 1e3]     Gate driver pull-up output resistance (default 2.0 ohm)
 *   r_drv_lo    ohm, optional, [0.1, 1e3]     Gate driver pull-down output resistance (default 1.0 ohm)
 *   r_eq_avg    ohm, optional, [1e-4, 1e3]    Equivalent 2:1 output resistance in averaged mode (default 0.025 ohm)
 *   uvlo_on     V, optional, [1.0, 60.0]      VIN rising UVLO threshold (default 4.5 V)
 *   uvlo_off    V, optional, [1.0, 60.0]      VIN falling UVLO threshold (default 4.0 V)
 *   i_q         A, optional, [0, 0.1]         Controller quiescent supply current (default 3.5 mA)
 *   qg_total_c  C, optional, [0, 1e-5]        Total gate charge per cycle (4 * Qg_fet) drawn from EXTVCC/VIN
 *   extvcc_vout 0/1, optional                 1 (default): draw gate-drive current from VOUT when VOUT >= 6.5 V (7820fc Note 7)
 *   phase       [0, 1), optional              Switching phase offset fraction for interleaved operation (default 0.0)
 *   fidelity    string, optional              "switching" (default) or "averaged"
 *   pins        object, optional              Map {"vin","gnd","vout","sw1","sw2","tg1","bg1","tg2","bg2",...}
 *
 * Probes: v_in, v_out, i_avg, enabled, uvlo_ok, fidelity_run, p_ic, v_cmd_a, v_cmd_b.
 * Settables: fidelity (0=averaged, 1=switching), enable (0/1), fault.ocp (0/1).
 */

#include <algorithm>
#include <cmath>
#include <memory>
#include <string>
#include <utility>
#include <vector>

#include "hil_circuit/device.hpp"
#include "model_util.hpp"
#include "solver_internal.hpp"

namespace hil::circuit {
namespace {

using detail::ModelParams;
using detail::StepPower;
using detail::snap_get;
using detail::snap_put;

/**
 * @brief Find pin index matching either pin number or datasheet pin name.
 */
int find_pin_index_ltc(const std::vector<Pin>& pins, const std::string& id)
{
    for (size_t i = 0; i < pins.size(); ++i) {
        if (pins[i].number == id || pins[i].name == id) return static_cast<int>(i);
    }
    return -1;
}

/**
 * @brief Evaluate a piecewise-linear trapezoidal gate command in [0, v_drv] on one period [0, T).
 *
 * Active pulse window [t_start, t_stop] inside [0, T):
 *   - rises linearly from 0 to v_drv over [t_start, t_start + t_r]
 *   - holds v_drv over [t_start + t_r, t_stop - t_f]
 *   - falls linearly from v_drv to 0 over [t_stop - t_f, t_stop]
 *   - holds 0 elsewhere.
 */
double eval_trap_window(double tau, double t_start, double t_stop, double t_r, double t_f, double v_drv)
{
    if (tau <= t_start || tau >= t_stop) return 0.0;
    if (t_r > 0.0 && tau < t_start + t_r) {
        return v_drv * (tau - t_start) / t_r;
    }
    if (t_f > 0.0 && tau > t_stop - t_f) {
        return v_drv * (t_stop - tau) / t_f;
    }
    return v_drv;
}

/**
 * @brief Analog Devices LTC7820 2:1 Switched-Capacitor Controller device (kind "ltc7820").
 */
class Ltc7820Controller final : public Device {
public:
    explicit Ltc7820Controller(const DeviceFactoryArgs& a) : Device(a.ref)
    {
        ModelParams m(a.ref, a.json_model);

        // Required switching frequency and non-overlap dead time.
        f_sw_ = m.number("f_sw", 1e3, 2e6, true);
        t_dead_ = m.number("t_dead_s", 1e-9, 2e-6, false);

        const double period = 1.0 / f_sw_;
        if (2.0 * t_dead_ >= 0.8 * period) {
            m.fail("t_dead_s", "2 * t_dead_s must be well below switching period 1 / f_sw");
        }

        // Optional gate-drive, averaged impedance, UVLO, and thermal parameters with logged defaults.
        if (!m.opt_number("v_drv", 3.0, 12.0, &v_drv_)) {
            v_drv_ = 5.6;
            detail::note_default(ref_, "v_drv not declared: 5.6 V (LTC7820 INTVCC typ 7820fc [REF-001])");
        }
        if (!m.opt_number("t_rise_s", 1e-9, 5e-7, &t_rise_)) {
            t_rise_ = 15e-9;
            detail::note_default(ref_, "t_rise_s not declared: 15 ns");
        }
        if (!m.opt_number("t_fall_s", 1e-9, 5e-7, &t_fall_)) {
            t_fall_ = 12e-9;
            detail::note_default(ref_, "t_fall_s not declared: 12 ns");
        }
        if (!m.opt_number("r_drv_hi", 0.1, 1e3, &r_drv_hi_)) {
            r_drv_hi_ = 2.0;
            detail::note_default(ref_, "r_drv_hi not declared: 2.0 ohm");
        }
        if (!m.opt_number("r_drv_lo", 0.1, 1e3, &r_drv_lo_)) {
            r_drv_lo_ = 1.0;
            detail::note_default(ref_, "r_drv_lo not declared: 1.0 ohm");
        }
        if (!m.opt_number("r_eq_avg", 1e-4, 1e3, &r_eq_avg_)) {
            r_eq_avg_ = 0.025;
            detail::note_default(ref_, "r_eq_avg not declared: 25 mohm (averaged 2:1 R_eq)");
        }
        if (!m.opt_number("uvlo_on", 1.0, 60.0, &uvlo_on_)) {
            uvlo_on_ = 4.5;
        }
        if (!m.opt_number("uvlo_off", 1.0, 60.0, &uvlo_off_)) {
            uvlo_off_ = 4.0;
        }
        if (uvlo_off_ > uvlo_on_) {
            m.fail("uvlo_off", "must be <= uvlo_on");
        }
        m.opt_number("i_q", 0.0, 0.1, &i_q_);
        m.opt_number("qg_total_c", 0.0, 1e-5, &qg_total_c_);
        int extvcc_flag = 1;
        if (m.opt_flag("extvcc_vout", &extvcc_flag)) {
            extvcc_vout_ = (extvcc_flag != 0);
        }
        m.opt_number("phase", 0.0, 0.999999, &phase_);

        std::string fid = "switching";
        if (m.opt_string("fidelity", &fid)) {
            if (fid == "switching") switching_ = true;
            else if (fid == "averaged") switching_ = false;
            else m.fail("fidelity", "must be \"switching\" or \"averaged\"");
        } else {
            switching_ = true;
        }

        // Clamp rise/fall times so they never exceed the half-cycle conduction window.
        const double half_active = 0.5 * period - t_dead_;
        if (t_rise_ + t_fall_ > 0.9 * half_active) {
            const double scale = (0.9 * half_active) / (t_rise_ + t_fall_);
            t_rise_ *= scale;
            t_fall_ *= scale;
        }

        // Read optional explicit pin mapping object.
        if (m.has("pins")) {
            const auto& jp = m.raw().at("pins");
            if (!jp.is_object()) m.fail("pins", "must be a JSON object mapping pin roles to pin numbers/names");
            for (auto it = jp.begin(); it != jp.end(); ++it) {
                if (!it.value().is_string()) m.fail("pins", "all pin role values must be strings");
                pin_roles_.emplace_back(it.key(), it.value().get<std::string>());
            }
        }
    }

    const char* kind() const override { return "ltc7820"; }

    /**
     * @brief Resolve power, switch-node, and floating gate pins; declare MNA sparsity pattern.
     */
    void build(BuildContext& ctx) override
    {
        auto resolve_role = [&](const char* role, const char* default_name, bool required) -> NodeId {
            // Check explicit model.pins first, then fall back to datasheet pin name.
            for (const auto& kv : pin_roles_) {
                if (kv.first == role) {
                    const int idx = find_pin_index_ltc(pins_, kv.second);
                    if (idx < 0) {
                        throw Error(ref_, std::string("model.pins.") + role + " -> '" + kv.second + "' not found");
                    }
                    return pins_[static_cast<size_t>(idx)].node;
                }
            }
            const int idx_def = find_pin_index_ltc(pins_, default_name);
            if (idx_def >= 0) return pins_[static_cast<size_t>(idx_def)].node;
            if (required) {
                throw Error(ref_, std::string("required pin role '") + role + "' (" + default_name + ") not found");
            }
            return kInvalidNode;
        };

        vin_ = resolve_role("vin", "VIN", true);
        gnd_ = resolve_role("gnd", "GND", true);
        vout_ = resolve_role("vout", "VOUT", true);
        sw1_ = resolve_role("sw1", "SW1", true);
        sw2_ = resolve_role("sw2", "SW2", true);
        tg1_ = resolve_role("tg1", "TG1", true);
        bg1_ = resolve_role("bg1", "BG1", true);
        tg2_ = resolve_role("tg2", "TG2", true);
        bg2_ = resolve_role("bg2", "BG2", true);
        run_ = resolve_role("run", "RUN", false);

        // Declare floating gate driver conductances (each gate referenced to its own MOSFET source).
        ctx.pattern(ctx.node_row(tg1_), ctx.node_row(sw1_));
        ctx.pattern(ctx.node_row(bg1_), ctx.node_row(vout_));
        ctx.pattern(ctx.node_row(tg2_), ctx.node_row(sw2_));
        ctx.pattern(ctx.node_row(bg2_), ctx.node_row(gnd_));
        ctx.pattern(ctx.node_row(vin_), ctx.node_row(gnd_));
        ctx.pattern(ctx.node_row(vout_), ctx.node_row(gnd_));
        // Averaged-mode C_FLY high-Z DC bias ties (1 Mohm; zero artificial AC damping).
        ctx.pattern(ctx.node_row(sw1_), ctx.node_row(vout_));
        ctx.pattern(ctx.node_row(sw2_), ctx.node_row(gnd_));
        if (run_ != kInvalidNode) ctx.pattern(ctx.node_row(run_), ctx.node_row(gnd_));

        // Allocate averaged-mode 2:1 transformer branch so fidelity can switch cleanly at runtime.
        br_avg_ = ctx.alloc_branch("avg_2to1");
        const int rk = ctx.branch_row(br_avg_);
        ctx.pattern(rk, rk);
        ctx.pattern(ctx.node_row(vin_), rk);
        ctx.pattern(ctx.node_row(vout_), rk);
        ctx.pattern(ctx.node_row(gnd_), rk);

        // Register diagnostic probes and runtime settables.
        for (const char* p : {"v_in", "v_out", "i_avg", "enabled", "uvlo_ok", "fidelity_run", "p_ic", "v_cmd_a", "v_cmd_b"}) {
            ctx.probe(p);
        }
        ctx.settable("fidelity");
        ctx.settable("enable");
        ctx.settable("fault.ocp");
    }

    /**
     * @brief Always nonlinear because switching gate outputs vary with time and UVLO/enable state;
     *        in averaged fidelity with static enable/UVLO, stamps are strictly linear & constant!
     */
    bool nonlinear() const override { return true; }

    /**
     * @brief Stamp floating gate drivers (switching mode) OR linear 2:1 transformer (averaged mode).
     */
    void load_nonlinear(Stamper& s, const Solution& x, const IntegratorView& it, StateView st) override
    {
        (void)st;
        const double v_in = x.v(vin_) - x.v(gnd_);
        const bool run_ok = (run_ == kInvalidNode) || run_ok_;
        // Use committed discrete hysteresis state uvlo_ok_ (updated in accept()) so
        // Newton iterations never chatter across a discontinuous UVLO threshold.
        // During DC operating point (dt == 0), allow the averaged transformer to stay active.
        const bool active = enable_ && !fault_ocp_ && run_ok && ((it.dt == 0.0) || uvlo_ok_);

        // Quiescent current sink from VIN to GND (smoothly tapered over [0, 1 V] so Newton
        // never sees a step discontinuity during uic cold-start).
        if (i_q_ > 0.0 && v_in > 0.0) {
            if (v_in < 1.0) {
                s.g(vin_, gnd_, i_q_);
            } else {
                s.i(vin_, gnd_, i_q_);
            }
        }

        // Real gate-drive bias supply current I_gate = Q_g_total * f_sw drawn directly in MNA
        // from VOUT (when EXTVCC->VLOW active, LTC7820 7820fc Note 7) else VIN, so terminal
        // P_out / P_in includes 100% of controller + INTVCC gate-drive dissipation!
        // Use committed hysteretic extvcc_active_ during transient (updated only in accept())
        // so live Newton iterates never chatter across the 6.5 V switchover threshold.
        const double v_out_now = x.v(vout_) - x.v(gnd_);
        const double i_gate_avg = (active && qg_total_c_ > 0.0) ? (qg_total_c_ * f_sw_) : 0.0;
        if (i_gate_avg > 0.0) {
            const bool use_extvcc = (it.dt == 0.0)
                ? (extvcc_vout_ && (v_out_now >= 6.5))
                : (extvcc_vout_ && extvcc_active_);
            if (use_extvcc) {
                if (v_out_now > 0.0) {
                    if (v_out_now < 1.0) {
                        s.g(vout_, gnd_, i_gate_avg);
                    } else {
                        s.i(vout_, gnd_, i_gate_avg);
                    }
                }
            } else if (v_in > 0.0) {
                if (v_in < 1.0) {
                    s.g(vin_, gnd_, i_gate_avg);
                } else {
                    s.i(vin_, gnd_, i_gate_avg);
                }
            }
        }

        const int rk = s.branch_row(br_avg_);
        const int r_vin = s.node_row(vin_);
        const int r_vout = s.node_row(vout_);
        const int r_gnd = s.node_row(gnd_);

        if (!switching_) {
            // ---- Averaged fidelity: hold all 4 MOSFET gates cleanly OFF (0 V Vgs through r_drv_lo)
            //      so external discrete MOSFETs stay off without switching edges, bias C_FLY via
            //      1 Mohm high-Z ties (zero artificial AC/Middlebrook damping!), and stamp the
            //      symmetric linear 2:1 switched-capacitor transformer branch!
            const double g_lo = 1.0 / r_drv_lo_;
            s.g(tg1_, sw1_, g_lo);
            s.g(bg1_, vout_, g_lo);
            s.g(tg2_, sw2_, g_lo);
            s.g(bg2_, gnd_, g_lo);
            // High-impedance (1 Mohm) DC bias ties keep floating switch nodes at V(C_FLY)=VOUT
            // without introducing artificial positive damping into Middlebrook AC sweeps.
            s.g(sw1_, vout_, 1e-6);
            s.g(sw2_, gnd_, 1e-6);

            if (active) {
                // Symmetric 2:1 ideal transformer + series r_eq_avg_:
                //   KCL: +0.5*i_avg leaves vin, -1.0*i_avg leaves vout, +0.5*i_avg leaves gnd
                //   KVL: 0.5*(V_vin - V_gnd) - (V_vout - V_gnd) - r_eq_avg * i_avg = 0
                s.m(r_vin, rk, 0.5);
                s.m(r_vout, rk, -1.0);
                s.m(r_gnd, rk, 0.5);
                s.m(rk, r_vin, 0.5);
                s.m(rk, r_vout, -1.0);
                s.m(rk, r_gnd, 0.5);
                s.m(rk, rk, -r_eq_avg_);
            } else {
                // Disabled: force averaged branch current to zero cleanly.
                s.m(rk, rk, 1.0);
            }
            return;
        }

        // ---- Switching fidelity: averaged branch is inactive (i_avg = 0), and all four floating
        //      gate drivers follow the exact non-overlapping Phase A / Phase B waveforms!
        s.m(rk, rk, 1.0);

        double v_a = 0.0;
        double v_b = 0.0;
        if (active) {
            eval_phase_commands(it.t, &v_a, &v_b);
        }

        // Stamp Norton equivalent floating gate drivers:
        //   When commanding high (> 0.5*v_drv) use r_drv_hi; when pulling low use r_drv_lo.
        const double g_a = 1.0 / ((v_a > 0.5 * v_drv_) ? r_drv_hi_ : r_drv_lo_);
        const double g_b = 1.0 / ((v_b > 0.5 * v_drv_) ? r_drv_hi_ : r_drv_lo_);

        // Phase A drives Q1 (tg1 ref sw1) and Q3 (tg2 ref sw2).
        s.g(tg1_, sw1_, g_a);
        s.i(sw1_, tg1_, g_a * v_a);
        s.g(tg2_, sw2_, g_a);
        s.i(sw2_, tg2_, g_a * v_a);

        // Phase B drives Q2 (bg1 ref vout) and Q4 (bg2 ref gnd).
        s.g(bg1_, vout_, g_b);
        s.i(vout_, bg1_, g_b * v_b);
        s.g(bg2_, gnd_, g_b);
        s.i(gnd_, bg2_, g_b * v_b);
    }

    /**
     * @brief Report the exact next trapezoidal gate edge corner in switching fidelity;
     *        returns +inf in averaged fidelity so AC / loop-interface analyses see a circuit at rest!
     */
    double next_breakpoint(double t_now) const override
    {
        if (!switching_ || !enable_ || fault_ocp_) return 1e300;
        const double T = 1.0 / f_sw_;
        const double shift = phase_ * T;
        // Compute current cycle index relative to phase shift.
        const double t_rel = t_now - shift;
        const double k_base = std::floor(t_rel / T);

        // 8 corner offsets within one period [0, T):
        //   Phase A: [0, 0.5*T - t_dead] with rise t_rise_ and fall t_fall_
        //   Phase B: [0.5*T, T - t_dead] with rise t_rise_ and fall t_fall_
        const double a_end = 0.5 * T - t_dead_;
        const double b_start = 0.5 * T;
        const double b_end = T - t_dead_;
        const double offsets[8] = {
            0.0,
            t_rise_,
            a_end - t_fall_,
            a_end,
            b_start,
            b_start + t_rise_,
            b_end - t_fall_,
            b_end,
        };

        // Find the smallest corner strictly ahead of t_now (with 1e-13 s guard against rounding).
        const double eps = 1e-13;
        double best = 1e300;
        for (int cyc = 0; cyc <= 1; ++cyc) {
            const double t0 = shift + (k_base + static_cast<double>(cyc)) * T;
            for (double off : offsets) {
                const double tc = t0 + off;
                if (tc > t_now + eps && tc < best) {
                    best = tc;
                }
            }
        }
        return best;
    }

    /**
     * @brief Commit UVLO hysteresis state and compute IC quiescent + INTVCC gate-drive dissipation.
     */
    void accept(double t, const Solution& x, StateView st) override
    {
        (void)st;
        const double v_in = x.v(vin_) - x.v(gnd_);
        const double v_out = x.v(vout_) - x.v(gnd_);
        uvlo_ok_ = uvlo_ok_ ? (v_in >= uvlo_off_) : (v_in >= uvlo_on_);
        run_ok_ = (run_ == kInvalidNode) || ((x.v(run_) - x.v(gnd_)) >= 1.2);
        // Hysteretic EXTVCC switchover (6.7 V rising / 6.3 V falling, LTC7820 7820fc p. 3).
        extvcc_active_ = extvcc_vout_ && (extvcc_active_ ? (v_out >= 6.3) : (v_out >= 6.7));
        const bool active = enable_ && !fault_ocp_ && run_ok_ && uvlo_ok_;

        if (switching_ && active) {
            eval_phase_commands(t, &v_cmd_a_last_, &v_cmd_b_last_);
        } else {
            v_cmd_a_last_ = 0.0;
            v_cmd_b_last_ = 0.0;
        }

        // Quiescent loss + internal INTVCC/EXTVCC LDO gate-drive dissipation matching MNA draw.
        double p_now = std::max(0.0, v_in) * i_q_;
        if (active && qg_total_c_ > 0.0) {
            const double i_gate_avg = qg_total_c_ * f_sw_;
            const double v_sup = extvcc_active_ ? std::max(0.0, v_out) : std::max(0.0, v_in);
            // Total supply power drawn for gate drive is V_sup * I_gate_avg (EXTVCC halves LDO drop).
            p_now += v_sup * i_gate_avg;
        }
        // In averaged mode, include conduction loss represented by r_eq_avg_ separately via i_avg.
        if (!switching_ && active) {
            const double i_avg = x.i(br_avg_);
            p_now += r_eq_avg_ * i_avg * i_avg;
        }
        p_.push(p_now);
    }

    double power() const override { return p_.p_avg; }

    bool probe(const std::string& name, const Solution& x, double* out) const override
    {
        if (!out) return false;
        if (name == "v_in") { *out = x.v(vin_) - x.v(gnd_); return true; }
        if (name == "v_out") { *out = x.v(vout_) - x.v(gnd_); return true; }
        if (name == "i_avg") { *out = x.i(br_avg_); return true; }
        if (name == "enabled") { *out = (enable_ && !fault_ocp_ && uvlo_ok_) ? 1.0 : 0.0; return true; }
        if (name == "uvlo_ok") { *out = uvlo_ok_ ? 1.0 : 0.0; return true; }
        if (name == "fidelity_run") { *out = switching_ ? 1.0 : 0.0; return true; }
        if (name == "p_ic") { *out = p_.p_avg; return true; }
        if (name == "v_cmd_a") { *out = v_cmd_a_last_; return true; }
        if (name == "v_cmd_b") { *out = v_cmd_b_last_; return true; }
        return false;
    }

    bool set(const std::string& name, double value) override
    {
        if (!finite(value)) return false;
        if (name == "fidelity") {
            switching_ = (value >= 0.5);
            return true;
        }
        if (name == "enable") {
            enable_ = (value >= 0.5);
            return true;
        }
        if (name == "fault.ocp") {
            fault_ocp_ = (value >= 0.5);
            return true;
        }
        return false;
    }

    void serialize(SnapshotWriter& w) const override
    {
        snap_put(w, p_.p_last);
        snap_put(w, p_.p_avg);
        snap_put(w, p_.have);
        snap_put(w, switching_);
        snap_put(w, enable_);
        snap_put(w, fault_ocp_);
        snap_put(w, uvlo_ok_);
        snap_put(w, run_ok_);
        snap_put(w, extvcc_active_);
        snap_put(w, v_cmd_a_last_);
        snap_put(w, v_cmd_b_last_);
    }

    bool deserialize(SnapshotReader& r) override
    {
        return snap_get(r, &p_.p_last) && snap_get(r, &p_.p_avg) && snap_get(r, &p_.have) &&
               snap_get(r, &switching_) && snap_get(r, &enable_) && snap_get(r, &fault_ocp_) &&
               snap_get(r, &uvlo_ok_) && snap_get(r, &run_ok_) && snap_get(r, &extvcc_active_) &&
               snap_get(r, &v_cmd_a_last_) && snap_get(r, &v_cmd_b_last_);
    }

private:
    /**
     * @brief Compute non-overlapping Phase A and Phase B floating gate commands at time t.
     */
    void eval_phase_commands(double t, double* v_a, double* v_b) const
    {
        const double T = 1.0 / f_sw_;
        const double shift = phase_ * T;
        // Wrap time modulo T cleanly into [0, T), even for t < shift.
        double tau = std::fmod(t - shift, T);
        if (tau < 0.0) tau += T;

        *v_a = eval_trap_window(tau, 0.0, 0.5 * T - t_dead_, t_rise_, t_fall_, v_drv_);
        *v_b = eval_trap_window(tau, 0.5 * T, T - t_dead_, t_rise_, t_fall_, v_drv_);
    }

    double f_sw_ = 200e3;
    double t_dead_ = 45e-9;
    double v_drv_ = 5.6;
    double t_rise_ = 15e-9;
    double t_fall_ = 12e-9;
    double r_drv_hi_ = 2.0;
    double r_drv_lo_ = 1.0;
    double r_eq_avg_ = 0.025;
    double uvlo_on_ = 4.5;
    double uvlo_off_ = 4.0;
    double i_q_ = 3.5e-3;
    double qg_total_c_ = 0.0;
    bool extvcc_vout_ = true;
    double phase_ = 0.0;

    bool switching_ = true;
    bool enable_ = true;
    bool fault_ocp_ = false;
    bool uvlo_ok_ = true;
    bool run_ok_ = true;
    bool extvcc_active_ = false;

    std::vector<std::pair<std::string, std::string>> pin_roles_;
    NodeId vin_ = kInvalidNode, gnd_ = kInvalidNode, vout_ = kInvalidNode;
    NodeId sw1_ = kInvalidNode, sw2_ = kInvalidNode;
    NodeId tg1_ = kInvalidNode, bg1_ = kInvalidNode, tg2_ = kInvalidNode, bg2_ = kInvalidNode;
    NodeId run_ = kInvalidNode;
    BranchId br_avg_ = kInvalidBranch;

    double v_cmd_a_last_ = 0.0, v_cmd_b_last_ = 0.0;
    StepPower p_;
};

std::unique_ptr<Device> make_ltc7820(const DeviceFactoryArgs& a)
{
    return std::make_unique<Ltc7820Controller>(a);
}

}  // namespace

HIL_CIRCUIT_REGISTER_DEVICE(ltc7820, make_ltc7820)

}  // namespace hil::circuit
