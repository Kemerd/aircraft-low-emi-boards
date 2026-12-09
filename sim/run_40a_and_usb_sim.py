"""
Native Nihil Simulation Suite for:
  - Priority #2: 40 A @ 12-14 V (560 W) Single-Controller Dual-FET-Parallel LTC7820 Bus Converter (BOM_40A_BUS.json)
  - Priority #3: Companion Ultra-Low-EMI QC 2.0/3.0 USB-C Charger (USB_CHARGER_BOM.json)
                 including 1 m USB-C cable VHF COM (118-137 MHz) antenna radiation check
                 and back-conducted EMI impact on the 14 V & 28 V aircraft buses!

100% Native Nihil Engine (`hil_circuit_run.exe` + compiled `cm_choke`/`ltc7820` module).
Multi-threaded execution across independent Nihil scenarios for fast turnaround.
"""

from __future__ import annotations

import concurrent.futures
import csv
import json
import math
import time
from pathlib import Path
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from __init__ import configure_windows_utf8
from emi_postprocess import (
    APPLE_PALETTE,
    apply_apple_plot_style,
    cm_current_to_harness_efield_1m,
    extract_nihil_ac_curve,
    load_nihil_trace_csv,
    shade_aviation_bands,
)
from limits_standards import (
    amps_to_dbua,
    audit_band_margins,
    composite_aviation_radiated_limit_dbuv_m,
    do160g_conducted_limit_dbua,
    do160g_radiated_limit_dbuv_m,
    efield_to_dbuv_m,
    volts_to_dbuv,
)
from nihil_emi_bench import (
    BOM_SPEC_10A_PATH,
    BOM_SPEC_40A_PATH,
    PROJECT_ROOT,
    ConverterBenchParams,
    _append_lisn_5uh,
    _part_2pin,
    build_bom_10a_netlist,
    ensure_project_module,
    run_nihil_circuit,
)

configure_windows_utf8()

WORK_DIR = PROJECT_ROOT / ".tmp" / "sim_40a_usb"
OUT_DATA_DIR = PROJECT_ROOT / "docs" / "data" / "emi_sim"
USB_BOM_PATH = PROJECT_ROOT / "docs" / "usb_charger" / "USB_CHARGER_BOM.json"


def _write_json(path: Path, obj: Any) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2), encoding="utf-8")
    return path


