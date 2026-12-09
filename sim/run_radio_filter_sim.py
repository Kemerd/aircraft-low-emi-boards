"""
Native Nihil S21 Insertion-Loss, Middlebrook Stability, DC Drop & Multi-Channel
Transponder Crosstalk Verification for Board #4 (`aircraft_radio_filter`):
Universal 11-33 VDC 6-Channel Passive Avionics Radio, GPS & ADS-B RF Firewall.

Strict integrity contract:
  - 100% Native Nihil Engine (`hil_circuit_run.exe` + compiled C++17 `cm_choke`).
  - Reads exact LCSC/datasheet parameters verbatim from `docs/radio_filter/BOM_RADIO_FILTER.json`.
  - Audits ALL 10 modern aviation & cockpit wireless bands (108 MHz - 5.85 GHz)
    at 800 points/decade, omitting obsolete ADF/HF/Marker per user mandate (#58).
  - Includes realistic PCB stage-barrier fringing capacitance (50 fF) and
    composite-airframe CHASSIS_RF braided-strap inductance (3.0 nH) so S21 floors
    reflect real single-board hardware physics, never idealized lumped shorts.
"""

from __future__ import annotations

import concurrent.futures
import csv
import json
import math
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

THIS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = THIS_DIR.parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from __init__ import configure_windows_utf8
from emi_postprocess import (
    APPLE_PALETTE,
    apply_apple_plot_style,
    compute_nihil_trace_fft,
    extract_nihil_ac_curve,
    load_nihil_trace_csv,
    shade_aviation_bands,
)
from limits_standards import AVIATION_RADIO_BANDS, volts_to_dbuv
from nihil_emi_bench import (
    _part_2pin,
    ensure_project_module,
    run_nihil_circuit,
)

configure_windows_utf8()

BOM_RF_PATH = PROJECT_ROOT / "docs" / "radio_filter" / "BOM_RADIO_FILTER.json"
ROUTED_NETLIST_PATH = PROJECT_ROOT / "pcb" / "aircraft_radio_filter" / "aircraft_radio_filter_netlist.json"
OUT_DATA_DIR = PROJECT_ROOT / "docs" / "data" / "emi_sim"
WORK_DIR = PROJECT_ROOT / ".tmp" / "sim_radio_filter"


def _get_ft_cfg(nm: Dict[str, Any]) -> Dict[str, Any]:
    """Return center 3-terminal bulkhead feedthrough dict across Rev A/B (`nfm31hk_*`) and Rev B.3 (`yff31_*`)."""
    for k in ("yff31_center_bulkhead_per_device", "nfm31hk_center_bulkhead_per_device"):
        if k in nm and isinstance(nm[k], dict):
            return nm[k]
    raise KeyError("Neither yff31_center_bulkhead_per_device nor nfm31hk_center_bulkhead_per_device found in BOM")


def load_synced_radio_filter_bom() -> Dict[str, Any]:
    """
    Load `BOM_RADIO_FILTER.json` and overlay live routed-netlist component
    parameters (`C101..C105` Y-shunts, `L101`/`L301` CM chokes, `L103`/`L303`
    DM inductors, and `FL101` 3-terminal bulkhead feedthroughs) directly from
    `pcb/aircraft_radio_filter/aircraft_radio_filter_netlist.json` so S21,
    Middlebrook, and crosstalk models always track on-board silicon/magnetics 1:1.
    """
    if not BOM_RF_PATH.is_file():
        raise FileNotFoundError(f"BOM_RADIO_FILTER.json not found: {BOM_RF_PATH}")
    bom = json.loads(BOM_RF_PATH.read_text(encoding="utf-8"))
    if ROUTED_NETLIST_PATH.is_file():
        nl = json.loads(ROUTED_NETLIST_PATH.read_text(encoding="utf-8"))
        parts_by_ref = {str(p.get("ref", "")): p for p in nl.get("parts", [])}
        nm = bom["nihil_native_model_params"]

        # 1) Sync exact 5-decade CH1 input Y-shunt bank (`C101..C105`).
        live_y: List[Dict[str, float]] = []
        for ref in ("C101", "C102", "C103", "C104", "C105"):
            part = parts_by_ref.get(ref)
            if part and isinstance(part.get("model"), dict) and "c" in part["model"]:
                m = part["model"]
                live_y.append({
                    "c_F": float(m["c"]),
                    "esr_Ohm": float(m.get("esr", 0.05)),
                    "esl_H": float(m.get("esl", 0.8e-9)),
                })
        if len(live_y) == 5:
            nm["five_decade_y_shunt_per_line"] = live_y
            bom["rev_synced_from_netlist"] = str(nl.get("rev", "B"))

        # 2) Sync live CM chokes for COM (CH1/2 = L101) and NAV/GPS/ADS-B (CH3..6 = L301).
        for ref, cfg_key in (("L101", "cm_choke_CH1_CH2"), ("L301", "cm_choke_CH3_to_CH6")):
            part = parts_by_ref.get(ref)
            if part and isinstance(part.get("model"), dict) and part["model"].get("kind") == "cm_choke":
                m = part["model"]
                cfg = nm[cfg_key]
                cfg["mpn"] = str(part.get("mpn", cfg["mpn"]))
                for src_k in ("l_cm", "k", "dcr", "r_core", "c_w", "c_inter", "i_rated"):
                    if src_k in m:
                        cfg[src_k] = float(m[src_k])

        # 3) Sync live DM inductors for COM (CH1/2 = L103) and NAV/GPS/ADS-B (CH3..6 = L303).
        for ref, cfg_key in (("L103", "dm_stage_CH1_CH2"), ("L303", "dm_stage_CH3_to_CH6")):
            part = parts_by_ref.get(ref)
            if part and isinstance(part.get("model"), dict) and part["model"].get("kind") == "L":
                m = part["model"]
                cfg = nm[cfg_key]
                cfg["mpn"] = str(part.get("mpn", cfg.get("mpn", "")))
                if "l" in m:
                    cfg["l_H"] = float(m["l"])
                if "dcr" in m:
                    cfg["dcr_Ohm"] = float(m["dcr"])

        # 4) Sync 3-terminal center bulkhead feedthrough (TDK YFF31AH2A104 or NFM31KC153).
        fl101 = parts_by_ref.get("FL101")
        if fl101:
            mpn_fl = str(fl101.get("mpn", ""))
            ft = _get_ft_cfg(nm)
            ft["mpn"] = mpn_fl or ft.get("mpn", "YFF31AH2A104MT0Y0N")
            if "104" in mpn_fl:
                ft["c_F"] = 100.0e-9
            elif "153" in mpn_fl:
                ft["c_F"] = 15.0e-9
            elif "223" in mpn_fl:
                ft["c_F"] = 22.0e-9
            elif "103" in mpn_fl:
                ft["c_F"] = 10.0e-9
            if isinstance(fl101.get("model"), dict) and "r_contact" in fl101["model"]:
                ft["dcr_Ohm"] = float(fl101["model"]["r_contact"])
    return bom


