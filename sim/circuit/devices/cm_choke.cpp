/**
 * @file cm_choke.cpp
 * @brief Four-terminal coupled two-winding Common-Mode Choke model for Nihil (kind "cm_choke").
 *
 * Physics and MNA formulation (C. R. Paul, "Introduction to Electromagnetic Compatibility", 2nd ed., Ch. 6 & 9;
 * coupled inductor companion stamps following Najm Ch. 5 [REF-003] / [REF-005]):
 *   Winding 1 (in1 -> out1): in1 -[dcr]- m1 -(L1 coupled with L2 || r_core || c_w)- out1
 *   Winding 2 (in2 -> out2): in2 -[dcr]- m2 -(L2 coupled with L1 || r_core || c_w)- out2
 *   Optional line-to-line inter-winding capacitance c_inter split equally (0.5 * c_inter)
 *   across (m1, m2) and (out1, out2) to capture high-frequency differential bypass.
 *
 * Coupled flux linkage equations (dot convention: currents i1 into in1->out1 and i2 into in2->out2
 * produce aiding flux in common mode, cancelling flux in differential mode):
 *   phi1 = L_cm * i1 + M * i2,   phi2 = M * i1 + L_cm * i2,   M = k * L_cm
 *   v(m1) - v(out1) = d(phi1)/dt = a0 * (L_cm * i1 + M * i2) + a1 * phi1_n + a2 * dphi1_n
 *   v(m2) - v(out2) = d(phi2)/dt = a0 * (M * i1 + L_cm * i2) + a1 * phi2_n + a2 * dphi2_n
 *
 * Because every reactive stamp is strictly linear and affine in IntegratorView::a0, Nihil's
 * AC small-signal sweep, Middlebrook interface stability analysis, and transient integrators
 * (Backward Euler, Trapezoidal, Gear-2) all operate directly on the exact coupled network.
 *
 * Model keys (JSON "model" object):
 *   l_cm      H, required, (0, 1e2]           Self-inductance per winding (common-mode inductance)
 *   k         dimensionless, required, [0, 0.999999]  Magnetic coupling factor (leakage per line = l_cm * (1 - k))
 *   dcr       ohm, required, [0, 1e6]         DC winding resistance per conductor
 *   r_core    ohm, optional, [0, 1e12]        Parallel ferrite core-loss damping resistance per winding (0 = lossless)
 *   c_w       F, optional, [0, 1e-3]          Parallel stray winding capacitance per winding (sets SRF)
 *   c_inter   F, optional, [0, 1e-3]          Total line-to-line inter-winding capacitance (split 50/50)
 *   i_rated   A, optional, (0, 1e5]           Continuous current rating per winding
 *   tc_max_c  degC, optional, [-273.15, 500]  Maximum case/winding temperature for thermal monitoring
 *   pins      object, optional                Pin mapping {"in1","out1","in2","out2"} (defaults to "1","2","3","4")
 *   tol/dist  optional                        Per-unit tolerance scaling l_cm
 *
 * Probes: I1, I2, I_cm (I1 + I2), I_dm (0.5 * (I1 - I2)), V_cm, P_cu, P_core.
 */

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
using detail::ToleranceSpec;
using detail::snap_get;
using detail::snap_put;

/**
 * @brief Locate a pin index by number or datasheet name (case-sensitive match).
 * @return index into pins vector, or -1 if absent.
 */
int find_pin_by_id(const std::vector<Pin>& pins, const std::string& id)
{
    for (size_t i = 0; i < pins.size(); ++i) {
        if (pins[i].number == id || pins[i].name == id) return static_cast<int>(i);
    }
    return -1;
}

/**
 * @brief Coupled 2-winding Common-Mode Choke device (kind "cm_choke").
 */
class CommonModeChoke final : public Device {
public:
    /**
     * @brief Parse and defensively validate all coupled choke parameters.
     */
    explicit CommonModeChoke(const DeviceFactoryArgs& a) : Device(a.ref)
    {
        ModelParams m(a.ref, a.json_model);

        // Required magnetic and DC winding parameters.
        l_cm_nom_ = m.number("l_cm", 0.0, 1e2, true);
        k_ = m.number("k", 0.0, 0.999999, false);
        dcr_ = m.number("dcr", 0.0, 1e6, false);

        // Optional high-frequency ferrite loss, winding capacitance, and thermal ratings.
        m.opt_number("r_core", 0.0, 1e12, &r_core_);
        m.opt_number("c_w", 0.0, 1e-3, &c_w_);
        m.opt_number("c_inter", 0.0, 1e-3, &c_inter_);
        m.opt_number("i_rated", 0.0, 1e5, &i_rated_, true);

        double tc_val = 0.0;
        if (m.opt_number("tc_max_c", -273.15, 500.0, &tc_val)) {
            thermal_.tc_max_c = tc_val;
        }

        // Optional explicit pin role map {"in1","out1","in2","out2"} for any KiCad footprint.
        if (m.has("pins")) {
            const auto& jp = m.raw().at("pins");
            if (!jp.is_object()) m.fail("pins", "must be an object mapping in1/out1/in2/out2 to pin numbers");
            for (const char* role : {"in1", "out1", "in2", "out2"}) {
                if (!jp.contains(role) || !jp.at(role).is_string()) {
                    m.fail("pins", std::string("missing string role '") + role + "'");
                }
                pin_roles_.emplace_back(role, jp.at(role).get<std::string>());
            }
        }

        tol_ = m.tolerance();
        l_cm_ = l_cm_nom_;
    }