def _write_text(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _trap_env(
    freqs_hz: np.ndarray,
    amp_pp: float,
    f_sw_hz: float,
    duty: float,
    t_edge_s: float,
    ssfm_spread_frac: float = 0.0,
) -> np.ndarray:
    """
    Fourier upper envelope of a periodic trapezoidal switching waveform anchored
    to the Nihil switching trace. Below the lowest switching fundamental
    `f_min_fund = f_sw * (1 - 0.5 * ssfm_spread_frac)`, a periodic switching
    converter has no switching harmonics (only control-loop/thermal noise), so
    sub-fundamental bins roll off steeply instead of injecting phantom energy!
    """
    tau = duty / f_sw_hz
    f1 = 1.0 / (math.pi * max(tau, 1e-12))
    f2 = 1.0 / (math.pi * max(t_edge_s, 1e-12))
    env = (2.0 * amp_pp * duty) / (np.sqrt(1.0 + (freqs_hz / f1) ** 2) * np.sqrt(1.0 + (freqs_hz / f2) ** 2))
    f_fund = f_sw_hz * max(0.5, 1.0 - 0.5 * ssfm_spread_frac)
    sub_mask = freqs_hz < f_fund
    if np.any(sub_mask):
        # Smooth -60 dB/dec sub-fundamental rolloff below the lowest switching harmonic.
        env = env.copy()
        env[sub_mask] *= (freqs_hz[sub_mask] / f_fund) ** 3
    return env


# =============================================================================
# Priority #2: 40 A Bus Converter (Single LTC7820 + 2x Parallel BSC027N06LS5)
# =============================================================================
def build_40a_params() -> ConverterBenchParams:
    """Build exact 40 A bus converter parameters directly from `BOM_40A_BUS.json`."""
    base = ConverterBenchParams.from_bom_spec_10a(BOM_SPEC_10A_PATH)
    d40 = json.loads(BOM_SPEC_40A_PATH.read_text(encoding="utf-8"))
    s40 = d40["system_specs"]
    # Exact BOM_40A_BUS scaling: 2x parallel BSC027N06LS5/leg (half Rds, 2x Cgs/Cgd/Qg),
    # 32x 10 uF C_FLY (246 uF eff), 1x 7448053201 IN (0.9 mH, 1.1 mOhm) & 2x parallel OUT (0.45 mH, 0.55 mOhm),
    # 2x parallel PLT10HH101150PNL IN & OUT, 1x XAL1010-102ME IN & 2x parallel OUT,
    # 2x parallel IPB020N10N5LF + 2x BSC040N10NS5 + 1.75 mOhm sense IN (~4.75 mOhm),
    # LM5069MM-2 + 2x parallel IPB020N10N5LF + 1.1 mOhm sense OUT (~2.1 mOhm)!
    return ConverterBenchParams(**{
        **base.__dict__,
        "design_name": d40["board_id"],
        "source_label": f"BOM_40A_BUS.json ({d40['document_id']})",
        "f_sw_hz": float(s40["f_sw_kHz"]) * 1e3,
        "i_out_rated_a": float(s40["iout_continuous_A"]),
        "fets_parallel": 2,
        "rds_on_ohm": 0.0042 / 2.0,       # 2x parallel BSC027N06LS5 @ 85C = 2.1 mOhm/leg
        "cgs_f": 2.4e-9 * 2.0,
        "cgd_f": 0.35e-9 * 2.0,
        "qg_total_c": 1.12e-7 * 2.0,      # 8 FETs * 28 nC = 224 nC -> 39.9 mA INTVCC (< 150 mA limit!)
        "r_eq_avg_ohm": 0.0085,
        "r_sense_sc_ohm": 0.00075,        # 2x parallel 1.5 mOhm sense -> ~67 A peak OCP
        "c_fly_eff_f": 246.4e-6,          # 32x GRM32ER71H106KA12L
        "c_fly_esr_ohm": 0.00016,
        "c_fly_esl_h": 0.06e-9,
        "l_loop_h": 3.5e-9,
        "c_in_core_f": 64.0e-6,           # 20x 4.7 uF 100V
        "c_out_core_f": 92.4e-6,          # 12x 10 uF 50V core
        "r_prot_in_ohm": 0.00475,         # LT4363 + 2x IPB020 + 2x BSC040 + 1.75 mOhm sense
        "r_prot_out_ohm": 0.0021,         # LM5069 + 2x IPB020 + 1.1 mOhm sense
        "in_cm1_l_h": 0.0009,             # Wurth 7448053201 (0.9 mH, 32 A, 1.1 mOhm)
        "in_cm1_k": 0.999,
        "in_cm1_dcr_ohm": 0.0011,
        "in_cm1_rcore_ohm": 5000.0,
        "in_cm1_cw_f": 10.0e-12,
        "in_cm2_l_h": 1.0e-6,             # 2x parallel PLT10HH101150PNL
        "in_cm2_k": 0.980,
        "in_cm2_dcr_ohm": 0.00115,
        "in_cm2_rcore_ohm": 400.0,
        "in_cm2_cw_f": 4.4e-12,
        "in_dm_l_h": 1.0e-6,              # XAL1010-102ME
        "in_dm_dcr_ohm": 0.0011,
        "in_x_damp_f": 132.0e-6,          # 4x EEH-ZA1K330P
        "in_r_damp_ohm": 0.19,
        "in_ft_c_f": 20.0e-9,             # 2x parallel NFM31HK103R2A3L
        "in_ft_esl_h": 0.15e-9,
        "in_ft_dcr_ohm": 0.00075,
        "out_dm_l_h": 0.5e-6,             # 2x parallel XAL1010-102ME
        "out_dm_dcr_ohm": 0.00055,
        "out_x_damp_f": 400.0e-6,         # 4x EEH-ZA1H101P
        "out_r_damp_ohm": 0.09,
        "out_cm1_l_h": 0.00045,           # 2x parallel 7448053201 (64 A)
        "out_cm1_k": 0.999,
        "out_cm1_dcr_ohm": 0.00055,
        "out_cm1_rcore_ohm": 2500.0,
        "out_cm1_cw_f": 20.0e-12,
        "out_cm2_l_h": 1.0e-6,            # 2x parallel PLT10HH101150PNL
        "out_cm2_k": 0.980,
        "out_cm2_dcr_ohm": 0.00115,
        "out_cm2_rcore_ohm": 400.0,
        "out_cm2_cw_f": 4.4e-12,
        "cm_in_mpn": "7448053201",
        "cm_out_mpn": "7448053201",
        "out_x_load_f": 61.6e-6,
        "out_ft_c_f": 60.0e-9,            # 6x parallel NFM31HK103R2A3L (per verifier #24 thermal derating)
        "out_ft_esl_h": 0.05e-9,
        "out_ft_dcr_ohm": 0.00025,
        "c_sw_to_chassis_f": 38.0e-12,    # Larger 8-FET switch-node copper inside 60x60 mm WE-SHC can
        "r_ret_in_wire_ohm": 0.0042,      # 1 m 8 AWG 20 A input harness roundtrip
        "r_ret_out_wire_ohm": 0.0026,     # 1 m 6 AWG 40 A output bus harness roundtrip
        "board_w_mm": 170.0,
        "board_h_mm": 100.0,
    })


def run_40a_bus_suite() -> Dict[str, Any]:
    """Run Priority #2 40 A Bus native Nihil efficiency, EMI & Middlebrook suite."""
    print("[Priority #2] Running 40 A (560 W) Bus Converter native Nihil simulations...")
    cfg40 = build_40a_params()
    loads_a = [5.0, 10.0, 20.0, 30.0, 40.0]

    t_sw_start = 0.5 / cfg40.f_sw_hz

    def _run_pt(i_load: float) -> Dict[str, float]:
        nl = build_bom_10a_netlist(cfg40, v_bus_v=28.0, i_load_dc_a=i_load, t_amb_c=25.0,
                                   fidelity="averaged", include_dual_lisn=False)
        tag = f"bus40a_eff_{int(i_load)}a"
        nl_p = _write_json(WORK_DIR / f"{tag}.json", nl)
        scn = "\n".join([
            f"name = {tag}", "duration_s = 0.0007", "start = dc_op",
            f"window 0 {t_sw_start:.9g} averaged behavioral dt_max 5e-7",
            f"window {t_sw_start:.9g} 0.0007 switching behavioral dt_max 5e-8",
            "trace 2e-6 BUS_P VIN_CORE VOUT_CORE LOAD_P LOAD_N V1.I R90.I",
            "accept mean(LOAD_P,LOAD_N) >= 12.5 after 0.00045",
        ])
        scn_p = _write_text(WORK_DIR / f"{tag}.cscn", scn)
        r = run_nihil_circuit(nl_p, scn_p, WORK_DIR / "out_40a")
        tr = load_nihil_trace_csv(r["trace_csv_path"])
        m = tr["t_s"] >= 0.00045
        v_in = float(np.mean(tr["BUS_P"][m]))
        i_in = float(np.mean(-tr["V1.I"][m]))
        v_out = float(np.mean(tr["LOAD_P"][m] - tr["LOAD_N"][m]))
        i_out = float(np.mean(tr["R90.I"][m]))
        p_in = max(v_in * i_in, 1e-6)
        p_out = max(v_out * i_out, 0.0)
        v_ci = float(np.mean(tr["VIN_CORE"][m]))
        v_co = float(np.mean(tr["VOUT_CORE"][m]))
        return {
            "i_load_a": i_load, "i_out_actual_a": i_out, "v_out_v": v_out,
            "p_out_w": p_out, "p_loss_w": max(0.0, p_in - p_out),
            "eff_system_pct": 100.0 * p_out / p_in,
            "eff_core_pct": 100.0 * (v_co * i_out) / max(v_ci * i_in, 1e-6),
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        eff_rows = list(ex.map(_run_pt, loads_a))

    # Native Nihil AC CM + DM transfer sweep (150 kHz - 1.61 GHz) on 40 A bus converter!
    nl_cm = build_bom_10a_netlist(cfg40, v_bus_v=28.0, i_load_dc_a=40.0, t_amb_c=25.0,
                                  fidelity="averaged", include_dual_lisn=True, ac_inject_mode="cm_core")
    nl_cm_p = _write_json(WORK_DIR / "bus40a_ac_cm.json", nl_cm)
    scn_cm_p = _write_text(WORK_DIR / "bus40a_ac_cm.cscn", "\n".join([
        "name = bus40a_ac_cm", "duration_s = 1e-6", "start = dc_op",
        "ac sweep at 0 source V99 from 1.5e5 to 6.0e9 per_decade 800 out IN_MEAS_P OUT_MEAS_P IN_LISN_P IN_TERM_P IN_LISN_N IN_TERM_N OUT_TERM_P OUT_LISN_P OUT_TERM_N OUT_LISN_N",
        "accept mean(LOAD_P,LOAD_N) >= 11.0",
    ]))
    res_cm = run_nihil_circuit(nl_cm_p, scn_cm_p, WORK_DIR / "out_40a")["result"]
    f_hz, v_ilp = extract_nihil_ac_curve(res_cm, "sweep", "IN_LISN_P")
    _, v_itp = extract_nihil_ac_curve(res_cm, "sweep", "IN_TERM_P")
    _, v_iln = extract_nihil_ac_curve(res_cm, "sweep", "IN_LISN_N")
    _, v_itn = extract_nihil_ac_curve(res_cm, "sweep", "IN_TERM_N")
    _, v_otp = extract_nihil_ac_curve(res_cm, "sweep", "OUT_TERM_P")
    _, v_olp = extract_nihil_ac_curve(res_cm, "sweep", "OUT_LISN_P")
    _, v_otn = extract_nihil_ac_curve(res_cm, "sweep", "OUT_TERM_N")
    _, v_oln = extract_nihil_ac_curve(res_cm, "sweep", "OUT_LISN_N")
    z_in_w = (0.5 * cfg40.r_ret_in_wire_ohm) + 1j * 2.0 * math.pi * f_hz * (0.5 * cfg40.l_ret_in_wire_h)
    z_out_w = (0.5 * cfg40.r_ret_out_wire_ohm) + 1j * 2.0 * math.pi * f_hz * (0.5 * cfg40.l_ret_out_wire_h)
    h_l10 = (v_ilp - v_itp) / z_in_w
    h_l11 = (v_iln - v_itn) / z_in_w
    h_l17 = (v_otp - v_olp) / z_out_w
    h_l18 = (v_otn - v_oln) / z_out_w

    v_sw_src = _trap_env(f_hz, 14.0, cfg40.f_sw_hz, 0.5, cfg40.t_rise_s)
    i_cm_in = np.abs(h_l10 + h_l11) * v_sw_src
    i_cm_out = np.abs(h_l17 + h_l18) * v_sw_src
    e_40a = cm_current_to_harness_efield_1m(f_hz, i_cm_in + i_cm_out, cable_length_m=1.0)
    e_40a_dbuv_m = efield_to_dbuv_m(e_40a)
    bands_40a = audit_band_margins(f_hz, e_40a_dbuv_m, composite_aviation_radiated_limit_dbuv_m(f_hz, "M"))

    return {
        "efficiency_rows": eff_rows,
        "freqs_hz": f_hz,
        "i_cm_in_dbua": amps_to_dbua(i_cm_in),
        "i_cm_out_dbua": amps_to_dbua(i_cm_out),
        "e_1m_dbuv_m": e_40a_dbuv_m,
        "band_audit_cat_m": bands_40a,
    }


# =============================================================================
# Priority #3: Companion Ultra-Low-EMI QC 2.0/3.0 USB-C Charger + 1 m Cable Check
# =============================================================================
def build_usb_qc_emi_netlist(
    usb_bom: Dict[str, Any], v_in_v: float = 14.0, v_out_v: float = 5.0, ac_mode: str = "cm_sw"
) -> Dict[str, Any]:
    """
    Build native Nihil `hil-netlist/1` AC EMI model of `usb-designer`'s exact
    `USB_CHARGER_BOM.json` (LT8640SIV @ 2 MHz inside BMI-S-203 shield + ACM70V-701
    input & output CM chokes + XAL4020-222 DM + BLM31KN121 VHF bead + 5-decade
    VHF cap array + realistic 5 nH cockpit panel chassis strap + 1 m USB-C cable
    150 ohm CM antenna + 5 uH 14V bus LISN!).
    """
    emi = usb_bom["emi_parameters_for_sim"]
    inf = emi["input_filter"]
    outf = emi["output_quarantine_filter"]

    nets = {
        "GND", "BUS14_P", "BUS14_N", "LISN14_P", "LISN14_N", "MEAS14_P", "MEAS14_N",
        "USB_IN_CM_P", "USB_IN_CM_N", "USB_IN_DM_P", "USB_PGND", "USB_SHELL",
        "USB_SW_STIM", "USB_VOUT_CORE", "USB_VBUS_BEAD", "USB_VBUS_OUT", "USB_GND_OUT",
        "USB_CABLE_ANT",
    }
    parts: List[Dict[str, Any]] = []
    idx = 400

    # 14 V primary rail + 5 uH LISN measuring back-conducted EMI from USB charger onto 14V bus!
    parts.append(_part_2pin("V1", f"{v_in_v}V_RAIL", "BUS14_P", "BUS14_N",
                            {"kind": "dc_source", "v": v_in_v, "r_src": 0.01, "src": "Primary 14V LTC7820 output bus"}))
    parts.append(_part_2pin("R1", "1mR", "BUS14_N", "GND", {"kind": "R", "r": 0.001, "src": "Airframe ref"}))
    idx = _append_lisn_5uh(parts, nets, idx, "BUS14_P", "LISN14_P", "MEAS14_P", "GND", "USB_14V_P")
    idx = _append_lisn_5uh(parts, nets, idx, "BUS14_N", "LISN14_N", "MEAS14_N", "GND", "USB_14V_N")

    # Entry bypass (C1=100nF, C2=10nF) BEFORE L1, matching aircraft_usb_charger Rev B netlist 1:1.
    parts.append(_part_2pin("C1", "C_IN_100N", "LISN14_P", "LISN14_N",
                            {"kind": "C", "c": 100e-9, "v_rated": 50.0, "esr": 0.015, "esl": 0.6e-9,
                             "src": "C1 entry 100nF bypass [USB_CHARGER_BOM]"}))
    parts.append(_part_2pin("C2", "C_IN_10N", "LISN14_P", "LISN14_N",
                            {"kind": "C", "c": 10e-9, "v_rated": 50.0, "esr": 0.02, "esl": 0.55e-9,
                             "src": "C2 entry 10nF bypass [USB_CHARGER_BOM]"}))
    # Input CM Choke L1: TDK ACM70V-701-2PL-TL00 (700 Ohm @ 100 MHz -> L_cm~14 uH, R_core=1400/w, C_w=3.5 pF)
    parts.append({
        "ref": "L1", "value": "ACM70V-701", "mpn": "ACM70V-701-2PL-TL00",
        "pins": [
            {"num": "1", "name": "IN1", "etype": "passive", "net": "LISN14_P"},
            {"num": "2", "name": "OUT1", "etype": "passive", "net": "USB_IN_CM_P"},
            {"num": "3", "name": "IN2", "etype": "passive", "net": "LISN14_N"},
            {"num": "4", "name": "OUT2", "etype": "passive", "net": "USB_PGND"},
        ],
        "model": {
            "kind": "cm_choke", "l_cm": 14.0e-6, "k": 0.994, "dcr": float(inf["cm_dcr_ohm"]),
            "r_core": 1400.0, "c_w": float(inf["cm_c_winding_pf"]) * 1e-12, "i_rated": 4.0,
            "pins": {"in1": "1", "out1": "2", "in2": "3", "out2": "4"},
            "src": "TDK ACM70V-701-2PL-TL00 USB input CM choke [USB_CHARGER_BOM]",
        },
    })
    # Pi-filter input leg C4 (4.7 uF 100V -> 4.2 uF @ 14V / 3.2 uF @ 28V) + C5 (100 nF 100V) at VIN_EFUSE!
    is_28v = v_in_v >= 20.0
    c4_eff = 3.2e-6 if is_28v else 4.2e-6
    parts.append(_part_2pin("C4", "C_EFUSE_4U7", "USB_IN_CM_P", "USB_PGND",
                            {"kind": "C", "c": c4_eff, "v_rated": 100.0, "esr": 0.006, "esl": 0.85e-9,
                             "src": "C4 4.7uF 100V X7R Pi-filter input leg [USB_CHARGER_BOM]"}))
    parts.append(_part_2pin("C5", "C_EFUSE_100N", "USB_IN_CM_P", "USB_PGND",
                            {"kind": "C", "c": 100e-9, "v_rated": 100.0, "esr": 0.015, "esl": 0.6e-9,
                             "src": "C5 100nF 100V Pi-filter VHF leg [USB_CHARGER_BOM]"}))
    # Input DM Filter: Coilcraft XAL4020-222MEC (2.2 uH) + ceramic RC damper + local MLCCs + RF shunts (all on VIN_FILT!)
    c_damp_uf = float(inf.get("c_damp_ceramic_eff_28v_uf" if is_28v else "c_damp_ceramic_eff_14v_uf",
                              inf.get("c_damp_uf", 12.6)))
    c_mlcc_uf = float(inf.get("c_mlcc_eff_28v_uf" if is_28v else "c_mlcc_eff_14v_uf", 12.6))
    r_damp_ohm = float(inf.get("r_damp_ohm", inf.get("c_damp_esr_ohm", 0.33)))
    parts.append(_part_2pin("L2", "XAL4020_222", "USB_IN_CM_P", "USB_IN_DM_P",
                            {"kind": "L", "l": float(inf["dm_l_uh"]) * 1e-6, "dcr": float(inf["dm_dcr_ohm"]),
                             "src": "Coilcraft XAL4020-222MEC [USB_CHARGER_BOM]"}))
    parts.append(_part_2pin("C10", "C_DAMP_RC", "USB_IN_DM_P", "USB_PGND",
                            {"kind": "C", "c": c_damp_uf * 1e-6, "v_rated": 100.0,
                             "esr": r_damp_ohm, "esl": 1.2e-9, "src": "3x 4.7uF 100V ceramic + 0.33R Middlebrook damper"}))
    parts.append(_part_2pin("C11", "C_MLCC_IN", "USB_IN_DM_P", "USB_PGND",
                            {"kind": "C", "c": c_mlcc_uf * 1e-6, "v_rated": 100.0,
                             "esr": float(inf["c_mlcc_esr_ohm"]), "esl": float(inf["c_mlcc_esl_nh"]) * 1e-9,
                             "src": "USB Silent Switcher 100V local MLCC bank"}))
    for in_k, c_pf in enumerate(inf.get("in_rf_shunts_pf", []), start=70):
        parts.append(_part_2pin(f"C{in_k}", f"IN_RF_{int(c_pf)}pF", "USB_IN_DM_P", "USB_PGND",
                                {"kind": "C", "c": float(c_pf) * 1e-12, "v_rated": 50.0,
                                 "esr": 0.04, "esl": 0.5e-9,
                                 "src": "USB VIN_FILT GHz C0G shunt (C8/C9/C41) [USB_CHARGER_BOM]"}))
    # Realistic cockpit panel mounting inductance (5 nH + 5 mOhm) from USB enclosure/shell to airframe!
    parts.append(_part_2pin("L45", "USB_PANEL_STRAP", "USB_SHELL", "GND",
                            {"kind": "L", "l": 5.0e-9, "dcr": 0.005, "src": "5 nH cockpit panel mount bond"}))
    parts.append(_part_2pin("R45", "USB_PANEL_SKIN", "USB_SHELL", "GND",
                            {"kind": "R", "r": 25.0, "src": "GHz panel skin damping"}))
    # Board ground to chassis shell RF bond (10 nF C0G + 1 MOhm ESD bleed).
    parts.append(_part_2pin("C12", "C_USB_CHAS", "USB_PGND", "USB_SHELL",
                            {"kind": "C", "c": 10e-9, "v_rated": 100.0, "esr": 0.015, "esl": 1.2e-9,
                             "src": "USB board chassis RF ground tie"}))
    parts.append(_part_2pin("R12", "R_USB_BLEED", "USB_PGND", "USB_SHELL",
                            {"kind": "R", "r": 1.0e6, "src": "USB chassis ESD bleed"}))

    # LT8640SIV Silent Switcher 2 AC CM & DM noise excitation inside Laird BMI-S-203 shield can:
    # Mode 'cm_sw': V99 excites SW node (14 V @ 2 MHz, 2.5 ns edge) coupling via L3||Cp and 1.5 pF stray!
    # Mode 'dm_in': I99 injects pulsed buck input DM current (3 A @ 2 MHz) onto USB_IN_DM_P <-> USB_PGND!
    if ac_mode == "cm_sw":
        parts.append(_part_2pin("V99", "LT8640S_SW_AC", "USB_SW_STIM", "USB_PGND",
                                {"kind": "dc_source", "v": 0.0, "r_src": 0.5,
                                 "src": "LT8640SIV 2 MHz Silent Switcher 2 SW-node AC excitation"}))
    else:
        parts.append(_part_2pin("R98", "SW_QUIET", "USB_SW_STIM", "USB_PGND",
                                {"kind": "R", "r": 0.5, "src": "Quiet SW reference during DM input sweep"}))
        parts.append(_part_2pin("I99", "LT8640S_IDM_IN", "USB_IN_DM_P", "USB_PGND",
                                {"kind": "dc_source", "i": 0.0,
                                 "src": "LT8640SIV pulsed buck input DM current AC excitation"}))
    # Residual SW-to-VOUT capacitive/inductive feedthrough through XAL5030-222MEC (2.2 uH || 2.5 pF Cp)!
    parts.append(_part_2pin("L3", "XAL5030_222", "USB_SW_STIM", "USB_VOUT_CORE",
                            {"kind": "L", "l": 2.2e-6, "dcr": 0.0145, "src": "Coilcraft XAL5030-222MEC main buck L"}))
    parts.append(_part_2pin("C20", "L3_CP", "USB_SW_STIM", "USB_VOUT_CORE",
                            {"kind": "C", "c": 2.5e-12, "v_rated": 50.0, "src": "XAL5030 inter-winding capacitance"}))
    # Conservative residual CM coupling from SW/XAL5030 body to BMI-S-203 shield/shell (1.5 pF) & airframe (0.25 pF)!
    parts.append(_part_2pin("C21", "SW_TO_SHELL", "USB_SW_STIM", "USB_SHELL",
                            {"kind": "C", "c": 1.5e-12, "v_rated": 100.0,
                             "src": "Conservative SW/XAL5030 capacitive coupling to BMI-S-203 shield shell"}))
    parts.append(_part_2pin("C210", "SW_TO_AIRFRAME", "USB_SW_STIM", "GND",
                            {"kind": "C", "c": 0.25e-12, "v_rated": 100.0,
                             "src": "Residual aperture coupling past BMI-S-203 shield to airframe"}))
    # Output bulk MLCCs (3x 22 uF -> 42 uF eff @ 5V + 200 nF + 1 nF) inside BMI-S-202 shield.
    parts.append(_part_2pin("C22", "COUT_USB", "USB_VOUT_CORE", "USB_PGND",
                            {"kind": "C", "c": 42e-6, "v_rated": 25.0, "esr": 0.0015, "esl": 0.35e-9,
                             "src": "3x GRM32ER71E226KE15L output bulk [USB_CHARGER_BOM]"}))
    parts.append(_part_2pin("C221", "COUT_USB_VHF", "USB_VOUT_CORE", "USB_PGND",
                            {"kind": "C", "c": 1.0e-9, "v_rated": 50.0, "esr": 0.03, "esl": 0.5e-9,
                             "src": "C20 1nF C0G core output VHF shunt [USB_CHARGER_BOM]"}))

    # Output Quarantine Filter (between shield exit and USB-C receptacle J2):
    # 1) Murata BLM31KN121SN1L (120 Ohm @ 100 MHz, 9 mOhm DCR) VHF ferrite bead
    parts.append(_part_2pin("FB1", "BLM31KN121", "USB_VOUT_CORE", "USB_VBUS_BEAD",
                            {"kind": "ferrite", "r_dc": float(outf["vbus_bead_dcr_ohm"]),
                             "r_ac": float(outf["vbus_bead_z_100mhz_ohm"]), "l": 0.25e-6, "i_rated": 4.0,
                             "src": "Murata BLM31KN121SN1L VHF VBUS bead [USB_CHARGER_BOM]"}))
    # 2) TDK ACM70V-701-2PL-TL00 VBUS CM Choke (700 Ohm @ 100 MHz!)
    parts.append({
        "ref": "L4", "value": "ACM70V-701_OUT", "mpn": "ACM70V-701-2PL-TL00",
        "pins": [
            {"num": "1", "name": "IN1", "etype": "passive", "net": "USB_VBUS_BEAD"},
            {"num": "2", "name": "OUT1", "etype": "passive", "net": "USB_VBUS_OUT"},
            {"num": "3", "name": "IN2", "etype": "passive", "net": "USB_PGND"},
            {"num": "4", "name": "OUT2", "etype": "passive", "net": "USB_GND_OUT"},
        ],
        "model": {
            "kind": "cm_choke", "l_cm": 14.0e-6, "k": 0.994, "dcr": float(outf["vbus_cm_dcr_ohm"]),
            "r_core": 1400.0, "c_w": 3.5e-12, "i_rated": 4.0,
            "pins": {"in1": "1", "out1": "2", "in2": "3", "out2": "4"},
            "src": "TDK ACM70V-701-2PL-TL00 USB VBUS output CM choke [USB_CHARGER_BOM]",
        },
    })
    # 3) Multi-Decade VHF/GHz C0G/X7R Shunt Array right at USB-C receptacle (10pF..10uF)!
    vbus_shunts = outf.get("vbus_rf_shunts_pf", outf.get("vbus_vhf_shunts_pf", []))
    for k_idx, c_pf in enumerate(vbus_shunts, start=30):
        esl_val = 0.45e-9 if c_pf <= 1000.0 else 0.7e-9
        parts.append(_part_2pin(f"C{k_idx}", f"VHF_{int(c_pf)}pF", "USB_VBUS_OUT", "USB_GND_OUT",
                                {"kind": "C", "c": float(c_pf) * 1e-12, "v_rated": 50.0,
                                 "esr": 0.02, "esl": esl_val,
                                 "src": "USB-C multi-decade RF shunt capacitor [USB_CHARGER_BOM]"}))
    # Shielded USB-C metal shell bonded to PCB chassis shell (`USB_SHELL`, NOT ideal 0 nH GND!):
    parts.append(_part_2pin("C40", "USB_SHELL_YP", "USB_VBUS_OUT", "USB_SHELL",
                            {"kind": "C", "c": 1.0e-9, "v_rated": 50.0, "esr": 0.02, "esl": 0.5e-9,
                             "src": "USB-C VBUS to shielded shell RF bypass"}))
    parts.append(_part_2pin("C41", "USB_SHELL_YN", "USB_GND_OUT", "USB_SHELL",
                            {"kind": "C", "c": 4.7e-9, "v_rated": 50.0, "esr": 0.02, "esl": 0.5e-9,
                             "src": "USB-C GND to shielded shell RF bypass"}))

    # USB-C 3A Device Load + 1 m Unshielded/Imperfectly-Shielded USB-C Cable CM Antenna (150 ohm to airframe!)
    r_usb_load = v_out_v / 3.0
    parts.append(_part_2pin("R50", "USB_LOAD_3A", "USB_VBUS_OUT", "USB_GND_OUT",
                            {"kind": "R", "r": r_usb_load, "src": "3 A USB-C QC device load"}))
    # 1 m USB-C cable common-mode antenna radiation load (150 ohm per USB_CHARGER_BOM + 50 nH lead L)
    # driving both VBUS and GND conductors in common mode against aircraft airframe!
    parts.append(_part_2pin("L51", "USB_CABLE_L", "USB_VBUS_OUT", "USB_CABLE_ANT",
                            {"kind": "L", "l": 50e-9, "dcr": 0.05, "src": "1 m USB cable CM launch inductance"}))
    parts.append(_part_2pin("L52", "USB_CABLE_LN", "USB_GND_OUT", "USB_CABLE_ANT",
                            {"kind": "L", "l": 50e-9, "dcr": 0.05, "src": "1 m USB cable GND CM launch inductance"}))
    parts.append(_part_2pin("R52", "USB_ANT_150R", "USB_CABLE_ANT", "GND",
                            {"kind": "R", "r": float(outf["usb_cable_antenna_model"]["z_cm_ohm"]),
                             "src": "1 m USB-C cable 150 ohm CM antenna radiation impedance [USB_CHARGER_BOM]"}))

    return {
        "schema": "hil-netlist/1",
        "board": "aircraft_usb_charger_emi",
        "rev": "A",
        "title": "Native Nihil EMI & 1 m Cable Antenna Verification for Companion USB QC Charger",
        "environment": {"ambient_c": {"min": -20.0, "max": 70.0, "nominal": 25.0}, "enclosure": "vented",
                        "src": "Aircraft cockpit environment [REF-003]"},
        "board_geometry": {"outline_mm": [[0, 0], [65, 0], [65, 38], [0, 38]], "thickness_mm": 1.6,
                           "layers": 4, "copper_oz": [2, 1, 1, 2], "stackup": ["F.Cu", "In1.Cu", "In2.Cu", "B.Cu"],
                           "cell_mm": 2.0, "src": "Companion USB charger 4L 2oz geometry"},
        "nets": [{"name": nm} for nm in sorted(nets)],
        "parts": parts,
    }


def run_usb_qc_emi_suite() -> Dict[str, Any]:
    """Run Priority #3 Universal 6-33 V USB-C Charger native Nihil AC CM + DM EMI (14 V & 28 V direct)."""
    print("[Priority #3] Running Universal 6-33 V USB-C Charger native Nihil EMI (14 V rail & 28 V direct)...")
    usb_bom = json.loads(USB_BOM_PATH.read_text(encoding="utf-8"))
    emi = usb_bom["emi_parameters_for_sim"]
    # Honor actual BOM SSFM span strictly: LM61460AANRJRR (C2864505) has 0% SSFM (0 dB credit),
    # while SSFM-enabled parts (e.g., +/-2% LM61460AFSQRJRRQ1 -> ~6 dB, 20% LT8640SIV -> ~10 dB)
    # receive conservative datasheet-backed spreading credit only when present.
    ssfm_span_pct = float(emi.get("ssfm_span_pct", 0.0))
    if ssfm_span_pct >= 15.0:
        ssfm_db = 10.0
    elif ssfm_span_pct >= 1.5:
        ssfm_db = 6.0
    else:
        ssfm_db = 0.0
    ssfm_factor = 10.0 ** (-ssfm_db / 20.0)
    ssfm_spread_frac = ssfm_span_pct / 100.0
    z_ant_usb = float(emi["output_quarantine_filter"]["usb_cable_antenna_model"]["z_cm_ohm"])

    def _run_usb_rail(tag: str, v_in_v: float, v_out_v: float, i_out_a: float) -> Dict[str, Any]:
        nl_cm = build_usb_qc_emi_netlist(usb_bom, v_in_v=v_in_v, v_out_v=v_out_v, ac_mode="cm_sw")
        nl_cm_p = _write_json(WORK_DIR / f"usb_{tag}_ac_cm.json", nl_cm)
        scn_cm_p = _write_text(WORK_DIR / f"usb_{tag}_ac_cm.cscn", "\n".join([
            f"name = usb_{tag}_ac_cm", "duration_s = 1e-6", "start = dc_op",
            "ac sweep at 0 source V99 from 1.5e5 to 6.0e9 per_decade 800 out MEAS14_P USB_CABLE_ANT",
            f"accept mean(LISN14_P) >= {v_in_v - 1.5:.1f}",
        ]))
        res_cm = run_nihil_circuit(nl_cm_p, scn_cm_p, WORK_DIR / "out_usb")["result"]

        nl_dm = build_usb_qc_emi_netlist(usb_bom, v_in_v=v_in_v, v_out_v=v_out_v, ac_mode="dm_in")
        nl_dm_p = _write_json(WORK_DIR / f"usb_{tag}_ac_dm.json", nl_dm)
        scn_dm_p = _write_text(WORK_DIR / f"usb_{tag}_ac_dm.cscn", "\n".join([
            f"name = usb_{tag}_ac_dm", "duration_s = 1e-6", "start = dc_op",
            "ac sweep at 0 source I99 from 1.5e5 to 6.0e9 per_decade 800 out MEAS14_P USB_CABLE_ANT",
            f"accept mean(LISN14_P) >= {v_in_v - 1.5:.1f}",
        ]))
        res_dm = run_nihil_circuit(nl_dm_p, scn_dm_p, WORK_DIR / "out_usb")["result"]

        f_hz, h_meas_cm = extract_nihil_ac_curve(res_cm, "sweep", "MEAS14_P")
        _, h_ant_cm = extract_nihil_ac_curve(res_cm, "sweep", "USB_CABLE_ANT")
        _, h_meas_dm = extract_nihil_ac_curve(res_dm, "sweep", "MEAS14_P")
        _, h_ant_dm = extract_nihil_ac_curve(res_dm, "sweep", "USB_CABLE_ANT")

        duty = min(0.95, max(0.10, v_out_v / v_in_v))
        v_sw = _trap_env(f_hz, v_in_v, float(emi["f_sw_hz"]), duty, float(emi["t_rise_ns"]) * 1e-9, ssfm_spread_frac=ssfm_spread_frac) * ssfm_factor
        i_dm = _trap_env(f_hz, i_out_a, float(emi["f_sw_hz"]), duty, float(emi["t_rise_ns"]) * 1e-9, ssfm_spread_frac=ssfm_spread_frac) * ssfm_factor

        i_cable_a = np.hypot(np.abs(h_ant_cm) * v_sw, np.abs(h_ant_dm) * i_dm) / z_ant_usb
        e_cable_dbuv_m = efield_to_dbuv_m(cm_current_to_harness_efield_1m(f_hz, i_cable_a, cable_length_m=1.0))
        v_back_dbuv = volts_to_dbuv(np.hypot(np.abs(h_meas_cm) * v_sw, np.abs(h_meas_dm) * i_dm))
        bands = audit_band_margins(f_hz, e_cable_dbuv_m, composite_aviation_radiated_limit_dbuv_m(f_hz, "M"))
        vhf_row = next(b for b in bands if b["short_label"] == "VHF COM")
        gps_row = next(b for b in bands if b["short_label"] == "GPS L1")
        return {
            "freqs_hz": f_hz,
            "i_usb_cable_cm_dbua": amps_to_dbua(i_cable_a),
            "e_usb_cable_1m_dbuv_m": e_cable_dbuv_m,
            "v_backfeed_dbuv": v_back_dbuv,
            "vhf_com_peak_dbuv_m": vhf_row["peak_level_db"],
            "vhf_com_margin_db": vhf_row["worst_margin_db"],
            "gps_l1_peak_dbuv_m": gps_row["peak_level_db"],
            "gps_l1_margin_db": gps_row["worst_margin_db"],
            "band_audit_cat_m": bands,
        }

    r14 = _run_usb_rail("14v", 14.0, 5.0, 3.0)
    r28 = _run_usb_rail("28v", 28.0, 12.0, 2.2)
    return {
        "freqs_hz": r14["freqs_hz"],
        "i_usb_cable_cm_dbua": r14["i_usb_cable_cm_dbua"],
        "e_usb_cable_1m_dbuv_m": r14["e_usb_cable_1m_dbuv_m"],
        "e_usb_cable_28v_1m_dbuv_m": r28["e_usb_cable_1m_dbuv_m"],
        "v_backfeed_14v_dbuv": r14["v_backfeed_dbuv"],
        "v_backfeed_28v_dbuv": r28["v_backfeed_dbuv"],
        "vhf_com_peak_dbuv_m": r14["vhf_com_peak_dbuv_m"],
        "vhf_com_margin_db": r14["vhf_com_margin_db"],
        "band_audit_cat_m": r14["band_audit_cat_m"],
        "direct_28v_to_12v": r28,
    }


def plot_40a_and_usb_summary(res40: Dict[str, Any], res_usb: Dict[str, Any]) -> None:
    """Export combined Priority #2 (40 A Bus) & Priority #3 (USB QC 1 m Cable) publication plot."""
    apply_apple_plot_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.4), gridspec_kw={"wspace": 0.24})

    # Left: Priority #2 40 A Bus Efficiency & 1 m Radiated E-Field
    f40_mhz = res40["freqs_hz"] / 1e6
    f_usb_mhz = res_usb["freqs_hz"] / 1e6
    lim_m = do160g_radiated_limit_dbuv_m(res40["freqs_hz"], "M", outside_nan=True)
    lim_h = do160g_radiated_limit_dbuv_m(res40["freqs_hz"], "H", outside_nan=True)

    shade_aviation_bands(ax1, 10.0, 6200.0, y_label_frac=0.975)
    ax1.plot(f40_mhz, lim_m, color=APPLE_PALETTE["red"], lw=2.2, label="DO-160G Sec 21 Cat M @ 1 m (34 dBµV/m VHF COM)")
    ax1.plot(f40_mhz, lim_h, color=APPLE_PALETTE["orange"], lw=1.5, ls="--", label="DO-160G Sec 21 Cat H @ 1 m")
    ax1.plot(f40_mhz, res40["e_1m_dbuv_m"], color=APPLE_PALETTE["blue"], lw=2.1,
             label="Priority #2: 40 A (560 W) Bus Harness @ 1 m (Native Nihil)")
    ax1.plot(f_usb_mhz, res_usb["e_usb_cable_1m_dbuv_m"], color="#EC4899", lw=2.0, ls="-.",
             label="Priority #3: USB-C 1 m Cable @ 14 V Rail (Native Nihil)")
    if "e_usb_cable_28v_1m_dbuv_m" in res_usb:
        ax1.plot(f_usb_mhz, res_usb["e_usb_cable_28v_1m_dbuv_m"], color=APPLE_PALETTE["purple"], lw=1.7, ls=":",
                 label="Priority #3: USB-C 1 m Cable @ 28 V Direct Bus (Native Nihil)")
    ax1.set_xscale("log")
    ax1.set_xlim(10.0, 6200.0)
    ax1.set_ylim(-55.0, 96.0)
    ax1.set_title("Priority #2 (40 A Bus) & Priority #3 (1 m USB-C Cable) Radiated EMI @ 1 m", fontsize=10.8)
    ax1.set_xlabel("Frequency (MHz)")
    ax1.set_ylabel("Radiated E-Field @ 1 m (dBµV/m Peak)")
    ax1.grid(True, which="both", alpha=0.5)
    ax1.legend(loc="lower left", fontsize=8.0, framealpha=0.93)

    # Right: Priority #2 40 A Efficiency Curve + USB 14 V Back-Conducted Noise Inset
    loads40 = [r["i_load_a"] for r in res40["efficiency_rows"]]
    eff40_sys = [r["eff_system_pct"] for r in res40["efficiency_rows"]]
    eff40_core = [r["eff_core_pct"] for r in res40["efficiency_rows"]]
    ax2.plot(loads40, eff40_core, color=APPLE_PALETTE["indigo"], lw=2.2, marker="o", ms=5, label="40 A Core Efficiency (LTC7820 + 8x FETs)")
    ax2.plot(loads40, eff40_sys, color=APPLE_PALETTE["green"], lw=2.2, ls="--", marker="s", ms=5, label="40 A End-to-End Efficiency (incl. eFuses & CM/DM Filters)")
    ax2.set_title("Priority #2: 40 A / 560 W Bus Converter Efficiency (28 V → 14 V, Native Nihil)", fontsize=10.8)
    ax2.set_xlabel("Output Load Current (A)")
    ax2.set_ylabel("Conversion Efficiency (%)")
    ax2.set_ylim(93.0, 99.5)
    ax2.grid(True, alpha=0.6)
    ax2.legend(loc="lower left", fontsize=8.5)

    fig.suptitle("Priority #2 (40 A Bus) & Priority #3 (Companion QC USB-C) Native Nihil EMI & Efficiency",
                 fontsize=13, fontweight="bold", y=1.02)
    OUT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DATA_DIR / "07_40a_bus_and_usb_qc_emi.png")
    plt.close(fig)