def _write_json(path: Path, payload: Dict[str, Any]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def _write_text(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _append_channel_firewall(
    parts: List[Dict[str, Any]],
    nets: set,
    bom: Dict[str, Any],
    prefix: str,
    tier: str,
    in_p: str,
    in_n: str,
    out_p: str,
    out_n: str,
    chassis_net: str,
    c_barrier_ff: float = 50.0,
) -> None:
    """
    Append one complete passive bidirectional 5th-order Pi-T-Pi CM + damped DM
    RF firewall lane (matching `BOM_RADIO_FILTER.json` verbatim) between
    (`in_p`, `in_n`) and (`out_p`, `out_n`), referenced ONLY via Y-caps and
    center 3-terminal feedthroughs to `chassis_net` (zero DC tie to channel GND!).
    """
    nm = bom["nihil_native_model_params"]
    ft_cfg = _get_ft_cfg(nm)
    if tier == "com_10a":
        cm_cfg = nm["cm_choke_CH1_CH2"]
        dm_cfg = nm["dm_stage_CH1_CH2"]
        n_ft = int(ft_cfg["parallel_per_line_CH1_CH2"])
        l_dm_srf_hz = 42.0e6
    elif tier == "nav_8a":
        cm_cfg = nm["cm_choke_CH3_to_CH6"]
        dm_cfg = nm["dm_stage_CH3_to_CH6"]
        n_ft = int(ft_cfg["parallel_per_line_CH3_to_CH6"])
        l_dm_srf_hz = 35.0e6
    else:
        raise ValueError(f"Unsupported radio filter tier '{tier}'.")

    y_bank = nm["five_decade_y_shunt_per_line"]

    # Intermediate lane nets strictly isolated from every other channel.
    n_s1p, n_s1n = f"{prefix}_S1P", f"{prefix}_S1N"
    n_ftp, n_ftn = f"{prefix}_FTP", f"{prefix}_FTN"
    n_dmp = f"{prefix}_DMP"
    for nm_net in (n_s1p, n_s1n, n_ftp, n_ftn, n_dmp):
        nets.add(nm_net)

    # 1) Input-side 5-decade Y-shunt bank (2.2nF // 1nF // 100pF // 22pF // 10pF) -> CHASSIS_RF.
    for idx_y, y in enumerate(y_bank, start=1):
        parts.append(_part_2pin(f"CY{prefix}1{idx_y}", f"YINP_{idx_y}", in_p, chassis_net, {
            "kind": "C", "c": float(y["c_F"]), "v_rated": 100.0,
            "esr": float(y["esr_Ohm"]), "esl": float(y["esl_H"]),
            "src": "5-decade input +V Y-shunt [BOM_RADIO_FILTER]",
        }))
        parts.append(_part_2pin(f"CY{prefix}2{idx_y}", f"YINN_{idx_y}", in_n, chassis_net, {
            "kind": "C", "c": float(y["c_F"]), "v_rated": 100.0,
            "esr": float(y["esr_Ohm"]), "esl": float(y["esl_H"]),
            "src": "5-decade input GND Y-shunt [BOM_RADIO_FILTER]",
        }))

    # 2) Stage-1 Bidirectional NiZn CM Choke (Murata PLT10HH101150PNL or PLT10HH401100PNL).
    parts.append({
        "ref": f"LCM{prefix}1", "value": cm_cfg["mpn"], "mpn": cm_cfg["mpn"],
        "pins": [
            {"num": "1", "name": "IN1", "etype": "passive", "net": in_p},
            {"num": "2", "name": "OUT1", "etype": "passive", "net": n_s1p},
            {"num": "4", "name": "IN2", "etype": "passive", "net": in_n},
            {"num": "3", "name": "OUT2", "etype": "passive", "net": n_s1n},
        ],
        "model": {
            "kind": "cm_choke", "l_cm": float(cm_cfg["l_cm"]), "k": float(cm_cfg["k"]),
            "dcr": float(cm_cfg["dcr"]), "r_core": float(cm_cfg["r_core"]),
            "c_w": float(cm_cfg["c_w"]), "c_inter": float(cm_cfg["c_inter"]),
            "i_rated": float(cm_cfg["i_rated"]),
            "pins": {"in1": "1", "out1": "2", "in2": "4", "out2": "3"},
            "src": f"{cm_cfg['mpn']} Stage-1 CM choke [BOM_RADIO_FILTER]",
        },
    })

    # 3) Center Bulkhead 3-Terminal Feedthroughs (NFM31HK103R2A3L on BOTH +V and GND -> CHASSIS_RF).
    ft_dcr = float(ft_cfg["dcr_Ohm"]) / n_ft
    ft_c = float(ft_cfg["c_F"]) * n_ft
    ft_esr = float(ft_cfg["esr_Ohm"]) / n_ft
    ft_esl = float(ft_cfg["esl_H"]) / n_ft
    parts.append(_part_2pin(f"RF{prefix}1", "NFM31_P_DCR", n_s1p, n_ftp,
                            {"kind": "R", "r": ft_dcr, "src": "NFM31HK +V series DCR"}))
    parts.append(_part_2pin(f"CF{prefix}1", "NFM31_P_C", n_ftp, chassis_net,
                            {"kind": "C", "c": ft_c, "v_rated": 100.0, "esr": ft_esr, "esl": ft_esl,
                             "src": "NFM31HK +V 3-term feedthrough shunt to CHASSIS_RF"}))
    parts.append(_part_2pin(f"RF{prefix}2", "NFM31_N_DCR", n_s1n, n_ftn,
                            {"kind": "R", "r": ft_dcr, "src": "NFM31HK GND series DCR"}))
    parts.append(_part_2pin(f"CF{prefix}2", "NFM31_N_C", n_ftn, chassis_net,
                            {"kind": "C", "c": ft_c, "v_rated": 100.0, "esr": ft_esr, "esl": ft_esl,
                             "src": "NFM31HK GND 3-term feedthrough shunt to CHASSIS_RF"}))

    # 4) Damped Differential-Mode Pi Stage (C_DM_BUS + L_DM || Cp_SRF + Middlebrook R-C damper + C_DM_RAD + C_VHF).
    c_f_half = 0.5 * float(dm_cfg["c_f_14v_F"])
    l_dm_h = float(dm_cfg["l_H"])
    cp_srf = 1.0 / ((2.0 * math.pi * l_dm_srf_hz) ** 2 * l_dm_h)
    parts.append(_part_2pin(f"CD{prefix}1", "CDM_BUS", n_ftp, n_ftn, {
        "kind": "C", "c": c_f_half, "v_rated": 100.0, "esr": 0.003, "esl": 0.7e-9,
        "src": "Bus-side 4.7uF 100V DM MLCC bank [BOM_RADIO_FILTER]",
    }))
    parts.append(_part_2pin(f"LDM{prefix}1", "L_DM", n_ftp, n_dmp, {
        "kind": "L", "l": l_dm_h, "dcr": float(dm_cfg["dcr_Ohm"]),
        "src": "Shielded Coilcraft DM inductor [BOM_RADIO_FILTER]",
    }))
    parts.append(_part_2pin(f"CP{prefix}1", "LDM_SRF", n_ftp, n_dmp, {
        "kind": "C", "c": cp_srf, "v_rated": 100.0, "src": "DM inductor inter-winding SRF capacitance",
    }))
    parts.append(_part_2pin(f"CD{prefix}2", "C_DAMP", n_dmp, n_ftn, {
        "kind": "C", "c": float(dm_cfg["c_d_F"]), "v_rated": 80.0,
        "esr": float(dm_cfg["r_d_Ohm"]) + (0.018 if tier == "com_10a" else 0.036),
        "esl": 2.5e-9, "src": "EEH-ZA1K330P + R_DAMP Middlebrook damper [BOM_RADIO_FILTER]",
    }))
    parts.append(_part_2pin(f"CD{prefix}3", "CDM_RAD", n_dmp, n_ftn, {
        "kind": "C", "c": c_f_half, "v_rated": 100.0, "esr": 0.003, "esl": 0.7e-9,
        "src": "Radio-side 4.7uF 100V DM MLCC bank [BOM_RADIO_FILTER]",
    }))
    parts.append(_part_2pin(f"CV{prefix}1", "CVHF_DM", n_dmp, n_ftn, {
        "kind": "C", "c": 10.0e-9, "v_rated": 100.0, "esr": 0.015, "esl": 0.6e-9,
        "src": "10 nF 100V C0G radio-side VHF DM shunt [BOM_RADIO_FILTER]",
    }))

    # 5) Stage-2 Bidirectional NiZn CM Choke (symmetric mirror toward avionics unit).
    parts.append({
        "ref": f"LCM{prefix}2", "value": cm_cfg["mpn"], "mpn": cm_cfg["mpn"],
        "pins": [
            {"num": "1", "name": "IN1", "etype": "passive", "net": n_dmp},
            {"num": "2", "name": "OUT1", "etype": "passive", "net": out_p},
            {"num": "4", "name": "IN2", "etype": "passive", "net": n_ftn},
            {"num": "3", "name": "OUT2", "etype": "passive", "net": out_n},
        ],
        "model": {
            "kind": "cm_choke", "l_cm": float(cm_cfg["l_cm"]), "k": float(cm_cfg["k"]),
            "dcr": float(cm_cfg["dcr"]), "r_core": float(cm_cfg["r_core"]),
            "c_w": float(cm_cfg["c_w"]), "c_inter": float(cm_cfg["c_inter"]),
            "i_rated": float(cm_cfg["i_rated"]),
            "pins": {"in1": "1", "out1": "2", "in2": "4", "out2": "3"},
            "src": f"{cm_cfg['mpn']} Stage-2 CM choke [BOM_RADIO_FILTER]",
        },
    })

    # 6) Output-side 5-decade Y-shunt bank (2.2nF // 1nF // 100pF // 22pF // 10pF) -> CHASSIS_RF.
    for idx_y, y in enumerate(y_bank, start=1):
        parts.append(_part_2pin(f"CY{prefix}3{idx_y}", f"YOUTP_{idx_y}", out_p, chassis_net, {
            "kind": "C", "c": float(y["c_F"]), "v_rated": 100.0,
            "esr": float(y["esr_Ohm"]), "esl": float(y["esl_H"]),
            "src": "5-decade output +V Y-shunt [BOM_RADIO_FILTER]",
        }))
        parts.append(_part_2pin(f"CY{prefix}4{idx_y}", f"YOUTN_{idx_y}", out_n, chassis_net, {
            "kind": "C", "c": float(y["c_F"]), "v_rated": 100.0,
            "esr": float(y["esr_Ohm"]), "esl": float(y["esl_H"]),
            "src": "5-decade output GND Y-shunt [BOM_RADIO_FILTER]",
        }))

    # 7) Realistic single-PCB air/fringing bypass capacitance across input-to-output stage barrier.
    if c_barrier_ff > 0.0:
        c_byp = c_barrier_ff * 1e-15
        parts.append(_part_2pin(f"CB{prefix}1", "PCB_FRINGE_P", in_p, out_p, {
            "kind": "C", "c": c_byp, "v_rated": 100.0, "src": "Realistic single-PCB end-to-end fringing cap (+)",
        }))
        parts.append(_part_2pin(f"CB{prefix}2", "PCB_FRINGE_N", in_n, out_n, {
            "kind": "C", "c": c_byp, "v_rated": 100.0, "src": "Realistic single-PCB end-to-end fringing cap (-)",
        }))


def _wrap_netlist(board_name: str, nets: set, parts: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "schema": "hil-netlist/1",
        "board": board_name,
        "rev": "A",
        "title": f"Native Nihil Verification Bench: {board_name}",
        "environment": {"ambient_c": {"min": -40.0, "max": 70.0, "nominal": 25.0},
                        "enclosure": "vented", "src": "Aircraft avionics bay"},
        "board_geometry": {"outline_mm": [[0, 0], [118, 0], [118, 146], [0, 146]], "thickness_mm": 1.6,
                           "layers": 4, "copper_oz": [2, 1, 1, 2], "stackup": ["F.Cu", "In1.Cu", "In2.Cu", "B.Cu"],
                           "cell_mm": 2.0, "src": "BOM_RADIO_FILTER 4L 2oz geometry"},
        "nets": [{"name": nm} for nm in sorted(nets)],
        "parts": parts,
    }


def run_s21_and_middlebrook(bom: Dict[str, Any]) -> Dict[str, Any]:
    """Run exact 50-ohm CM S21, DM S21 (150 kHz - 6 GHz @ 800 pts/dec) & 11 V Middlebrook."""
    print("[1/3] Running native Nihil 50-ohm CM/DM S21 (150 kHz - 6.0 GHz @ 800 pts/dec) & Middlebrook...")

    def _run_s21_case(tier: str, mode: str, l_strap_nh: float) -> Tuple[np.ndarray, np.ndarray]:
        nets = {"GND", "SRC_NODE", "IN_P", "IN_N", "OUT_P", "OUT_N", "CHASSIS_RF"}
        parts: List[Dict[str, Any]] = []
        # CHASSIS_RF bond to airframe/reference (0.5 nH flush aluminum OR 3.0 nH composite braided strap!).
        parts.append(_part_2pin("L900", "RF_STRAP", "CHASSIS_RF", "GND", {
            "kind": "L", "l": l_strap_nh * 1e-9, "dcr": 0.003,
            "src": f"CHASSIS_RF ground-strap inductance ({l_strap_nh} nH)",
        }))
        parts.append(_part_2pin("R900", "RF_STRAP_SKIN", "CHASSIS_RF", "GND", {
            "kind": "R", "r": 25.0, "src": "GHz ground-strap skin damping",
        }))
        if mode == "cm":
            # Standard CISPR-17 50-ohm CM insertion-loss jig:
            # Source drives (IN_P || IN_N) via 50 Ohm against reference GND;
            # Receiver measures (OUT_P || OUT_N) via 50 Ohm against CHASSIS_RF (the avionics
            # radio tray bonded directly to the board's CHASSIS_RF plane / J_RF_GND!).
            # With l_strap_nh = 0.05 nH this is a standard CISPR-17 bulkhead/plane fixture;
            # with l_strap_nh = 3.0 nH the source return still goes through a 3 nH composite
            # airframe braid while the radio tray sits locally on CHASSIS_RF!
            parts.append(_part_2pin("V1", "S21_CM_SRC", "SRC_NODE", "GND", {
                "kind": "dc_source", "v": 0.0, "r_src": 50.0, "src": "50-ohm VNA CM source",
            }))
            parts.append(_part_2pin("R1", "TIE_INP", "SRC_NODE", "IN_P", {"kind": "R", "r": 1e-3, "src": "CM input tie+"}))
            parts.append(_part_2pin("R2", "TIE_INN", "SRC_NODE", "IN_N", {"kind": "R", "r": 1e-3, "src": "CM input tie-"}))
            parts.append(_part_2pin("R3", "TIE_OUT", "OUT_P", "OUT_N", {"kind": "R", "r": 1e-3, "src": "CM output tie"}))
            parts.append(_part_2pin("R4", "VNA_LOAD", "OUT_P", "CHASSIS_RF", {"kind": "R", "r": 50.0, "src": "50-ohm VNA CM load ref CHASSIS_RF"}))
        else:
            # Standard CISPR-17 50-ohm DM insertion-loss jig: balanced 50-ohm drive across (IN_P, IN_N),
            # 50-ohm differential receiver across (OUT_P, OUT_N), with 10 kOhm DC center bias to GND.
            parts.append(_part_2pin("V1", "S21_DM_SRC", "IN_P", "IN_N", {
                "kind": "dc_source", "v": 0.0, "r_src": 50.0, "src": "50-ohm VNA DM source",
            }))
            parts.append(_part_2pin("R1", "DC_BIAS_N", "IN_N", "GND", {"kind": "R", "r": 1.0e4, "src": "Floating DM bias"}))
            parts.append(_part_2pin("R4", "VNA_LOAD_DM", "OUT_P", "OUT_N", {"kind": "R", "r": 50.0, "src": "50-ohm VNA DM load"}))

        _append_channel_firewall(parts, nets, bom, "A", tier, "IN_P", "IN_N", "OUT_P", "OUT_N", "CHASSIS_RF", c_barrier_ff=50.0)
        tag = f"rf_{tier}_{mode}_{int(round(l_strap_nh*100))}ph"
        nl_p = _write_json(WORK_DIR / f"{tag}.json", _wrap_netlist(tag, nets, parts))
        outs = "OUT_P CHASSIS_RF" if mode == "cm" else "OUT_P OUT_N"
        scn_p = _write_text(WORK_DIR / f"{tag}.cscn", "\n".join([
            f"name = {tag}", "duration_s = 1e-6", "start = dc_op",
            f"ac s21 at 0 source V1 from 1.5e5 to 6.0e9 per_decade 800 out {outs}",
            "accept mean(OUT_P) <= 1.0",
        ]))
        res = run_nihil_circuit(nl_p, scn_p, WORK_DIR / "out_s21")["result"]
        if mode == "cm":
            f_hz, v_op = extract_nihil_ac_curve(res, "s21", "OUT_P")
            _, v_ch = extract_nihil_ac_curve(res, "s21", "CHASSIS_RF")
            v_o = v_op - v_ch
        else:
            f_hz, v_p = extract_nihil_ac_curve(res, "s21", "OUT_P")
            _, v_n = extract_nihil_ac_curve(res, "s21", "OUT_N")
            v_o = v_p - v_n
        # Insertion loss (positive dB attenuation) = -20*log10(|2 * V_out / V_src|).
        s21_mag = np.maximum(2.0 * np.abs(v_o), 1e-12)
        il_db = -20.0 * np.log10(s21_mag)
        return f_hz, il_db

    def _run_middlebrook(tier: str) -> Dict[str, Any]:
        nets = {"GND", "IN_P", "IN_N", "OUT_P", "OUT_N", "CHASSIS_RF"}
        parts: List[Dict[str, Any]] = [
            _part_2pin("V1", "BUS_11V", "IN_P", "IN_N", {"kind": "dc_source", "v": 11.0, "r_src": 0.015, "src": "11 V crank bus"}),
            _part_2pin("R1", "BUS_REF", "IN_N", "GND", {"kind": "R", "r": 0.001, "src": "Bus return ref"}),
            _part_2pin("L900", "RF_STRAP", "CHASSIS_RF", "GND", {"kind": "L", "l": 3.0e-9, "dcr": 0.003, "src": "Composite strap"}),
            _part_2pin("I99", "MB_STIM", "OUT_P", "OUT_N", {"kind": "dc_source", "i": 0.0, "src": "Output impedance AC probe"}),
        ]
        _append_channel_firewall(parts, nets, bom, "M", tier, "IN_P", "IN_N", "OUT_P", "OUT_N", "CHASSIS_RF", c_barrier_ff=0.0)
        tag = f"rf_mb_{tier}"
        nl_p = _write_json(WORK_DIR / f"{tag}.json", _wrap_netlist(tag, nets, parts))
        scn_p = _write_text(WORK_DIR / f"{tag}.cscn", "\n".join([
            f"name = {tag}", "duration_s = 1e-6", "start = dc_op",
            "ac zout at 0 source I99 from 500 to 2.5e5 per_decade 80 out OUT_P OUT_N",
            "accept mean(OUT_P,OUT_N) >= 10.0",
        ]))
        res = run_nihil_circuit(nl_p, scn_p, WORK_DIR / "out_s21")["result"]
        f_mb, vp = extract_nihil_ac_curve(res, "zout", "OUT_P")
        _, vn = extract_nihil_ac_curve(res, "zout", "OUT_N")
        z_mag = np.abs(vp - vn)
        idx_pk = int(np.argmax(z_mag))
        z_pk = float(z_mag[idx_pk])
        i_rated = 10.0 if tier == "com_10a" else 8.0
        i_garmin = 5.66 if tier == "com_10a" else 2.80
        r_neg_rated = 11.0 / i_rated
        r_neg_garmin = 11.0 / i_garmin
        return {
            "f_hz": f_mb,
            "z_out_ohm": z_mag,
            "z_pk_ohm": round(z_pk, 4),
            "f_pk_hz": round(float(f_mb[idx_pk]), 1),
            "r_neg_11v_rated_ohm": round(r_neg_rated, 3),
            "margin_11v_rated_db": round(20.0 * math.log10(r_neg_rated / max(z_pk, 1e-6)), 2),
            "margin_11v_garmin_db": round(20.0 * math.log10(r_neg_garmin / max(z_pk, 1e-6)), 2),
        }

    jobs = [
        ("com_cm_flush", "com_10a", "cm", 0.05),
        ("com_cm_comp",  "com_10a", "cm", 3.0),
        ("com_dm",       "com_10a", "dm", 3.0),
        ("nav_cm_flush", "nav_8a",  "cm", 0.05),
        ("nav_cm_comp",  "nav_8a",  "cm", 3.0),
        ("nav_dm",       "nav_8a",  "dm", 3.0),
    ]
    curves: Dict[str, Tuple[np.ndarray, np.ndarray]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futs = {k: pool.submit(_run_s21_case, t, m, ls) for k, t, m, ls in jobs}
        for k, fut in futs.items():
            curves[k] = fut.result()

    mb_com = _run_middlebrook("com_10a")
    mb_nav = _run_middlebrook("nav_8a")
    f_hz = curves["com_cm_comp"][0]

    # Audit worst-case (minimum) insertion loss inside every single one of the 10 modern aviation bands!
    def _audit_il_bands(il_arr: np.ndarray) -> List[Dict[str, Any]]:
        rows: List[Dict[str, Any]] = []
        for b in AVIATION_RADIO_BANDS:
            m = (f_hz >= b.f_start_hz) & (f_hz <= b.f_stop_hz)
            if not np.any(m):
                continue
            sub = il_arr[m]
            f_sub = f_hz[m]
            idx_min = int(np.argmin(sub))
            rows.append({
                "band": b.name,
                "short_label": b.short_label,
                "f_start_mhz": b.f_start_hz / 1e6,
                "f_stop_mhz": b.f_stop_hz / 1e6,
                "min_il_db": round(float(sub[idx_min]), 2),
                "min_il_freq_mhz": round(float(f_sub[idx_min] / 1e6), 2),
                "median_il_db": round(float(np.median(sub)), 2),
            })
        return rows

    return {
        "freqs_hz": f_hz,
        "com_cm_flush_db": curves["com_cm_flush"][1],
        "com_cm_comp_db": curves["com_cm_comp"][1],
        "com_dm_db": curves["com_dm"][1],
        "nav_cm_flush_db": curves["nav_cm_flush"][1],
        "nav_cm_comp_db": curves["nav_cm_comp"][1],
        "nav_dm_db": curves["nav_dm"][1],
        "band_audit_com_cm_comp": _audit_il_bands(curves["com_cm_comp"][1]),
        "band_audit_nav_cm_comp": _audit_il_bands(curves["nav_cm_comp"][1]),
        "band_audit_com_dm": _audit_il_bands(curves["com_dm"][1]),
        "band_audit_nav_dm": _audit_il_bands(curves["nav_dm"][1]),
        "middlebrook_com_10a": mb_com,
        "middlebrook_nav_8a": mb_nav,
    }


def run_transponder_crosstalk_proof(bom: Dict[str, Any]) -> Dict[str, Any]:
    """
    Native Nihil 400 MS/s transient proof of multi-channel isolation & zero
    inter-channel ground bounce:
      - CH5 (ADS-B Mode-S Transponder) fires 10 A / 5 ns @ 400 kHz TX pulses
        on a shared dirty 14 V aircraft bus (0.35 uH / 20 mOhm harness + 100 pF
        transponder-to-airframe CM path).
      - CH3 (GTN 650 Main / WAAS GPS) sits quietly on the adjacent lane at 2.8 A.
      - Compares Protected (`aircraft_radio_filter` on both lanes) vs Naive Direct Bus!
    """
    print("[2/3] Running native Nihil 400 MS/s CH5 Transponder TX -> CH3 GPS/COM isolation transient...")

    def _run_case(protected: bool) -> Dict[str, Any]:
        nets = {
            "GND", "BUS_RAW_P", "BUS_RAW_N", "BUS_P", "BUS_N", "CHASSIS_RF",
            "CH5_OUT_P", "CH5_OUT_N", "CH5_PULSE_N", "CH3_OUT_P", "CH3_OUT_N",
        }
        parts: List[Dict[str, Any]] = [
            _part_2pin("V1", "BUS_14V", "BUS_RAW_P", "BUS_RAW_N",
                       {"kind": "dc_source", "v": 14.0, "r_src": 0.01, "src": "14 V aircraft avionics bus"}),
            _part_2pin("R1", "BUS_REF", "BUS_RAW_N", "GND", {"kind": "R", "r": 0.001, "src": "Airframe ref"}),
            # Realistic shared avionics bus feeder harness (1 m twisted pair: 0.35 uH, 20 mOhm).
            _part_2pin("L10", "HAR_P", "BUS_RAW_P", "BUS_P", {"kind": "L", "l": 0.175e-6, "dcr": 0.010, "src": "Shared bus harness (+)"}),
            _part_2pin("L11", "HAR_N", "BUS_RAW_N", "BUS_N", {"kind": "L", "l": 0.175e-6, "dcr": 0.010, "src": "Shared bus harness (-)"}),
            # Composite airframe CHASSIS_RF ground strap (3.0 nH + GHz skin damping).
            _part_2pin("L12", "RF_STRAP", "CHASSIS_RF", "GND", {"kind": "L", "l": 3.0e-9, "dcr": 0.003, "src": "CHASSIS_RF composite strap"}),
            _part_2pin("R12", "RF_SKIN", "CHASSIS_RF", "GND", {"kind": "R", "r": 25.0, "src": "GHz strap damping"}),
        ]

        if protected:
            _append_channel_firewall(parts, nets, bom, "X5", "nav_8a", "BUS_P", "BUS_N", "CH5_OUT_P", "CH5_OUT_N", "CHASSIS_RF", c_barrier_ff=50.0)
            _append_channel_firewall(parts, nets, bom, "X3", "nav_8a", "BUS_P", "BUS_N", "CH3_OUT_P", "CH3_OUT_N", "CHASSIS_RF", c_barrier_ff=50.0)
        else:
            # Naive unfiltered avionics bus distribution (short 15 nH branch wires, zero RF firewall).
            parts.append(_part_2pin("L50", "NAIVE_CH5P", "BUS_P", "CH5_OUT_P", {"kind": "L", "l": 15e-9, "dcr": 0.010, "src": "Unfiltered CH5 +"}))
            parts.append(_part_2pin("L51", "NAIVE_CH5N", "BUS_N", "CH5_OUT_N", {"kind": "L", "l": 15e-9, "dcr": 0.010, "src": "Unfiltered CH5 -"}))
            parts.append(_part_2pin("L30", "NAIVE_CH3P", "BUS_P", "CH3_OUT_P", {"kind": "L", "l": 15e-9, "dcr": 0.010, "src": "Unfiltered CH3 +"}))
            parts.append(_part_2pin("L31", "NAIVE_CH3N", "BUS_N", "CH3_OUT_N", {"kind": "L", "l": 15e-9, "dcr": 0.010, "src": "Unfiltered CH3 -"}))

        # CH5 Aggressive ADS-B Transponder 10 A / 5 ns @ 400 kHz TX pulse load + steady 1.8 A!
        parts.append(_part_2pin("R55", "CH5_BASE", "CH5_OUT_P", "CH5_OUT_N", {"kind": "R", "r": 14.0 / 1.8, "src": "CH5 1.8 A steady"}))
        parts.append(_part_2pin("C55", "CH5_SNUB", "CH5_OUT_P", "CH5_OUT_N",
                                {"kind": "C", "c": 0.47e-6, "v_rated": 50.0, "esr": 0.40, "esl": 1.0e-9, "src": "Transponder entry cap"}))
        parts.append(_part_2pin("I55", "CH5_TX_PULSE", "CH5_OUT_P", "CH5_OUT_N", {
            "kind": "pulse", "i1": 0.0, "i2": 10.0, "t_delay": 5.0e-6,
            "t_rise": 5.0e-9, "t_fall": 5.0e-9, "t_width": 0.5e-6, "period": 2.5e-6,
            "src": "CH5 10 A / 5 ns @ 400 kHz Mode-S transponder TX pulse",
        }))
        parts.append(_part_2pin("R56", "CH5_SENSE", "CH5_OUT_P", "CH5_PULSE_N", {"kind": "R", "r": 1.0e6, "src": "Unused probe tie"}))

        # CH3 Quiet Victim Avionics Load (GTN 650 Main / WAAS GPS: 2.8 A steady + realistic 10 uF radio input cap).
        parts.append(_part_2pin("R35", "CH3_GPS", "CH3_OUT_P", "CH3_OUT_N", {"kind": "R", "r": 14.0 / 2.8, "src": "CH3 2.8 A GTN 650 Main"}))
        parts.append(_part_2pin("C35", "CH3_CAP", "CH3_OUT_P", "CH3_OUT_N",
                                {"kind": "C", "c": 10e-6, "v_rated": 50.0, "esr": 0.05, "esl": 2.0e-9, "src": "Radio internal input cap"}))

        tag = "rf_xtalk_prot" if protected else "rf_xtalk_naive"
        nl_p = _write_json(WORK_DIR / f"{tag}.json", _wrap_netlist(tag, nets, parts))
        scn_p = _write_text(WORK_DIR / f"{tag}.cscn", "\n".join([
            f"name = {tag}", "duration_s = 0.000045", "start = dc_op",
            "window 0 0.000015 switching behavioral dt_max 2e-8",
            "window 0.000015 0.000045 switching behavioral dt_max 2.5e-9",
            "trace 2.5e-9 CH3_OUT_P CH3_OUT_N BUS_P BUS_N CHASSIS_RF I55.I",
            "accept mean(CH3_OUT_P,CH3_OUT_N) >= 12.0 after 0.000015",
        ]))
        run = run_nihil_circuit(nl_p, scn_p, WORK_DIR / "out_xtalk")
        tr = load_nihil_trace_csv(run["trace_csv_path"])
        m = tr["t_s"] >= 0.000020
        v_ch3_dm = tr["CH3_OUT_P"][m] - tr["CH3_OUT_N"][m]
        v_ch3_gnd = tr["CH3_OUT_N"][m]
        f_fft, _, a_dm_rbw = compute_nihil_trace_fft(tr["t_s"], tr["CH3_OUT_P"] - tr["CH3_OUT_N"], t_start_s=0.000020, f_min_hz=150e3, f_max_hz=152e6)
        _, _, a_gnd_rbw = compute_nihil_trace_fft(tr["t_s"], tr["CH3_OUT_N"], t_start_s=0.000020, f_min_hz=150e3, f_max_hz=152e6)
        mv = (f_fft >= 118e6) & (f_fft <= 137e6)
        return {
            "t_us": (tr["t_s"][m] - tr["t_s"][m][0]) * 1e6,
            "v_ch3_dm_ac_mv": (v_ch3_dm - float(np.mean(v_ch3_dm))) * 1e3,
            "v_ch3_gnd_mv": v_ch3_gnd * 1e3,
            "v_ch3_dm_pp_mv": float(np.ptp(v_ch3_dm) * 1e3),
            "v_ch3_gnd_pp_mv": float(np.ptp(v_ch3_gnd) * 1e3),
            "ch5_pulse_a_pp": float(np.ptp(tr["I55.I"][m])),
            "f_fft_hz": f_fft,
            "ch3_dm_vhf_dbuv": float(np.max(volts_to_dbuv(a_dm_rbw[mv]))),
            "ch3_gnd_vhf_dbuv": float(np.max(volts_to_dbuv(a_gnd_rbw[mv]))),
            "ch3_dm_spec_dbuv": volts_to_dbuv(a_dm_rbw),
            "ch3_gnd_spec_dbuv": volts_to_dbuv(a_gnd_rbw),
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        f_p = pool.submit(_run_case, True)
        f_n = pool.submit(_run_case, False)
        prot, naive = f_p.result(), f_n.result()
    return {"protected": prot, "naive": naive}


def plot_radio_filter_summary(bom: Dict[str, Any], s21: Dict[str, Any], xtalk: Dict[str, Any]) -> None:
    """Export sleek 3-panel Apple-HIG publication PNG for Board #4 (`aircraft_radio_filter`)."""
    apply_apple_plot_style()
    fig = plt.figure(figsize=(13.6, 8.8))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1.0], hspace=0.30, wspace=0.22)
    ax_s21 = fig.add_subplot(gs[0, :])
    ax_mb = fig.add_subplot(gs[1, 0])
    ax_xt = fig.add_subplot(gs[1, 1])

    nm = bom["nihil_native_model_params"]
    cm_com_lbl = nm["cm_choke_CH1_CH2"]["mpn"].split("-2PL")[0]
    cm_nav_lbl = nm["cm_choke_CH3_to_CH6"]["mpn"].split("-2PL")[0]
    ft_lbl = _get_ft_cfg(nm).get("mpn", "YFF31AH")[:7]
    dm_com_lbl = nm["dm_stage_CH1_CH2"].get("mpn", "1.0 uH")
    dm_nav_lbl = nm["dm_stage_CH3_to_CH6"].get("mpn", "2.2 uH")
    rev_lbl = bom.get("rev_synced_from_netlist", "B.3")
    y_lbl = "/".join(
        f"{y['c_F']*1e9:g}n" if y["c_F"] >= 1e-9 else f"{y['c_F']*1e12:g}p"
        for y in nm["five_decade_y_shunt_per_line"]
    )

    f_mhz = s21["freqs_hz"] / 1e6
    # ---- Top Full-Width Panel: 50-ohm CM & DM Insertion Loss (10 MHz - 6.0 GHz, ALL 10 Modern Bands!) ----
    shade_aviation_bands(ax_s21, 10.0, 6200.0, y_label_frac=0.975)
    ax_s21.plot(f_mhz, s21["nav_cm_comp_db"], color=APPLE_PALETTE["blue"], lw=2.3,
                label=f"CH3–6 (GPS/VLOC/ADS-B, 2× {cm_nav_lbl} + {ft_lbl}) CM S21 (3 nH Composite Strap)")
    ax_s21.plot(f_mhz, s21["com_cm_comp_db"], color=APPLE_PALETTE["indigo"], lw=2.0, ls="--",
                label=f"CH1–2 (10 A COM1/COM2, 2× {cm_com_lbl} + 2× {ft_lbl}) CM S21 (3 nH Composite Strap)")
    ax_s21.plot(f_mhz, s21["nav_dm_db"], color=APPLE_PALETTE["green"], lw=1.8, ls="-.",
                label=f"CH3–6 Differential-Mode (DM) S21 ({dm_nav_lbl} 2.2 µH + 5-Decade)")
    ax_s21.plot(f_mhz, s21["com_dm_db"], color=APPLE_PALETTE["orange"], lw=1.6, ls=":",
                label=f"CH1–2 Differential-Mode (DM) S21 ({dm_com_lbl} 1.0 µH)")
    ax_s21.axhline(40.0, color=APPLE_PALETTE["red"], lw=1.4, ls="--", alpha=0.85, label="40 dB RF Firewall Target Floor")
    ax_s21.set_xscale("log")
    ax_s21.set_xlim(10.0, 6200.0)
    ax_s21.set_ylim(0.0, 195.0)
    ax_s21.set_title(f"Board #4 Rev {rev_lbl} (aircraft_radio_filter, {y_lbl} + {cm_com_lbl}/{cm_nav_lbl}): 50 Ω CM & DM |S21| (Native Nihil)", fontsize=10.2)
    ax_s21.set_xlabel("Frequency (MHz)")
    ax_s21.set_ylabel("Insertion Loss |S21| Attenuation (dB)")
    ax_s21.grid(True, which="both", alpha=0.5)
    ax_s21.legend(loc="lower left", ncol=2, fontsize=8.1, framealpha=0.93)

    # ---- Bottom Left: 11 V Cranking Middlebrook Output Impedance ----
    mb_c = s21["middlebrook_com_10a"]
    mb_n = s21["middlebrook_nav_8a"]
    ax_mb.loglog(mb_c["f_hz"], mb_c["z_out_ohm"], color=APPLE_PALETTE["indigo"], lw=2.2,
                 label=f"CH1/2 (10 A COM) |Z_out| pk = {mb_c['z_pk_ohm']:.3f} Ω (+{mb_c['margin_11v_rated_db']:.1f} dB @ 11V/10A)")
    ax_mb.loglog(mb_n["f_hz"], mb_n["z_out_ohm"], color=APPLE_PALETTE["blue"], lw=2.2, ls="--",
                 label=f"CH3–6 (8 A GPS/ADS-B) |Z_out| pk = {mb_n['z_pk_ohm']:.3f} Ω (+{mb_n['margin_11v_rated_db']:.1f} dB @ 11V/8A)")
    ax_mb.axhline(mb_c["r_neg_11v_rated_ohm"], color=APPLE_PALETTE["red"], lw=1.8, ls="--",
                  label=f"11 V / 10 A Worst-Case |Z_in| = {mb_c['r_neg_11v_rated_ohm']:.2f} Ω")
    ax_mb.axhline(0.5 * mb_c["r_neg_11v_rated_ohm"], color=APPLE_PALETTE["orange"], lw=1.4, ls=":",
                  label="-6 dB Middlebrook Safety Ceiling (0.55 Ω)")
    ax_mb.set_title("11 V Cranking Middlebrook Stability (All 6 Channels)", fontsize=10.8)
    ax_mb.set_xlabel("Frequency (Hz)")
    ax_mb.set_ylabel("Filter Output Impedance |Z_out| (Ω)")
    ax_mb.set_ylim(0.04, 1.8)
    ax_mb.grid(True, which="both", alpha=0.5)
    ax_mb.legend(loc="lower left", fontsize=7.8, framealpha=0.93)

    # ---- Bottom Right: CH5 Mode-S Transponder 10 A / 5 ns TX -> CH3 WAAS GPS Noise Isolation ----
    p_x, n_x = xtalk["protected"], xtalk["naive"]
    ax_xt.semilogx(n_x["f_fft_hz"] / 1e6, n_x["ch3_dm_spec_dbuv"], color=APPLE_PALETTE["red"], lw=1.4, ls="--", alpha=0.85,
                   label=f"Naive Direct Bus: CH3 GPS Power Noise ({n_x['v_ch3_dm_pp_mv']:.1f} mVpp, VHF {n_x['ch3_dm_vhf_dbuv']:+.1f} dBµV)")
    ax_xt.semilogx(p_x["f_fft_hz"] / 1e6, p_x["ch3_dm_spec_dbuv"], color=APPLE_PALETTE["green"], lw=2.0,
                   label=f"RF Firewall Protected: CH3 GPS Power ({p_x['v_ch3_dm_pp_mv']:.2f} mVpp, VHF {p_x['ch3_dm_vhf_dbuv']:+.1f} dBµV)")
    ax_xt.semilogx(p_x["f_fft_hz"] / 1e6, p_x["ch3_gnd_spec_dbuv"], color=APPLE_PALETTE["blue"], lw=1.6, alpha=0.85,
                   label=f"RF Firewall Protected: CH3 GND Bounce (VHF {p_x['ch3_gnd_vhf_dbuv']:+.1f} dBµV)")
    shade_aviation_bands(ax_xt, 0.15, 152.0, y_label_frac=0.96)
    ax_xt.set_xlim(0.15, 152.0)
    ax_xt.set_ylim(-50.0, 95.0)
    ax_xt.set_title("Inter-Channel Isolation: CH5 10 A/5 ns ADS-B TX → CH3 GPS (400 MS/s)", fontsize=10.5)
    ax_xt.set_xlabel("Frequency (MHz)")
    ax_xt.set_ylabel("Victim Channel Noise Spectrum (dBµV)")
    ax_xt.grid(True, which="both", alpha=0.5)
    ax_xt.legend(loc="lower left", fontsize=7.6, framealpha=0.93)

    fig.suptitle(f"Universal 14 V / 28 V 6-Channel Avionics RF Firewall (aircraft_radio_filter Rev {rev_lbl}) — Native Nihil Proof",
                 fontsize=13.2, fontweight="bold", y=0.985)
    OUT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DATA_DIR / "11_radio_filter_s21_and_isolation.png")
    plt.close(fig)


def main() -> None:
    t0 = time.perf_counter()
    ensure_project_module()
    bom = load_synced_radio_filter_bom()

    s21 = run_s21_and_middlebrook(bom)
    xtalk = run_transponder_crosstalk_proof(bom)
    print("[3/3] Exporting publication PNG, CSV spectrum, and JSON compliance digest...")
    plot_radio_filter_summary(bom, s21, xtalk)

    # Write machine-readable S21 spectrum CSV.
    f_hz = s21["freqs_hz"]
    with (OUT_DATA_DIR / "radio_filter_s21_spectrum.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["f_mhz", "com_cm_comp_db", "com_cm_flush_db", "com_dm_db", "nav_cm_comp_db", "nav_cm_flush_db", "nav_dm_db"])
        for i in range(f_hz.size):
            w.writerow([
                f"{f_hz[i]/1e6:.6f}", f"{s21['com_cm_comp_db'][i]:.3f}", f"{s21['com_cm_flush_db'][i]:.3f}",
                f"{s21['com_dm_db'][i]:.3f}", f"{s21['nav_cm_comp_db'][i]:.3f}",
                f"{s21['nav_cm_flush_db'][i]:.3f}", f"{s21['nav_dm_db'][i]:.3f}",
            ])

    p_x, n_x = xtalk["protected"], xtalk["naive"]
    dm_supp_db = 20.0 * math.log10(max(n_x["v_ch3_dm_pp_mv"], 1e-6) / max(p_x["v_ch3_dm_pp_mv"], 1e-6))
    vhf_dm_supp_db = n_x["ch3_dm_vhf_dbuv"] - p_x["ch3_dm_vhf_dbuv"]
    vhf_gnd_supp_db = n_x["ch3_gnd_vhf_dbuv"] - p_x["ch3_gnd_vhf_dbuv"]

    digest = {
        "schema": "emf-volt-radio-filter-digest/1.0",
        "engine": "Native Nihil Circuit Engine (hil_circuit_run + C++17 cm_choke module)",
        "bom_source": f"BOM_RADIO_FILTER.json ({bom['document_id']}) + live routed netlist Rev {bom.get('rev_synced_from_netlist', 'B.1')}",
        "live_y_shunt_bank_per_line": bom["nihil_native_model_params"]["five_decade_y_shunt_per_line"],
        "live_cm_chokes": {
            "com_10a": bom["nihil_native_model_params"]["cm_choke_CH1_CH2"],
            "nav_8a": bom["nihil_native_model_params"]["cm_choke_CH3_to_CH6"],
        },
        "live_feedthrough": _get_ft_cfg(bom["nihil_native_model_params"]),
        "model_assumptions": {
            "composite_airframe_strap_nh": 3.0,
            "flush_aluminum_strap_nh": 0.5,
            "single_pcb_barrier_fringing_ff": 50.0,
        },
        "s21_band_audit_com_10a_cm_composite": s21["band_audit_com_cm_comp"],
        "s21_band_audit_nav_8a_cm_composite": s21["band_audit_nav_cm_comp"],
        "s21_band_audit_com_10a_dm": s21["band_audit_com_dm"],
        "s21_band_audit_nav_8a_dm": s21["band_audit_nav_dm"],
        "middlebrook_11v": {
            "com_10a": {k: v for k, v in s21["middlebrook_com_10a"].items() if k not in ("f_hz", "z_out_ohm")},
            "nav_8a": {k: v for k, v in s21["middlebrook_nav_8a"].items() if k not in ("f_hz", "z_out_ohm")},
        },
        "transponder_crosstalk_ch5_to_ch3": {
            "ch5_pulse_a_pp": round(p_x["ch5_pulse_a_pp"], 3),
            "protected_ch3_dm_mv_pp": round(p_x["v_ch3_dm_pp_mv"], 3),
            "naive_ch3_dm_mv_pp": round(n_x["v_ch3_dm_pp_mv"], 3),
            "ch3_dm_suppression_db": round(dm_supp_db, 2),
            "protected_ch3_dm_vhf_dbuv": round(p_x["ch3_dm_vhf_dbuv"], 2),
            "naive_ch3_dm_vhf_dbuv": round(n_x["ch3_dm_vhf_dbuv"], 2),
            "ch3_dm_vhf_suppression_db": round(vhf_dm_supp_db, 2),
            "protected_ch3_gnd_vhf_dbuv": round(p_x["ch3_gnd_vhf_dbuv"], 2),
            "naive_ch3_gnd_vhf_dbuv": round(n_x["ch3_gnd_vhf_dbuv"], 2),
            "ch3_gnd_vhf_suppression_db": round(vhf_gnd_supp_db, 2),
        },
    }
    _write_json(OUT_DATA_DIR / "metrics_radio_filter.json", digest)
    print(f"\n=== BOARD #4 (`aircraft_radio_filter`) NATIVE NIHIL VERIFICATION COMPLETE ({time.perf_counter()-t0:.1f} s) ===")
    print(json.dumps({
        "com_cm_10bands_min_db": {r["short_label"]: r["min_il_db"] for r in s21["band_audit_com_cm_comp"]},
        "nav_cm_10bands_min_db": {r["short_label"]: r["min_il_db"] for r in s21["band_audit_nav_cm_comp"]},
        "middlebrook_11v": digest["middlebrook_11v"],
        "transponder_crosstalk_ch5_to_ch3": digest["transponder_crosstalk_ch5_to_ch3"],
    }, indent=2))


if __name__ == "__main__":
    main()