    const char* kind() const override { return "cm_choke"; }

    /**
     * @brief Bind 4 terminals, allocate internal DCR nodes, 2 coupled flux branches,
     *        continuous flux/charge states, matrix sparsity pattern, and diagnostic probes.
     */
    void build(BuildContext& ctx) override
    {
        if (pins_.size() < 4) {
            throw Error(ref_, "kind cm_choke requires at least 4 pins (in1, out1, in2, out2)");
        }

        // Resolve pin indices either from explicit model.pins or standard 1/2/3/4 order.
        auto resolve_pin = [&](const char* role, const char* fallback_num) -> NodeId {
            std::string target = fallback_num;
            for (const auto& kv : pin_roles_) {
                if (kv.first == role) {
                    target = kv.second;
                    break;
                }
            }
            const int idx = find_pin_by_id(pins_, target);
            if (idx < 0) {
                throw Error(ref_, std::string("pin role '") + role + "' -> '" + target + "' not found on part");
            }
            return pins_[static_cast<size_t>(idx)].node;
        };

        in1_ = resolve_pin("in1", "1");
        out1_ = resolve_pin("out1", "2");
        in2_ = resolve_pin("in2", "3");
        out2_ = resolve_pin("out2", "4");

        // Allocate internal nodes behind DCR when winding resistance is non-zero.
        m1_ = in1_;
        m2_ = in2_;
        if (dcr_ > 0.0) {
            m1_ = ctx.alloc_internal_node("dcr1");
            m2_ = ctx.alloc_internal_node("dcr2");
            ctx.pattern(ctx.node_row(in1_), ctx.node_row(m1_));
            ctx.pattern(ctx.node_row(in2_), ctx.node_row(m2_));
        }

        // Allocate the two coupled inductor current branches (MNA unknowns).
        b1_ = ctx.alloc_branch("L1");
        b2_ = ctx.alloc_branch("L2");
        const int r1 = ctx.branch_row(b1_);
        const int r2 = ctx.branch_row(b2_);

        // Declare branch KCL / KVL entries and dense 2x2 mutual inductance block.
        ctx.pattern(ctx.node_row(m1_), r1);
        ctx.pattern(ctx.node_row(out1_), r1);
        ctx.pattern(ctx.node_row(m2_), r2);
        ctx.pattern(ctx.node_row(out2_), r2);
        ctx.pattern(r1, r1);
        ctx.pattern(r2, r2);
        ctx.pattern(r1, r2);
        ctx.pattern(r2, r1);

        // Declare parallel core-loss and stray winding capacitance sparsity entries.
        if (r_core_ > 0.0 || c_w_ > 0.0) {
            ctx.pattern(ctx.node_row(m1_), ctx.node_row(out1_));
            ctx.pattern(ctx.node_row(m2_), ctx.node_row(out2_));
        }
        if (c_inter_ > 0.0) {
            ctx.pattern(ctx.node_row(m1_), ctx.node_row(m2_));
            ctx.pattern(ctx.node_row(out1_), ctx.node_row(out2_));
        }

        // Allocate continuous state vector:
        //   [0, 1] = coupled magnetic fluxes (phi1, phi2) with voltage derivative tolerance
        //   [2, 3] = winding stray cap charges (when c_w > 0)
        //   [4, 5] = inter-winding cap charges (when c_inter > 0)
        n_states_ = 2 + (c_w_ > 0.0 ? 2 : 0) + (c_inter_ > 0.0 ? 2 : 0);
        ctx.alloc_state(n_states_, "flux_q", kRateAbstolNature);

        // Register diagnostic probes for conducted DM/CM current & loss inspection.
        for (const char* p : {"I1", "I2", "I_cm", "I_dm", "V_cm", "P_cu", "P_core"}) {
            ctx.probe(p);
        }
    }