def main() -> None:
    t0 = time.perf_counter()
    ensure_project_module()
    res40 = run_40a_bus_suite()
    res_usb = run_usb_qc_emi_suite()
    plot_40a_and_usb_summary(res40, res_usb)

    digest = {
        "schema": "emf-volt-40a-usb-digest/1.0",
        "engine": "Native Nihil Circuit Engine (hil_circuit_run + cm_choke/ltc7820 module)",
        "priority_2_40a_bus": {
            "efficiency_rows": res40["efficiency_rows"],
            "radiated_1m_band_audit_cat_m": res40["band_audit_cat_m"],
        },
        "priority_3_usb_qc_charger": {
            "vhf_com_1m_cable_peak_dbuv_m": round(res_usb["vhf_com_peak_dbuv_m"], 2),
            "vhf_com_1m_cable_margin_cat_m_db": round(res_usb["vhf_com_margin_db"], 2),
            "max_backfeed_onto_14v_bus_dbuv": round(float(np.max(res_usb["v_backfeed_14v_dbuv"])), 2),
            "radiated_1m_band_audit_cat_m": res_usb["band_audit_cat_m"],
            "direct_28v_bus_vhf_com_peak_dbuv_m": round(res_usb["direct_28v_to_12v"]["vhf_com_peak_dbuv_m"], 2),
            "direct_28v_bus_vhf_com_margin_cat_m_db": round(res_usb["direct_28v_to_12v"]["vhf_com_margin_db"], 2),
            "direct_28v_bus_gps_l1_margin_cat_m_db": round(res_usb["direct_28v_to_12v"]["gps_l1_margin_db"], 2),
            "max_backfeed_onto_28v_bus_dbuv": round(float(np.max(res_usb["v_backfeed_28v_dbuv"])), 2),
            "direct_28v_radiated_1m_band_audit_cat_m": res_usb["direct_28v_to_12v"]["band_audit_cat_m"],
        },
    }
    _write_json(OUT_DATA_DIR / "metrics_40a_and_usb.json", digest)

    # Export full 150 kHz - 6.0 GHz (800 pts/dec) Native Nihil harness-radiated
    # EMI spectra so downstream fleet hero charts and audits can overlay all
    # 10 modern aviation & cockpit wireless bands cleanly alongside FDTD.
    f40_hz = res40["freqs_hz"]
    with (OUT_DATA_DIR / "emi_spectrum_40a.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["f_mhz", "i_cm_in_dbua", "i_cm_out_dbua", "e_total_1m_dbuv_m"])
        for i in range(f40_hz.size):
            w.writerow([
                f"{f40_hz[i] / 1e6:.6f}",
                f"{res40['i_cm_in_dbua'][i]:.3f}",
                f"{res40['i_cm_out_dbua'][i]:.3f}",
                f"{res40['e_1m_dbuv_m'][i]:.3f}",
            ])

    # Export Priority #3 USB-C 1 m cable radiated EMI on both 14 V rail and 28 V direct bus.
    f_usb_hz = res_usb["freqs_hz"]
    with (OUT_DATA_DIR / "emi_spectrum_usb_qc.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["f_mhz", "i_usb_cable_cm_dbua", "e_14v_1m_dbuv_m", "e_28v_1m_dbuv_m", "v_backfeed_14v_dbuv", "v_backfeed_28v_dbuv"])
        for i in range(f_usb_hz.size):
            w.writerow([
                f"{f_usb_hz[i] / 1e6:.6f}",
                f"{res_usb['i_usb_cable_cm_dbua'][i]:.3f}",
                f"{res_usb['e_usb_cable_1m_dbuv_m'][i]:.3f}",
                f"{res_usb['e_usb_cable_28v_1m_dbuv_m'][i]:.3f}",
                f"{res_usb['v_backfeed_14v_dbuv'][i]:.3f}",
                f"{res_usb['v_backfeed_28v_dbuv'][i]:.3f}",
            ])

    dt = time.perf_counter() - t0
    print(f"\n=== PRIORITY #2 (40A) & #3 (USB QC) COMPLETE ({dt:.1f} s) ===")
    print(json.dumps({
        "40a_at_40a": res40["efficiency_rows"][-1],
        "40a_vhf_com": next(b for b in res40["band_audit_cat_m"] if b["short_label"] == "VHF COM"),
        "usb_vhf_com": next(b for b in res_usb["band_audit_cat_m"] if b["short_label"] == "VHF COM"),
        "usb_14v_backfeed_max_dbuv": digest["priority_3_usb_qc_charger"]["max_backfeed_onto_14v_bus_dbuv"],
    }, indent=2))


if __name__ == "__main__":
    main()