    /**
     * @brief Stamp constant DC/linear MNA elements (DCR, R_core, and branch incidence).
     */
    void stamp_linear(Stamper& s) override
    {
        if (dcr_ > 0.0) {
            const double g_dcr = 1.0 / dcr_;
            s.g(in1_, m1_, g_dcr);
            s.g(in2_, m2_, g_dcr);
        }
        if (r_core_ > 0.0) {
            const double g_core = 1.0 / r_core_;
            s.g(m1_, out1_, g_core);
            s.g(m2_, out2_, g_core);
        }

        // Branch KCL (current leaves m_k, enters out_k) and KVL voltage difference.
        const int r1 = s.branch_row(b1_);
        const int r2 = s.branch_row(b2_);
        const int rm1 = s.node_row(m1_), ro1 = s.node_row(out1_);
        const int rm2 = s.node_row(m2_), ro2 = s.node_row(out2_);

        s.m(rm1, r1, 1.0);
        s.m(ro1, r1, -1.0);
        s.m(r1, rm1, 1.0);
        s.m(r1, ro1, -1.0);

        s.m(rm2, r2, 1.0);
        s.m(ro2, r2, -1.0);
        s.m(r2, rm2, 1.0);
        s.m(r2, ro2, -1.0);
    }

    /**
     * @brief Stamp reactive companion models (coupled L/M matrix + winding/inter-winding caps).
     *
     * Strictly affine in it.a0 so AC small-signal and loop-interface analyses succeed directly.
     */
    void stamp_reactive(Stamper& s, const IntegratorView& it, StateView st) override
    {
        const double l_self = l_cm_;
        const double m_mut = k_ * l_cm_;
        const int r1 = s.branch_row(b1_);
        const int r2 = s.branch_row(b2_);

        // Coupled flux branch equations: v1 - a0*(L*i1 + M*i2) = a1*phi1_n + a2*dphi1_n
        s.m(r1, r1, -it.a0 * l_self);
        s.m(r1, r2, -it.a0 * m_mut);
        s.rhs(r1, it.a1 * st.prev(0) + it.a2 * st.dprev(0));

        s.m(r2, r1, -it.a0 * m_mut);
        s.m(r2, r2, -it.a0 * l_self);
        s.rhs(r2, it.a1 * st.prev(1) + it.a2 * st.dprev(1));

        // Optional stray parallel winding capacitances (determines CM SRF).
        int idx = 2;
        if (c_w_ > 0.0) {
            s.g(m1_, out1_, it.a0 * c_w_);
            s.i(m1_, out1_, it.a1 * st.prev(idx) + it.a2 * st.dprev(idx));
            s.g(m2_, out2_, it.a0 * c_w_);
            s.i(m2_, out2_, it.a1 * st.prev(idx + 1) + it.a2 * st.dprev(idx + 1));
            idx += 2;
        }

        // Optional line-to-line inter-winding capacitance split equally across ports.
        if (c_inter_ > 0.0) {
            const double c_half = 0.5 * c_inter_;
            s.g(m1_, m2_, it.a0 * c_half);
            s.i(m1_, m2_, it.a1 * st.prev(idx) + it.a2 * st.dprev(idx));
            s.g(out1_, out2_, it.a0 * c_half);
            s.i(out1_, out2_, it.a1 * st.prev(idx + 1) + it.a2 * st.dprev(idx + 1));
        }
    }

    /**
     * @brief Device is strictly linear (constant L, M, DCR, R_core, C_w).
     */
    bool nonlinear() const override { return false; }

    /**
     * @brief Engine state pass after convergence: write exact fluxes and cap charges for LTE.
     */
    void load_nonlinear(Stamper& s, const Solution& x, const IntegratorView& it, StateView st) override
    {
        (void)s;
        (void)it;
        const double i1 = x.i(b1_);
        const double i2 = x.i(b2_);
        const double m_mut = k_ * l_cm_;

        st.now(0) = l_cm_ * i1 + m_mut * i2;
        st.now(1) = m_mut * i1 + l_cm_ * i2;

        int idx = 2;
        if (c_w_ > 0.0) {
            st.now(idx) = c_w_ * (x.v(m1_) - x.v(out1_));
            st.now(idx + 1) = c_w_ * (x.v(m2_) - x.v(out2_));
            idx += 2;
        }
        if (c_inter_ > 0.0) {
            const double c_half = 0.5 * c_inter_;
            st.now(idx) = c_half * (x.v(m1_) - x.v(m2_));
            st.now(idx + 1) = c_half * (x.v(out1_) - x.v(out2_));
        }
    }

    /**
     * @brief Record accepted winding currents and compute copper + ferrite core losses.
     */
    void accept(double t, const Solution& x, StateView st) override
    {
        (void)t;
        const double v1 = x.v(m1_) - x.v(out1_);
        const double v2 = x.v(m2_) - x.v(out2_);

        // Total terminal current into in1/in2 (through DCR if present, else branch + parallel paths).
        const double i_cw1 = (c_w_ > 0.0) ? st.dprev(2) : 0.0;
        const double i_cw2 = (c_w_ > 0.0) ? st.dprev(3) : 0.0;
        const double i_rc1 = (r_core_ > 0.0) ? (v1 / r_core_) : 0.0;
        const double i_rc2 = (r_core_ > 0.0) ? (v2 / r_core_) : 0.0;

        i1_last_ = (dcr_ > 0.0) ? ((x.v(in1_) - x.v(m1_)) / dcr_) : (x.i(b1_) + i_rc1 + i_cw1);
        i2_last_ = (dcr_ > 0.0) ? ((x.v(in2_) - x.v(m2_)) / dcr_) : (x.i(b2_) + i_rc2 + i_cw2);

        p_cu_last_ = dcr_ * (i1_last_ * i1_last_ + i2_last_ * i2_last_);
        p_core_last_ = (r_core_ > 0.0) ? ((v1 * v1 + v2 * v2) / r_core_) : 0.0;
        p_.push(p_cu_last_ + p_core_last_);
    }

    double power() const override { return p_.p_avg; }

    /**
     * @brief Answer diagnostic probes for conducted CM/DM current and power breakdown.
     */
    bool probe(const std::string& name, const Solution& x, double* out) const override
    {
        if (!out) return false;
        const double i1 = (dcr_ > 0.0) ? ((x.v(in1_) - x.v(m1_)) / dcr_) : i1_last_;
        const double i2 = (dcr_ > 0.0) ? ((x.v(in2_) - x.v(m2_)) / dcr_) : i2_last_;

        if (name == "I1") { *out = i1; return true; }
        if (name == "I2") { *out = i2; return true; }
        if (name == "I_cm") { *out = i1 + i2; return true; }
        if (name == "I_dm") { *out = 0.5 * (i1 - i2); return true; }
        if (name == "V_cm") { *out = 0.5 * ((x.v(in1_) - x.v(out1_)) + (x.v(in2_) - x.v(out2_))); return true; }
        if (name == "P_cu") { *out = p_cu_last_; return true; }
        if (name == "P_core") { *out = p_core_last_; return true; }
        return false;
    }

    void apply_tolerances(const std::vector<double>& u) override
    {
        if (tol_.declared && !u.empty()) l_cm_ = l_cm_nom_ * detail::tolerance_factor(tol_, u[0]);
    }

    int tolerance_count() const override { return tol_.declared ? 1 : 0; }

    void serialize(SnapshotWriter& w) const override
    {
        snap_put(w, p_.p_last);
        snap_put(w, p_.p_avg);
        snap_put(w, p_.have);
        snap_put(w, l_cm_);
        snap_put(w, i1_last_);
        snap_put(w, i2_last_);
        snap_put(w, p_cu_last_);
        snap_put(w, p_core_last_);
    }

    bool deserialize(SnapshotReader& r) override
    {
        return snap_get(r, &p_.p_last) && snap_get(r, &p_.p_avg) && snap_get(r, &p_.have) &&
               snap_get(r, &l_cm_) && snap_get(r, &i1_last_) && snap_get(r, &i2_last_) &&
               snap_get(r, &p_cu_last_) && snap_get(r, &p_core_last_) && finite(l_cm_) && l_cm_ > 0.0;
    }

private:
    double l_cm_nom_ = 0.0;     /**< Nominal inductance per winding, H */
    double l_cm_ = 0.0;         /**< Tolerance-drawn inductance per winding, H */
    double k_ = 0.995;          /**< Mutual coupling factor in [0, 0.999999] */
    double dcr_ = 0.0;          /**< Winding DC resistance per conductor, ohm */
    double r_core_ = 0.0;       /**< Parallel ferrite loss damping resistance per winding, ohm */
    double c_w_ = 0.0;          /**< Parallel stray capacitance per winding, F */
    double c_inter_ = 0.0;      /**< Line-to-line inter-winding capacitance, F */
    double i_rated_ = 0.0;      /**< Rated continuous current per winding, A */
    ToleranceSpec tol_;
    std::vector<std::pair<std::string, std::string>> pin_roles_;

    NodeId in1_ = kInvalidNode, out1_ = kInvalidNode;
    NodeId in2_ = kInvalidNode, out2_ = kInvalidNode;
    NodeId m1_ = kInvalidNode, m2_ = kInvalidNode;
    BranchId b1_ = kInvalidBranch, b2_ = kInvalidBranch;
    int n_states_ = 2;

    double i1_last_ = 0.0, i2_last_ = 0.0;
    double p_cu_last_ = 0.0, p_core_last_ = 0.0;
    StepPower p_;
};

std::unique_ptr<Device> make_cm_choke(const DeviceFactoryArgs& a)
{
    return std::make_unique<CommonModeChoke>(a);
}

}  // namespace

HIL_CIRCUIT_REGISTER_DEVICE(cm_choke, make_cm_choke)

}  // namespace hil::circuit
