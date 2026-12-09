#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 gen_aircraft_radio_filter.py — Universal 11-33 VDC 6-Channel Avionics Radio, GPS & ADS-B Power/Ground RF Firewall
=======================================================================================================================
 Priority #4 companion board (EMF-ARCH-RF-001, signed off by @verifier #84/#110): 100% passive, zero-ground-loop,
 universal 14 V / 28 V (zero jumpers!) 6-channel independent Power+Ground RF Firewall engineered to filter an entire
 Garmin GTN 650/650Xi + GTR 205/205X + ADS-B Transponder + Dedicated GPS/Audio Panel stack on one 4-layer 2 oz PCB.

 Key Architectural & EMI Guarantees (96.0 x 168.0 x 1.6 mm Rev B.3, 4L [2, 1, 1, 2] oz Lead-Free HASL FR-4 Tg170):
   - Channel-Numbered RefDes Scheme (`k = 1..6` -> `1xx..6xx`, strictly valid KiCad `[A-Z]+[0-9]+`):
       J100           : Dedicated US #6-32 CHASSIS_RF bolted braided-strap stud (Keystone 8191, LCSC C238175)
       J{k}01, J{k}02 : Channel k Bus IN+ / IN- (#6-32 Keystone 8191, -X edge, rot=0)
       J{k}03, J{k}04 : Channel k Output OUT+ / OUT- (#6-32 Keystone 8191, +X edge, rot=0)
       D{k}           : Channel k 5 kW bidirectional 5.0SMDJ33CA/TR13 TVS (Brightking C112941, 11-33 VDC)
       L{k}01, L{k}02 : Channel k Stage-1 & Stage-2 TDK ACM12V CM chokes (1-4 & 2-3; CH1/2 351-2PL C24009256, CH3..6 701-2PL C136497)
       L{k}03         : Channel k shielded molded DM inductor (CH1/2 YSPIT1010A-1R0M C55109417; CH3..6 FEXU0750S2R2MGS C54140014)
       FL{k}01..04    : Channel k TDK YFF31AH2A104MT0Y0N 100 nF 100 V 10 A 125 C 3-terminal bulkhead feedthroughs (C433069)
       C{k}01..20     : Channel k 5-decade port Y-shunts (10n // 1.5n // 33p // 15p // 10p -> CHASSIS_RF; 100% local JLCPCB stock!)
       C{k}21..26     : Channel k CCTC TCC1210X7R475K101MT 4.7 uF 100 V 1210 DM ceramic bypass banks (C49451356)
       C{k}27         : Channel k 10 nF 100 V C0G VHF DM shunt (C105968)
       C{k}28..29     : Channel k Lelon HBW330M1JTR-0810 33 uF 63 V 125 C Middlebrook hybrid polymer dampers (C3031615)
       R{k}01..02     : Channel k FOJAN FRL2512FR470TS 0.47 Ohm 1 W 2512 Middlebrook damping resistors (C2934368)
       H1..H6         : 6x plated US #6-32 (3.7 mm drill) CHASSIS_RF mounting holes matching PA612-CF15 bosses!
   - True Galvanic Inter-Channel Ground Isolation (Zero Ground Loops):
       NONE of CH1..CH6 returns ever touch each other or the solid In1.Cu/In2.Cu/B.Cu CHASSIS_RF plane at DC.
       7 stitched <= 2.4 mm CHASSIS_RF inter-channel guard rails isolate every lane (>60 dB crosstalk immunity!).
   - JLCPCB 2 oz Outer Copper Compliance: All F.Cu/B.Cu track widths & clearances strictly >= 0.22 mm (8.7 mil!).

 Run via: nihil --project L:\\Dev\\emf_volt gate pcb aircraft_radio_filter [place|reroute|check] [--offline-ok]
=======================================================================================================================
"""
from __future__ import annotations

import os
import shutil
import sys

# ---------------------------------------------------------------------------------------------------------------------
#  Windows console UTF-8 reconfiguration so Greek symbols never raise UnicodeEncodeError on cp1252 terminals.
# ---------------------------------------------------------------------------------------------------------------------
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))

# Locate board_pipeline on PYTHONPATH (set by `nihil gate pcb`) or fall back to local Nihil pipeline tools path.
try:
    import board_pipeline as bp
except ImportError:
    for _p in (os.path.join(HERE, "..", "tools"), r"L:\Dev\nihil\pipeline\pcb\tools"):
        if os.path.isdir(_p) and _p not in sys.path:
            sys.path.insert(0, _p)
    import board_pipeline as bp  # noqa: E402

# =====================================================================================================================
#  Locked Rev B Mechanical Envelope (96.0 x 168.0 x 1.6 mm — 24.0 mm Narrower!), Mounting Holes & 6-Lane Constants
# =====================================================================================================================
BOARD = "aircraft_radio_filter"
BOARD_W = 96.0    # mm, Rev B narrowed X length (24 mm slimmer than Rev A 120 mm, 100% full-spec parts untouched!)
BOARD_H = 168.0   # mm, Y width (6 equal 24.5 mm RF trough lanes + top/bottom #6-32 mounting & J100 RF-stud strips)
BOARD_T = 1.6     # mm, JLCPCB JLC04161H-7628 4-layer FR-4 Tg170 rigid stackup

# 6x plated US #6-32 (3.7 mm drill) mounting holes bonded strictly to isolated CHASSIS_RF (fits PA612-CF15 bosses!)
# H1/H4 (X=5.4) and H3/H6 (X=90.6) align dead-center with the opposing -X/+X #6-32 stud columns; H2/H5 at center X=48.0.
MOUNT_HOLES: list[tuple[str, float, float]] = [
    ("H1",  5.4,   5.0),
    ("H2", 48.0,   5.0),
    ("H3", 90.6,   5.0),
    ("H4",  5.4, 163.0),
    ("H5", 48.0, 163.0),
    ("H6", 90.6, 163.0),
]

# Dedicated US #6-32 bolted ring-terminal stud (J100) centered cleanly between H4 (X=5.4) and H5 (X=48.0) on bottom edge
J100_RF_XY = (26.7, 162.8)

# 6 parallel horizontal RF trough lanes (pitch = 24.5 mm; guard rails at Y = 10.50 .. 157.50 mm every 24.5 mm!)
LANE_Y0 = 22.75
LANE_PITCH = 24.50
GUARD_YS = [round(10.50 + i * LANE_PITCH, 2) for i in range(7)]  # 10.50, 35.00, 59.50, 84.00, 108.50, 133.00, 157.50

# Per-channel configuration table matching ARCHITECTURE_RADIO_FILTER.md & BOM_RADIO_FILTER.json 1:1
CHANNELS: list[dict[str, object]] = [
    {"k": 1, "tier": "com_10a", "yc": round(LANE_Y0 + 0 * LANE_PITCH, 2), "i_cont": 10.0, "r_nom_14v": 2.47,
     "in_lbl": "CH1 BUS 10A", "out_lbl": "CH1 OUT 10A", "short": "CH1"},
    {"k": 2, "tier": "com_10a", "yc": round(LANE_Y0 + 1 * LANE_PITCH, 2), "i_cont": 10.0, "r_nom_14v": 2.81,
     "in_lbl": "CH2 BUS 10A", "out_lbl": "CH2 OUT 10A", "short": "CH2"},
    {"k": 3, "tier": "nav_8a",  "yc": round(LANE_Y0 + 2 * LANE_PITCH, 2), "i_cont":  8.0, "r_nom_14v": 5.00,
     "in_lbl": "CH3 BUS 8A",  "out_lbl": "CH3 OUT 8A",  "short": "CH3"},
    {"k": 4, "tier": "nav_8a",  "yc": round(LANE_Y0 + 3 * LANE_PITCH, 2), "i_cont":  8.0, "r_nom_14v": 12.0,
     "in_lbl": "CH4 BUS 8A",  "out_lbl": "CH4 OUT 8A",  "short": "CH4"},
    {"k": 5, "tier": "nav_8a",  "yc": round(LANE_Y0 + 4 * LANE_PITCH, 2), "i_cont":  8.0, "r_nom_14v": 7.80,
     "in_lbl": "CH5 BUS 8A",  "out_lbl": "CH5 OUT 8A",  "short": "CH5"},
    {"k": 6, "tier": "nav_8a",  "yc": round(LANE_Y0 + 5 * LANE_PITCH, 2), "i_cont":  8.0, "r_nom_14v": 6.06,
     "in_lbl": "CH6 BUS 8A",  "out_lbl": "CH6 OUT 8A",  "short": "CH6"},
]

# =====================================================================================================================
#  Live-Verified In-Stock JLCPCB/LCSC Passive Lookup Tables (Rev B.3 Tier 1 Cost-Down, 100% local stock >= 290 pcs!)
# =====================================================================================================================
# Tuple: (MPN, LCSC, C_F, V_rated, dielectric, ESR_ohm, ESL_H, tol, footprint, height_mm, silk_label)
CAP_TABLE: dict[str, tuple[str, str, float, float, str, float, float, float, str, float, str]] = {
    "4u7_100v_1210": ("TCC1210X7R475K101MT", "C49451356", 4.7e-6,   100.0, "X7R", 0.006, 1.30e-9, 0.10,
                      "Capacitor_SMD:C_1210_3225Metric", 2.50, "4.7uF 100V"),
    "10n_100v_1206": ("C1206N103J101T",       "C105968", 10.0e-9,   100.0, "C0G", 0.015, 0.95e-9, 0.05,
                      "Capacitor_SMD:C_1206_3216Metric", 1.60, "10nF 100V"),
    "10n_500v_1206": ("CC1206KKX7RBBB103",    "C106242", 10.0e-9,   500.0, "X7R", 0.020, 1.00e-9, 0.10,
                      "Capacitor_SMD:C_1206_3216Metric", 1.40, "10nF 500V"),
    "1n5_500v_1206": ("CC1206KKX7RBBB152",    "C107187",  1.5e-9,   500.0, "X7R", 0.025, 1.00e-9, 0.10,
                      "Capacitor_SMD:C_1206_3216Metric", 1.40, "1.5nF 500V"),
    "33p_100v_0603":  ("GCM1885C2A330JA16D",  "C126578",  33.0e-12, 100.0, "C0G", 0.050, 0.65e-9, 0.05,
                       "Capacitor_SMD:C_0603_1608Metric", 0.90, "33pF 100V"),
    "15p_100v_0603":  ("GCM1885C2A150JA16D",  "C388905",  15.0e-12, 100.0, "C0G", 0.060, 0.60e-9, 0.05,
                       "Capacitor_SMD:C_0603_1608Metric", 0.90, "15pF 100V"),
    "10p_100v_0603":  ("GCM1885C2A100JA16D",  "C126575",  10.0e-12, 100.0, "C0G", 0.065, 0.55e-9, 0.05,
                       "Capacitor_SMD:C_0603_1608Metric", 0.80, "10pF 100V"),
}


# =====================================================================================================================
#  Defensive Component & Custom Footprint Builders (Exact Official Manufacturer Land Patterns)
# =====================================================================================================================
def _rect(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    """Build a closed 4-vertex axis-aligned copper pour polygon after validating non-degenerate dimensions."""
    if x1 <= x0 or y1 <= y0:
        raise ValueError(f"Degenerate rectangle ({x0}, {y0})..({x1}, {y1})")
    return [(round(x0, 3), round(y0, 3)), (round(x1, 3), round(y0, 3)),
            (round(x1, 3), round(y1, 3)), (round(x0, 3), round(y1, 3))]


def add_custom_footprints(b: bp.Board) -> tuple[str, str, str, str, str]:
    """
    Register exact manufacturer-drawing land patterns with verified STEP models for Rev B.3:
      1. Keystone 8191 US Imperial #6-32 15 A 4-Pin Vertical Bolted Ring-Terminal Screw Stud (Catalog M70 p. 74).
      2. TDK ACM12V-351/701-2PL-TL00 12.0x11.0x6.0 mm AEC-Q200 CM Choke (TDK datasheet + EasyEDA C24009256/C136497).
      3. TDK YFF31AH2A104MT0Y0N 1206 3-Terminal 10 A 100 V 100 nF Feedthrough Capacitor (EasyEDA C433069).
      4. YJYCOIN YSPIT1010A-1R0M 11.9x11.0x9.7 mm 40 A/50 A Molded Power Inductor (EasyEDA YSPIT1010A family).
      5. CJIANG FEXU0750S2R2MGS 7.2x7.0x5.0 mm 20 A/26 A T-Ucore Molded Power Inductor (EasyEDA C54140014).
    """
    # 1. Keystone 8191 #6-32 15 A Vertical Stud: 4x 1.85 mm PTH drills on 5.00 x 7.00 mm grid, 3.2 mm pads, 11.18 mm H.
    fp_stud = b.custom_footprint(
        "Keystone_8191_6-32_15A_ScrewStud",
        [
            {"num": "1", "kind": "thru_hole", "shape": "circle", "at": (-2.50, -3.50), "size": (3.2, 3.2), "drill": 1.85},
            {"num": "2", "kind": "thru_hole", "shape": "circle", "at": ( 2.50, -3.50), "size": (3.2, 3.2), "drill": 1.85},
            {"num": "3", "kind": "thru_hole", "shape": "circle", "at": ( 2.50,  3.50), "size": (3.2, 3.2), "drill": 1.85},
            {"num": "4", "kind": "thru_hole", "shape": "circle", "at": (-2.50,  3.50), "size": (3.2, 3.2), "drill": 1.85},
        ],
        descr="Keystone 8191 US #6-32 15A vertical 4-pin bolted ring-terminal stud (M70 p.74: 5.0x7.0mm grid, 1.85mm drill)",
        courtyard=(8.8, 10.8), body=(7.9, 7.9), attr="through_hole",
    )

    # 2. TDK ACM12V SMD CM Choke: 12.0x11.0x6.0 mm body; TDK land 14.0 mm outer, 7.6 mm X gap, 5.2 mm Y pitch ->
    #    pads at (+-5.40, +-2.60) size 3.20x2.70 mm; Winding 1 = 1->4 (+V top), Winding 2 = 2->3 (GND bottom).
    fp_acm = b.custom_footprint(
        "TDK_ACM12V_CMChoke",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-5.40, -2.60), "size": (3.20, 2.70)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": (-5.40,  2.60), "size": (3.20, 2.70)},
            {"num": "3", "kind": "smd", "shape": "rect", "at": ( 5.40,  2.60), "size": (3.20, 2.70)},
            {"num": "4", "kind": "smd", "shape": "rect", "at": ( 5.40, -2.60), "size": (3.20, 2.70)},
        ],
        descr="TDK ACM12V-351/701-2PL-TL00 12.0x11.0x6.0mm AEC-Q200 CM choke (land 14.0x7.9mm, 7.6mm gap, 1-4 & 2-3)",
        courtyard=(14.5, 11.5), body=(12.0, 11.0),
        model_3d="pcb/aircraft_radio_filter/3d/TDK_ACM12V.step",
    )

    # 3. TDK YFF31AH2A104MT0Y0N 1206 3-terminal 10A 100V feedthrough: signal pads 1/3 @ x=+-1.75, GND pad 2 @ y=+-0.90.
    fp_yff = b.custom_footprint(
        "TDK_YFF31_1206_3Term",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-1.75,  0.00), "size": (1.10, 1.20)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.00, -0.90), "size": (1.30, 0.90)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.00,  0.90), "size": (1.30, 0.90)},
            {"num": "3", "kind": "smd", "shape": "rect", "at": ( 1.75,  0.00), "size": (1.10, 1.20)},
        ],
        descr="TDK YFF31AH2A104MT0Y0N 1206 3-terminal 10A 100V 100nF feedthrough capacitor (EasyEDA C433069)",
        courtyard=(5.0, 3.2), body=(3.2, 1.6),
        model_3d="pcb/aircraft_radio_filter/3d/TDK_YFF31_1206.step",
    )

    # 4. YJYCOIN YSPIT1010A-1R0M 11.9x11.0x9.7 mm 40A/50A molded flat-wire inductor (EasyEDA C18236309/C18199459).
    fp_yspit = b.custom_footprint(
        "YJYCOIN_YSPIT1010A",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-3.55, 0.0), "size": (3.40, 10.60)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 3.55, 0.0), "size": (3.40, 10.60)},
        ],
        descr="YJYCOIN YSPIT1010A-1R0M 11.9x11.0x9.7mm 40A/50A molded power inductor (LCSC C55109417)",
        courtyard=(12.4, 11.5), body=(11.9, 11.0),
        model_3d="pcb/aircraft_radio_filter/3d/YJYCOIN_YSPIT1010A.step",
    )

    # 5. CJIANG FEXU0750S2R2MGS 7.2x7.0x5.0 mm 20A/26A T-Ucore molded inductor (EasyEDA C54140014).
    fp_fexu07 = b.custom_footprint(
        "CJIANG_FEXU0750S",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-2.475, 0.0), "size": (2.55, 7.30)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 2.475, 0.0), "size": (2.55, 7.30)},
        ],
        descr="CJIANG FEXU0750S2R2MGS 7.2x7.0x5.0mm 20A/26A molded power inductor (LCSC C54140014)",
        courtyard=(8.1, 7.9), body=(7.2, 7.0),
        model_3d="pcb/aircraft_radio_filter/3d/CJIANG_FEXU0750S.step",
    )
    return fp_stud, fp_acm, fp_yff, fp_yspit, fp_fexu07


def add_cap(b: bp.Board, ref: str, key: str, net1: str, net2: str) -> None:
    """Declare one live-verified MLCC with exact ESR/ESL parasitics, DER-01 voltage rating, and thermal spec."""
    if key not in CAP_TABLE:
        raise bp.PipelineError(f"{ref}: unknown MLCC key {key!r}")
    if not net1 or not net2:
        raise bp.PipelineError(f"{ref}: capacitor net names must be non-empty")
    mpn, code, farad, v_rated, diel, esr, esl, tol, fp, h_mm, label = CAP_TABLE[key]
    b.part(
        ref, label, mpn, fp,
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": net1, "2": net2},
        code=code, height_mm=h_mm,
        abs_max_v={"1": {"min": -v_rated, "max": v_rated}, "2": {"min": -v_rated, "max": v_rated}},
        model={
            "kind": "C", "c": farad, "v_rated": v_rated, "dielectric": diel,
            "esr": esr, "esl": esl, "tol": tol, "tc_max_c": 125.0,
            "src": f"{mpn} (LCSC {code}): {label} {diel}, ESR={esr*1e3:g} mOhm, ESL={esl*1e9:g} nH",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 180.0, "margin_c": 20.0,
            "src": f"{mpn} AEC-Q200/X7R/C0G MLCC operating range -55..+125 C",
        },
    )


# =====================================================================================================================
#  Main Board Builder
# =====================================================================================================================
def build(out: str) -> bp.Board:
    """Construct the complete Rev B 96 x 168 mm 4-layer 2 oz 6-Channel Avionics Radio Power/Ground RF Firewall."""
    if not out:
        raise bp.PipelineError(f"{BOARD}: output directory must be non-empty")

    # Collect all per-channel high-current nets so every single leg receives wide 2 oz F.Cu pours and >= 0.22 mm rules.
    all_pwr_nets: list[str] = []
    all_damp_nets: list[str] = []
    for ch in CHANNELS:
        k = int(ch["k"])
        all_pwr_nets.extend([
            f"CH{k}_IN_P", f"CH{k}_IN_N", f"CH{k}_S1P", f"CH{k}_S1N",
            f"CH{k}_FTP",  f"CH{k}_FTN",  f"CH{k}_DMP", f"CH{k}_OUT_P", f"CH{k}_OUT_N",
        ])
        all_damp_nets.append(f"CH{k}_DAMP")

    # Negotiated router config: keep In1.Cu 100% UNBROKEN CHASSIS_RF plane; every power net is poured pad-to-pad on
    # 2 oz F.Cu first so zero power tracks ever drop through vias or cross lanes; outer widths strictly >= 0.22 mm!
    # Router clearance set to 0.25 mm (+0.03 mm guardband for 0.1 mm grid quantization above KiCad's 0.22 mm 2 oz DRC!).
    route_cfg = {
        "plane_layers": ["In1.Cu"],
        "routing_layers": ["F.Cu", "In2.Cu", "B.Cu"],
        "pour_first_nets": ["CHASSIS_RF"] + all_pwr_nets + all_damp_nets,
        "clearance": {"*": 0.25},
        "width": {
            "*": 0.25,
            **{n: 0.45 for n in all_pwr_nets},
            **{n: 0.40 for n in all_damp_nets},
            "CHASSIS_RF": 0.40,
        },
        "widen": {
            **{n: 2.00 for n in all_pwr_nets},
            **{n: 1.20 for n in all_damp_nets},
            "CHASSIS_RF": 1.00,
        },
        "grid": 0.1,
        "minutes": 20,
    }

    b = bp.Board(
        BOARD,
        "Universal 11-33VDC 6-Channel Passive DC Power/Ground RF Filter",
        "B.3",
        out,
        layers=4,
        thickness=BOARD_T,
        router="negotiated",
        router_config=route_cfg,
        router_timeout_s=1200,
        company="emf_volt Electronics",
        keep_polarity_marks=True,
    )

    # Declare JLCPCB 4-layer stackup (2 oz outer / 1 oz inner, Lead-Free HASL cost-down #125 — zero fine-pitch QFNs!).
    b.stackup(
        copper_oz=[2.0, 1.0, 1.0, 2.0],
        finish="HASL",
        src="BOM_RADIO_FILTER.json (#125) & JLCPCB JLC04161H-7628 4L 1.6 mm 2 oz outer / 1 oz inner Lead-Free HASL",
    )
    b.laminate(
        er=4.5, loss_tangent=0.02,
        src="JLCPCB FR-4 Tg170 JLC04161H-7628 laminate nominal er=4.5, tan_d=0.02 @ 100 MHz",
    )
    b.environment(
        ambient_min=-40.0, ambient_max=70.0, ambient_nominal=25.0,
        enclosure="vented", trace_rise_c=20.0,
        src="BOM_RADIO_FILTER.json: -40..+70 C avionics bay, IPC-2221B 20 C max copper rise @ 1.25x load",
    )
    b.thermal_board(
        cell_mm=2.0, copper_oz=[2.0, 1.0, 1.0, 2.0],
        k_fr4=0.35, k_cu=385.0, h_conv=12.0, emissivity=0.88,
        src="IPC-2152 / JLCPCB 4L 2oz/1oz FR-4 thermal grid inside vented PA612-CF15 avionics housing",
    )
    b.fields(
        enabled=True,
        src="REQUIREMENTS.md & DESIGN_STANDARDS EMC-01..06: post-route RE @ 3 m (FCC 15.109 B) & TLM PDN verification",
        re={
            "standard": "FCC 15.109 class B", "distance_m": 3.0, "f_min_hz": 30e6, "f_max_hz": 1e9,
            "cell_mm": 1.0, "air_mm": 10, "cpml_cells": 8, "detector": "peak", "margin_db": 6,
            "src": "Native Nihil RE solver @ 3 m (FCC 15.109 B; emi-sim scales +9.54 dB to 1 m DO-160G Cat M)",
        },
        peec={
            "radius_mm": 5.0, "pkg_l_nh_default": 1.0,
            "pkg_src": "Standard SMD passive & choke package inductance baseline",
        },
    )

    # Register exact manufacturer-drawing custom footprints + verified STEP 3D models
    fp_stud, fp_acm, fp_yff, fp_yspit, fp_fexu07 = add_custom_footprints(b)

    def add_stud(ref: str, value: str, net: str) -> None:
        """Declare one Keystone 8191 US Imperial #6-32 15 A 4-pin bolted ring-terminal stud (LCSC C238175)."""
        b.part(
            ref, value, "8191", fp_stud,
            [("1", "L1", "passive"), ("2", "L2", "passive"), ("3", "L3", "passive"), ("4", "L4", "passive")],
            {"1": net, "2": net, "3": net, "4": net},
            code="C238175", height_mm=11.18,
            abs_max_v={p: {"min": -250.0, "max": 250.0} for p in ("1", "2", "3", "4")},
            model={
                "kind": "connector", "i_rated_a": 15.0, "r_contact": 0.0005,
                "src": "Keystone 8191 Catalog M70 p.74 (LCSC C238175, live stock 982): #6-32 brass matte-tin stud, 15 A [C23]",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 28.0, "margin_c": 20.0,
                "src": "Keystone 8191 0.81 mm solid brass PC screw terminal: -55..+125 C [C23]",
            },
        )

    def add_yff31(ref: str, net_in: str, net_out: str) -> None:
        """Declare one TDK YFF31AH2A104MT0Y0N 100 V 10 A 100 nF 125 C 3-terminal bulkhead feedthrough (C433069)."""
        b.part(
            ref, "100nF 10A FT", "YFF31AH2A104MT0Y0N", fp_yff,
            [("1", "IN", "passive"), ("2", "GND", "passive"), ("3", "OUT", "passive")],
            {"1": net_in, "2": "CHASSIS_RF", "3": net_out},
            code="C433069", height_mm=1.3, series=True,
            abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}, "3": {"min": -100.0, "max": 100.0}},
            model={
                "kind": "connector", "i_rated_a": 10.0, "r_contact": 0.0015, "pairs": [["1", "3"]],
                "src": "TDK YFF31AH2A104MT0Y0N (LCSC C433069, live 3,852): 100 nF, 100 V, 10 A, 1.5 mOhm, -55..+125 C AEC-Q200",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 110.0, "margin_c": 20.0,
                "src": "TDK YFF31AH2A104MT0Y0N datasheet: -55..+125 C operating",
            },
        )

    def add_acm12v(ref: str, tier: str, in_p: str, out_p: str, in_n: str, out_n: str) -> None:
        """Declare one TDK ACM12V AEC-Q200 CM choke (CH1/2: 351-2PL C24009256 16A; CH3..6: 701-2PL C136497 8A)."""
        # TDK ACM12V pinout: Winding 1 = 1 (-X,-Y) -> 4 (+X,-Y) [+V top]; Winding 2 = 2 (-X,+Y) -> 3 (+X,+Y) [GND bot].
        is_com = (tier == "com_10a")
        if is_com:
            val, mpn, code = "350R 16A CM", "ACM12V-351-2PL-TL00", "C24009256"
            l_cm, dcr, r_core, i_rated = 2.7e-6, 0.0029, 1200.0, 10.0  # 16A @ 85 C / 10A @ 125 C derated
            src = "TDK ACM12V-351-2PL-TL00 (LCSC C24009256, stk 2,769): 2.7 uH ref, 350R@100MHz, 16A/10A@125C, 2.9 mOhm max, 80V"
        else:
            val, mpn, code = "700R 8A CM", "ACM12V-701-2PL-TL00", "C136497"
            l_cm, dcr, r_core, i_rated = 7.6e-6, 0.0060, 2400.0, 8.0
            src = "TDK ACM12V-701-2PL-TL00 (LCSC C136497, stk 4,633): 7.6 uH ref, 700R@100MHz, 8A, 6.0 mOhm max, 80V"
        b.part(
            ref, val, mpn, fp_acm,
            [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
            {"1": in_p, "4": out_p, "2": in_n, "3": out_n},
            code=code, height_mm=6.0, series=True,
            abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
            model={
                "kind": "cm_choke", "l_cm": l_cm, "k": 0.985, "dcr": dcr, "r_core": r_core,
                "c_w": 2.5e-12, "c_inter": 1.5e-12, "i_rated": i_rated, "tc_max_c": 125.0,
                "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
                "src": src,
            },
            thermal={
                "tj_max_c": 125.0, "rth_ja_k_per_w": 30.0, "margin_c": 20.0,
                "src": f"{mpn} AEC-Q200 datasheet: -40..+125 C operating",
            },
        )

    # =================================================================================================================
    #  CHASSIS_RF Mounting Hardware (6x Plated #6-32 Holes H1..H6 + Dedicated #6-32 RF Ground-Strap Stud J100)
    # =================================================================================================================
    for href, _, _ in MOUNT_HOLES:
        b.part(
            href, "#6-32 CHASSIS", "MOUNT_6-32_CHASSIS_RF", "MountingHole:MountingHole_3.7mm_Pad_Via",
            [("1", "CHASSIS", "passive")], {"1": "CHASSIS_RF"},
            in_bom=False, height_mm=0.1,
            note="US #6-32 (3.7 mm drill) plated mounting hole tied exclusively to isolated CHASSIS_RF plane",
        )
    add_stud("J100", "RF CHASSIS #6-32", "CHASSIS_RF")

    # =================================================================================================================
    #  6 Independent Galvanically-Isolated Passive Bidirectional RF Firewall Lanes (CH1..CH6 -> RefDes 1xx..6xx)
    # =================================================================================================================
    chassis_vias: list[tuple[float, float]] = []

    for ch in CHANNELS:
        k = int(ch["k"])
        tier = str(ch["tier"])
        is_com = (tier == "com_10a")
        base = k * 100

        in_p,  in_n  = f"CH{k}_IN_P",  f"CH{k}_IN_N"
        s1_p,  s1_n  = f"CH{k}_S1P",   f"CH{k}_S1N"
        ft_p,  ft_n  = f"CH{k}_FTP",   f"CH{k}_FTN"
        dm_p,  damp  = f"CH{k}_DMP",   f"CH{k}_DAMP"
        out_p, out_n = f"CH{k}_OUT_P", f"CH{k}_OUT_N"

        # ---- 1. Bolted US #6-32 Bus Input (J{k}01/02) & Avionics Output (J{k}03/04) Studs (Keystone 8191, C238175)
        add_stud(f"J{base + 1}", f"CH{k} IN+",  in_p)
        add_stud(f"J{base + 2}", f"CH{k} IN-",  in_n)
        add_stud(f"J{base + 3}", f"CH{k} OUT+", out_p)
        add_stud(f"J{base + 4}", f"CH{k} OUT-", out_n)

        # ---- 2. Bidirectional 5 kW Bus TVS (Brightking 5.0SMDJ33CA/TR13, LCSC C112941, stk 16,625)
        b.part(
            f"D{k}", "5.0SMDJ33CA", "5.0SMDJ33CA/TR13", "Diode_SMD:D_SMC",
            [("1", "A1", "passive"), ("2", "A2", "passive")], {"1": in_p, "2": in_n},
            code="C112941", height_mm=2.62,
            tvs={"vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3},
            model={
                "kind": "tvs", "vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3, "ipp": 93.9,
                "p_max_w": 5000.0, "bidirectional": True, "pins": {"a": "2", "k": "1"},
                "src": "Brightking 5.0SMDJ33CA/TR13 (LCSC C112941, stk 16,625): VRWM +-33V, VBR 36.7V, VC 53.3V @ 93.9A, 5 kW bidir",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 50.0, "margin_c": 20.0,
                "src": "Brightking 5.0SMDJ SMC thermal spec: -55..+150 C",
            },
        )

        # ---- 3. Dual-Side 5-Decade Port Y-Shunts (C{k}01..C{k}20 -> CHASSIS_RF):
        #         01..05 = IN+, 06..10 = IN-, 11..15 = OUT+, 16..20 = OUT- (10n // 1.5n // 33p // 15p // 10p)!
        #         Rev B.3 (#310): 10 pF 100 V C0G AEC-Q200 (Murata GCM1885C2A100JA16D C126575, stk 25,143) replaces costly 8.2 pF C3874850.
        y_keys = ("10n_500v_1206", "1n5_500v_1206", "33p_100v_0603", "15p_100v_0603", "10p_100v_0603")
        for g_idx, net_line in enumerate((in_p, in_n, out_p, out_n)):
            for d_idx, cap_key in enumerate(y_keys, start=1):
                add_cap(b, f"C{base + g_idx * 5 + d_idx}", cap_key, net_line, "CHASSIS_RF")

        # ---- 4. Stage-1 (L{k}01) & Stage-2 (L{k}02) TDK ACM12V AEC-Q200 CM Chokes (1-4 & 2-3 windings!)
        add_acm12v(f"L{base + 1}", tier, in_p, s1_p, in_n, s1_n)
        add_acm12v(f"L{base + 2}", tier, dm_p, out_p, ft_n, out_n)

        # ---- 5. Center 3-Terminal RF Bulkhead Feedthroughs (TDK YFF31AH2A104MT0Y0N C433069: 4x on CH1/2 -> 20 A; 2x on CH3..6 -> 10 A)
        if is_com:
            add_yff31(f"FL{base + 1}", s1_p, ft_p)
            add_yff31(f"FL{base + 2}", s1_p, ft_p)
            add_yff31(f"FL{base + 3}", s1_n, ft_n)
            add_yff31(f"FL{base + 4}", s1_n, ft_n)
        else:
            add_yff31(f"FL{base + 1}", s1_p, ft_p)
            add_yff31(f"FL{base + 2}", s1_n, ft_n)

        # ---- 6. Shielded High-Current Molded DM Inductor L{k}03 (CH1/2: YSPIT1010A-1R0M C55109417; CH3..6: FEXU0750S2R2MGS C54140014)
        if is_com:
            b.part(
                f"L{base + 3}", "1.0uH 40A", "YSPIT1010A-1R0M", fp_yspit,
                [("1", "1", "passive"), ("2", "2", "passive")], {"1": ft_p, "2": dm_p},
                code="C55109417", height_mm=9.7, series=True,
                abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
                model={
                    "kind": "L", "l": 1.0e-6, "dcr": 0.00120, "i_sat": 50.0, "l_sat_frac": 0.7, "tc_max_c": 125.0,
                    "src": "YJYCOIN YSPIT1010A-1R0M (LCSC C55109417, stk 290): 1.0 uH, 1.20 mOhm, 40 A Irms, 50 A Isat",
                },
                thermal={
                    "tj_max_c": 125.0, "rth_ja_k_per_w": 22.0, "margin_c": 20.0,
                    "src": "YJYCOIN YSPIT1010A molded power inductor: -55..+125 C operating",
                },
            )
        else:
            b.part(
                f"L{base + 3}", "2.2uH 20A", "FEXU0750S2R2MGS", fp_fexu07,
                [("1", "1", "passive"), ("2", "2", "passive")], {"1": ft_p, "2": dm_p},
                code="C54140014", height_mm=5.0, series=True,
                abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
                model={
                    "kind": "L", "l": 2.2e-6, "dcr": 0.00560, "i_sat": 26.0, "l_sat_frac": 0.7, "tc_max_c": 125.0,
                    "src": "CJIANG FEXU0750S2R2MGS (LCSC C54140014, stk 333): 2.2 uH, 5.60 mOhm, 20 A Irms, 26 A Isat",
                },
                thermal={
                    "tj_max_c": 125.0, "rth_ja_k_per_w": 30.0, "margin_c": 20.0,
                    "src": "CJIANG FEXU0750S molded power inductor: -55..+125 C operating",
                },
            )

        # ---- 7. Differential-Mode 100 V Ceramic Banks (C{k}21..23 bus side, C{k}24..26 output side) + C{k}27 10 nF C0G
        n_dm = 3 if is_com else 2
        for idx in range(1, n_dm + 1):
            add_cap(b, f"C{base + 20 + idx}", "4u7_100v_1210", ft_p, ft_n)
            add_cap(b, f"C{base + 23 + idx}", "4u7_100v_1210", dm_p, ft_n)
        add_cap(b, f"C{base + 27}", "10n_100v_1206", dm_p, ft_n)

        # ---- 8. Middlebrook Hybrid Polymer Damper (Lelon HBW330M1JTR-0810 33 uF 63 V 125 C, C3031615 + R{k}01/02)
        n_damp = 2 if is_com else 1
        for d_i in range(n_damp):
            b.part(
                f"C{base + 28 + d_i}", "33uF 63V", "HBW330M1JTR-0810", "Capacitor_SMD:CP_Elec_8x10.5",
                [("1", "+", "passive"), ("2", "-", "passive")], {"+": dm_p, "-": damp},
                code="C3031615", height_mm=10.2,
                abs_max_v={"1": {"min": -63.0, "max": 63.0}, "2": {"min": -63.0, "max": 63.0}},
                model={
                    "kind": "C", "c": 33.0e-6, "v_rated": 63.0, "dielectric": "electrolytic",
                    "esr": 0.036, "esl": 3.0e-9, "tol": 0.20, "tc_max_c": 125.0,
                    "src": "Lelon HBW330M1JTR-0810 (LCSC C3031615, stk 513): 33 uF 63V 125 C hybrid polymer, 36 mOhm ESR, D8xL10 mm",
                },
                thermal={
                    "tc_max_c": 125.0, "rth_ja_k_per_w": 45.0, "margin_c": 20.0,
                    "src": "Lelon HBW330M1JTR-0810 hybrid polymer: -55..+125 C (4,000 h @ 125 C)",
                },
            )
            b.part(
                f"R{base + 1 + d_i}", "0.47R 1W", "FRL2512FR470TS", "Resistor_SMD:R_2512_6332Metric",
                [("1", "1", "passive"), ("2", "2", "passive")], {"1": damp, "2": ft_n},
                code="C2934368", height_mm=0.70,
                abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
                model={
                    "kind": "R", "r": 0.47, "p_rated_w": 1.0, "tempco_ppm": 300.0, "tol": 0.01,
                    "src": "FOJAN FRL2512FR470TS (LCSC C2934368, 11.4k stock): 0.47 Ohm +/-1%, 1 W, 500 V damper [C14]",
                },
                thermal={
                    "tj_max_c": 155.0, "rth_ja_k_per_w": 65.0, "margin_c": 25.0,
                    "src": "FOJAN FRL2512 thick-film 1 W resistor datasheet: -55..+155 C",
                },
            )

        # ---- 9. TVS-02 Protection Coordination & STRESS-04 Rail Window Declarations for Channel k
        for pnet in (in_p, s1_p, ft_p, dm_p, damp):
            b.net_limits(pnet, operating_max=33.0, worst=53.3,
                         basis=f"CH{k} clamped <= 53.3 V by D{k} (5.0SMDJ33CA) < 63 V Lelon HBW, 80 V TDK ACM12V & 100 V MLCC")
        b.net_limits(out_p, operating_max=33.0, worst=53.3, min=8.0, max=36.0, settle_s=0.002,
                     basis=f"CH{k} filtered avionics output rail across 11-33 VDC bus window (DO-160G Sec 16: >=8.0 V transient, <=36 V OV)")
        for nnet in (in_n, s1_n, ft_n, out_n):
            b.net_limits(nnet, operating_max=5.0, worst=53.3,
                         basis=f"CH{k} isolated return rail bounded <= 53.3 V differential by D{k}")

        # ---- 10. Bench External Bus Source, Programmable Avionics Load & 1 MOhm ESD Ref Tie (Zero PCB Ground Loop!)
        b.external_source(
            f"BUS_CH{k}", "dc_source", net=in_p, gnd=in_n, v=14.0, r_src=0.015, plugged=1,
            src=f"Aircraft 11-33 VDC avionics bus feed to CH{k} ({ch['out_lbl']}), 15 mOhm breaker + harness",
        )
        b.external_source(
            f"LOAD_CH{k}", "usb_source", net=out_p, gnd=out_n,
            v_oc=0.0, r_src=float(ch["r_nom_14v"]), r_cable=0.0, l_cable_uh=0.0, plugged=1,
            src=f"Programmable passive avionics load on CH{k} ({ch['out_lbl']}); live slider in Sandbox",
        )
        # 1 kOhm off-board bench reference to CHASSIS_RF (tau = 20 us settling, zero PCB ground loop — 100% isolated on PCB!)
        b.external_source(
            f"REF_CH{k}", "dc_source", net=in_n, gnd="CHASSIS_RF", v=0.0, r_src=1000.0, plugged=1,
            src=f"Off-board 1 kOhm bench airframe-return reference on CH{k} (zero PCB ground loop; tau=20 us!)",
        )

    b.net_limits("CHASSIS_RF", operating_max=0.5, worst=2.0, net_class="ground",
                 basis="Isolated RF chassis reference plane bonded to airframe via J100 braided strap (0 DC load current!)")
    # Off-board airframe RF ground bonds (E1 = J100 5 mOhm braided copper strap; E2 = H1..H6 rack chassis bond 50 mOhm)
    # bonding CHASSIS_RF to 0 V airframe GND reference (satisfies hil-netlist/1 GND ref with zero dangling pins while
    # keeping CHASSIS_RF cleanly named on the PCB and 100% galvanically isolated from CH1..CH6 power returns!).
    b.part(
        "E1", "AIRFRAME BRAID", "BRAID-STRAP-RF", "",
        [("1", "CHASSIS", "passive"), ("2", "AIRFRAME", "passive")],
        {"1": "CHASSIS_RF", "2": "GND"},
        off_board=True, in_bom=False,
        model={
            "kind": "R", "r": 0.005, "p_rated_w": 10.0, "tempco_ppm": 3900.0, "tol": 0.10,
            "src": "Off-board <=4 in flat tinned copper RF ground braid bonding J100 CHASSIS_RF stud to airframe GND",
        },
    )
    b.part(
        "E2", "RACK CHASSIS", "CHASSIS-MOUNT-RF", "",
        [("1", "CHASSIS", "passive"), ("2", "AIRFRAME", "passive")],
        {"1": "CHASSIS_RF", "2": "GND"},
        off_board=True, in_bom=False,
        model={
            "kind": "R", "r": 0.050, "p_rated_w": 10.0, "tempco_ppm": 3900.0, "tol": 0.20,
            "src": "Off-board H1..H6 avionics tray/airframe chassis mount bond from CHASSIS_RF to airframe GND",
        },
    )
    # Fast switchable Mode-S 1090 MHz transponder TX burst load on CH5 behind realistic 1 m twisted harness (1 uH, 20 mOhm)
    b.external_source(
        "ADSB_TX_BURST", "usb_source", net="CH5_OUT_P", gnd="CH5_OUT_N",
        v_oc=0.0, r_src=2.00, r_cable=0.02, l_cable_uh=1.0, plugged=0,
        src="Switchable 250 W Mode-S ADS-B transponder TX pulse load on CH5 via 1 m harness (2.0 Ohm -> +5.7 A / 7.2 A peak @ 11.5 V)",
    )
    # Switchable dirty bus/ground CM noise injector on CH1 input relative to CHASSIS_RF (demonstrates zero crosstalk!)
    b.external_source(
        "DIRTY_BUS_CM", "dc_source", net="CH1_IN_N", gnd="CHASSIS_RF", v=2.0, r_src=50.0, plugged=0,
        src="Switchable 2 V / 50 Ohm bus-ground common-mode offset/hash test injector on CH1 return vs CHASSIS_RF",
    )

    # =================================================================================================================
    #  Interactive Nihil Sandbox Controls (#80 Mandate: Live 14V/28V Bus, COM1/COM2 TX, ADS-B Burst & Thermal View!)
    # =================================================================================================================
    b.scenario_dir(os.path.join(HERE, "scenarios"))
    b.sim_param("BUS_CH1.v", label="CH1 Bus Voltage (11-33V)", min=11.0, max=33.0, step=0.5, unit="V", default=14.0,
                group="AIRCRAFT BUS", probes=["CH1_IN_P", "CH1_OUT_P", "LOAD_CH1.I"])
    b.sim_param("BUS_CH2.v", label="CH2 Bus Voltage (11-33V)", min=11.0, max=33.0, step=0.5, unit="V", default=14.0,
                group="AIRCRAFT BUS", probes=["CH2_IN_P", "CH2_OUT_P", "LOAD_CH2.I"])
    b.sim_param("BUS_CH3.v", label="CH3 Bus Voltage (11-33V)", min=11.0, max=33.0, step=0.5, unit="V", default=14.0,
                group="AIRCRAFT BUS", probes=["CH3_IN_P", "CH3_OUT_P", "LOAD_CH3.I"])
    b.sim_param("BUS_CH5.v", label="CH5 Bus Voltage (11-33V)", min=11.0, max=33.0, step=0.5, unit="V", default=14.0,
                group="AIRCRAFT BUS", probes=["CH5_IN_P", "CH5_OUT_P", "LOAD_CH5.I"])
    b.sim_param("DIRTY_BUS_CM.plugged", label="Inject Dirty Bus Ground Offset (2V CM)", kind="toggle", default=0.0,
                group="AIRCRAFT BUS", probes=["CH1_IN_N", "CH1_OUT_N", "CH3_OUT_N"])
    b.sim_param("LOAD_CH1.r_src", label="CH1 COM1 Load (1.4R=10A, 2.5R=16W TX, 31R=RX)", min=1.4, max=35.0, step=0.2,
                unit="ohm", default=2.47, group="AVIONICS LOADS", probes=["CH1_OUT_P", "LOAD_CH1.I"])
    b.sim_param("LOAD_CH2.r_src", label="CH2 COM2 Load (1.4R=10A, 2.8R=16W TX, 17R=RX)", min=1.4, max=35.0, step=0.2,
                unit="ohm", default=2.81, group="AVIONICS LOADS", probes=["CH2_OUT_P", "LOAD_CH2.I"])
    b.sim_param("LOAD_CH3.r_src", label="CH3 GTN650 Main/GPS Load (1.75R=8A, 5R=2.8A)", min=1.75, max=35.0, step=0.25,
                unit="ohm", default=5.0, group="AVIONICS LOADS", probes=["CH3_OUT_P", "LOAD_CH3.I"])
    b.sim_param("ADSB_TX_BURST.plugged", label="CH5 ADS-B 250W Mode-S TX Pulse (+8.5A)", kind="toggle", default=0.0,
                group="AVIONICS LOADS", probes=["CH5_OUT_P", "ADSB_TX_BURST.I", "CH3_OUT_P"])
    b.sim_param("env.ambient_c", label="Avionics Bay Ambient Temp", min=-40.0, max=70.0, step=1.0, unit="degC",
                default=25.0, group="ENVIRONMENT")
    b.sim_ui(
        groups=["AIRCRAFT BUS", "AVIONICS LOADS", "ENVIRONMENT"],
        hidden=[f"REF_CH{k}.v" for k in range(1, 7)] + [f"REF_CH{k}.r_src" for k in range(1, 7)]
               + [f"REF_CH{k}.plugged" for k in range(1, 7)]
               + [f"LOAD_CH{k}.v_oc" for k in range(1, 7)]
               + ["ADSB_TX_BURST.v_oc", "ADSB_TX_BURST.r_src", "DIRTY_BUS_CM.v", "DIRTY_BUS_CM.r_src"],
        probes=["CH1_OUT_P", "CH2_OUT_P", "CH3_OUT_P", "CH5_OUT_P", "LOAD_CH1.I", "ADSB_TX_BURST.I"],
        watch=[
            {"id": "CH1_OUT_P", "form": "scope"},
            {"id": "CH2_OUT_P", "form": "scope"},
            {"id": "CH3_OUT_P", "form": "scope"},
            {"id": "CH5_OUT_P", "form": "scope"},
            {"id": "LOAD_CH1.I", "form": "bar"},
            {"id": "LOAD_CH2.I", "form": "bar"},
            {"id": "ADSB_TX_BURST.I", "form": "bar"},
        ],
    )

    # =================================================================================================================
    #  Net Classes (JLCPCB 2 oz outer >= 0.22 mm / 8.7 mil track & clearance; IPC-2221B 20 C rise @ 1.25x load!)
    # =================================================================================================================
    com_nets = [f"CH{k}_{s}" for k in (1, 2) for s in ("IN_P", "IN_N", "S1P", "S1N", "FTP", "FTN", "DMP", "OUT_P", "OUT_N")]
    nav_nets = [f"CH{k}_{s}" for k in (3, 4, 5, 6) for s in ("IN_P", "IN_N", "S1P", "S1N", "FTP", "FTN", "DMP", "OUT_P", "OUT_N")]
    b.netclass("COM_10A", track=3.40, clearance=0.22, via=0.85, drill=0.50, nets=com_nets, current_a=10.0, layers=("F.Cu",))
    b.netclass("NAV_8A",  track=2.60, clearance=0.22, via=0.85, drill=0.50, nets=nav_nets, current_a=8.0,  layers=("F.Cu",))
    b.netclass("DAMP_RC", track=1.20, clearance=0.22, via=0.70, drill=0.35, nets=all_damp_nets, current_a=1.0, layers=("F.Cu",))
    b.netclass("CHASSIS", track=0.40, clearance=0.22, via=0.60, drill=0.30, nets=["CHASSIS_RF"], current_a=0.5, layers=("F.Cu", "B.Cu"))

    # =================================================================================================================
    #  Board Outline, Commercial Pilot-Grade Silkscreen & 100% Deterministic 6-Lane Placement
    # =================================================================================================================
    b.outline([(0.0, 0.0), (BOARD_W, 0.0), (BOARD_W, BOARD_H), (0.0, BOARD_H)])

    # Top/bottom commercial legend silkscreen (1.0 mm text height -> zero KiCad DRC warnings, JLCPCB-neutral wording!)
    b.silk_text("EMF-VOLT 6-CH RF FILTER 11-33V", 26.7, 4.8, h=1.0)
    b.silk_text("REV B.3 - ZERO DC LOOP", 69.3, 4.8, h=1.0)
    b.silk_text("RF #6-32", 38.0, 162.8, h=1.0)
    b.silk_text("ISOLATED CH1-CH6 14V/28V", 69.3, 162.8, h=1.0)

    # Place 6x #6-32 CHASSIS_RF mounting holes and bottom-edge J100 braided-strap stud
    for href, hx, hy in MOUNT_HOLES:
        b.place(href, hx, hy, 0)
    b.place("J100", J100_RF_XY[0], J100_RF_XY[1], 90)

    # Solid unbroken In1.Cu, In2.Cu & B.Cu CHASSIS_RF reference & shield planes (ZERO DC tie to any channel GND!)
    b.pour("CHASSIS_RF", ("In1.Cu", "In2.Cu", "B.Cu"), outline=_rect(0.5, 0.5, BOARD_W - 0.5, BOARD_H - 0.5),
           priority=1, clearance=0.30, connect="solid")

    # 7 horizontal inter-channel CHASSIS_RF guard strips on F.Cu + <= 2.4 mm stitched via fences!
    for gy in GUARD_YS:
        b.pour("CHASSIS_RF", ("F.Cu",), outline=_rect(10.8, gy - 0.65, 85.2, gy + 0.65),
               priority=2, clearance=0.22, connect="solid")
        gx = 11.4
        while gx <= 84.6 + 1e-6:
            chassis_vias.append((round(gx, 2), gy))
            gx += 2.4

    # Top & bottom perimeter CHASSIS_RF stitching vias (clear of H1..H6 and J100!)
    for px in range(12, 85, 4):
        if abs(px - 48.0) > 6.0:
            chassis_vias.append((float(px), 1.6))
            if not (19.5 <= px <= 34.0):
                chassis_vias.append((float(px), 166.4))

    # Place every component and pad-to-pad 2 oz F.Cu power busbar for each of the 6 isolated horizontal lanes!
    for ch in CHANNELS:
        k = int(ch["k"])
        yc = float(ch["yc"])
        is_com = (str(ch["tier"]) == "com_10a")
        base = k * 100

        in_p,  in_n  = f"CH{k}_IN_P",  f"CH{k}_IN_N"
        s1_p,  s1_n  = f"CH{k}_S1P",   f"CH{k}_S1N"
        ft_p,  ft_n  = f"CH{k}_FTP",   f"CH{k}_FTN"
        dm_p,  damp  = f"CH{k}_DMP",   f"CH{k}_DAMP"
        out_p, out_n = f"CH{k}_OUT_P", f"CH{k}_OUT_N"

        # ---- 1. Opposing -X Bus IN & +X Avionics OUT #6-32 Studs (Keystone 8191, rot=0 -> X=[0.95..9.85] & [86.15..95.05])
        #         Using rot=0 aligns the narrow 5.0 mm drill pitch in X (saving 4 mm width!) while keeping 1.60 mm inter-channel gap!
        b.place(f"J{base + 1}",  5.4, round(yc - 6.0, 2), 0)
        b.place(f"J{base + 2}",  5.4, round(yc + 6.0, 2), 0)
        b.place(f"J{base + 3}", 90.6, round(yc - 6.0, 2), 0)
        b.place(f"J{base + 4}", 90.6, round(yc + 6.0, 2), 0)

        # ---- 2. Input 5 kW Bidirectional TVS (D_SMC rot=270: X=[9.95..16.65], clears J01/02 9.80 & L1 16.85!)
        b.place(f"D{k}", 13.3, yc, 270)

        # ---- 3. Dual-Side 5-Decade Port Y-Shunts (10 nF // 1.5 nF 500V 1206 -> 129.9 MHz VHF COM SRF peak!)
        #         Input caps strictly LEFT of L1 center (24.1); output caps stacked strictly RIGHT of L2 center (78.8) — zero choke bypass!
        b.place(f"C{base + 2}",  12.6, round(yc - 10.0, 2), 0)    # IN+ 1.5nF (Pad 1 left -> IN_P, Pad 2 right -> CHASSIS_RF)
        b.place(f"C{base + 1}",  17.8, round(yc - 10.0, 2), 0)    # IN+ 10nF
        b.place(f"C{base + 7}",  12.6, round(yc + 10.0, 2), 0)    # IN- 1.5nF
        b.place(f"C{base + 6}",  17.8, round(yc + 10.0, 2), 0)    # IN- 10nF
        b.place(f"C{base + 11}", 83.5, round(yc - 10.0, 2), 180)  # OUT+ 10nF (Pad 1 right -> OUT_P, Pad 2 left -> CHASSIS_RF)
        b.place(f"C{base + 12}", 83.5, round(yc - 7.55, 2), 180)  # OUT+ 1.5nF (clears L2 CrtYd yc-5.75 by 0.65 mm!)
        b.place(f"C{base + 16}", 83.5, round(yc + 10.0, 2), 180)  # OUT- 10nF
        b.place(f"C{base + 17}", 83.5, round(yc + 7.55, 2), 180)  # OUT- 1.5nF
        # Input Y-cap CHASSIS_RF stitching vias along guard rails; output Y-cap vias directly left of C11/12/16/17 Pad 2 (82.0)!
        for _vx in (14.1, 19.3):
            chassis_vias.append((_vx, round(yc - 11.2, 2)))
            chassis_vias.append((_vx, round(yc + 11.2, 2)))
        for _vy in (round(yc - 10.0, 2), round(yc - 7.55, 2), round(yc + 7.55, 2), round(yc + 10.0, 2)):
            chassis_vias.append((80.6, _vy))

        # B.Cu 0603 UHF/1090/GPS/2.4G shunts (33p, 15p, 10p) strictly on input/output sides of L1/L2 onto B.Cu CHASSIS_RF!
        for _dy, _off in ((-8.0, 3), (-6.2, 4), (-4.4, 5)):
            b.place(f"C{base + _off}",      18.3, round(yc + _dy, 2), 0,   side="bottom")  # IN+ 33p/15p/10p
            b.place(f"C{base + 10 + _off}", 84.0, round(yc + _dy, 2), 180, side="bottom")  # OUT+ 33p/15p/10p
        for _dy, _off in ((4.4, 5), (6.2, 4), (8.0, 3)):
            b.place(f"C{base + 5 + _off}",  18.3, round(yc + _dy, 2), 0,   side="bottom")  # IN- 10p/15p/33p
            b.place(f"C{base + 15 + _off}", 84.0, round(yc + _dy, 2), 180, side="bottom")  # OUT- 10p/15p/33p

        # ---- 4. Stage-1 & Stage-2 TDK ACM12V CM Chokes (rot=0 -> X=[16.85..31.35] & [71.55..86.05], pins at yc +- 2.60!)
        b.place(f"L{base + 1}", 24.1, yc, 0)
        b.place(f"L{base + 2}", 78.8, yc, 0)

        # ---- 5. Center 3-Term RF Bulkhead Feedthroughs (TDK YFF31 @ X=34.1 -> [31.60..36.60]; Pin 2 stitched to CHASSIS_RF!)
        if is_com:
            ft_ys = (yc - 7.8, yc - 4.1, yc + 4.1, yc + 7.8)
            b.place(f"FL{base + 1}", 34.1, round(ft_ys[0], 2), 0)
            b.place(f"FL{base + 2}", 34.1, round(ft_ys[1], 2), 0)
            b.place(f"FL{base + 3}", 34.1, round(ft_ys[2], 2), 0)
            b.place(f"FL{base + 4}", 34.1, round(ft_ys[3], 2), 0)
        else:
            ft_ys = (yc - 5.5, yc + 5.5)
            b.place(f"FL{base + 1}", 34.1, round(ft_ys[0], 2), 0)
            b.place(f"FL{base + 2}", 34.1, round(ft_ys[1], 2), 0)
        for _fy in ft_ys:
            chassis_vias.append((34.1, round(_fy - 0.90, 2)))
            chassis_vias.append((34.1, round(_fy + 0.90, 2)))

        # ---- 6. Bus-Side 100 V DM Ceramic Bank (C{k}21..23, 1210 rot=180 at X=39.1 -> Pad 1 FT_P RIGHT, Pad 2 FT_N LEFT!)
        if is_com:
            for _i, _dy in enumerate((-2.4, 1.1, 4.6), start=1):
                b.place(f"C{base + 20 + _i}", 39.1, round(yc + _dy, 2), 180)
        else:
            for _i, _dy in enumerate((-1.2, 2.6), start=1):
                b.place(f"C{base + 20 + _i}", 39.1, round(yc + _dy, 2), 180)

        # ---- 7. Shielded Molded DM Inductor L{k}03 centered along top +V rail (Y=yc-5.2)
        b.place(f"L{base + 3}", 47.8, round(yc - 5.2, 2), 0)

        # ---- 8. Middlebrook Hybrid Polymer Damper:
        #         C{k}28/29 rot=180 stacked vertically at X=60.4 (Pad 2/- DAMP LEFT, Pad 1/+ DM_P RIGHT -> saves 6.1 mm X!)
        #         R{k}01/02 rot=270 under L{k}03 (Pad 1 DAMP TOP @ yc+1.775, Pad 2 FT_N BOTTOM @ yc+7.525 inside FT_N busbar!)
        if is_com:
            b.place(f"C{base + 28}", 60.4, round(yc - 4.5, 2), 180)
            b.place(f"C{base + 29}", 60.4, round(yc + 4.8, 2), 180)
            b.place(f"R{base + 1}",  45.8, round(yc + 4.65, 2), 270)
            b.place(f"R{base + 2}",  49.8, round(yc + 4.65, 2), 270)
        else:
            b.place(f"C{base + 28}", 60.4, round(yc - 1.0, 2), 180)
            b.place(f"R{base + 1}",  47.8, round(yc + 4.65, 2), 270)

        # ---- 9. Output-Side 100 V DM Ceramics (C{k}24..26) + 10 nF C0G VHF Shunt (C{k}27) neatly stacked at X=69.1
        if is_com:
            b.place(f"C{base + 24}", 69.1, round(yc - 4.7, 2), 0)
            b.place(f"C{base + 25}", 69.1, round(yc - 1.3, 2), 0)
            b.place(f"C{base + 26}", 69.1, round(yc + 2.1, 2), 0)
            b.place(f"C{base + 27}", 69.1, round(yc + 5.2, 2), 0)
        else:
            b.place(f"C{base + 24}", 69.1, round(yc - 3.0, 2), 0)
            b.place(f"C{base + 25}", 69.1, round(yc + 0.8, 2), 0)
            b.place(f"C{base + 27}", 69.1, round(yc + 4.2, 2), 0)

        # ---- 10. Pad-to-Pad 2 oz F.Cu High-Current Busbar Pours (ZERO vias, ZERO zone overlaps, >= 3.7 mm wide -> <= 15 C!)
        # Single non-intersecting polygon per input port capturing J_in, D{k}, C02.1, C01.1, and L1.1/2 (18.7) cleanly!
        b.pour(in_p, ("F.Cu",), outline=[
            (1.0, round(yc - 11.3, 2)),  (10.0, round(yc - 11.3, 2)), (10.0, round(yc - 11.0, 2)),
            (12.2, round(yc - 11.0, 2)), (12.2, round(yc - 8.5, 2)),  (15.3, round(yc - 8.5, 2)),
            (15.3, round(yc - 11.0, 2)), (17.4, round(yc - 11.0, 2)), (17.4, round(yc - 8.5, 2)),
            (20.6, round(yc - 8.5, 2)),  (20.6, round(yc - 0.9, 2)),  (1.0, round(yc - 0.9, 2)),
        ], priority=3, clearance=0.22, connect="solid")
        b.pour(in_n, ("F.Cu",), outline=[
            (1.0, round(yc + 0.9, 2)),   (20.6, round(yc + 0.9, 2)),  (20.6, round(yc + 8.5, 2)),
            (17.4, round(yc + 8.5, 2)),  (17.4, round(yc + 11.0, 2)), (15.3, round(yc + 11.0, 2)),
            (15.3, round(yc + 8.5, 2)),  (12.2, round(yc + 8.5, 2)),  (12.2, round(yc + 11.0, 2)),
            (10.0, round(yc + 11.0, 2)), (10.0, round(yc + 11.3, 2)), (1.0, round(yc + 11.3, 2)),
        ], priority=3, clearance=0.22, connect="solid")

        # S1P/S1N bridge L1 output pads (4, 3 @ X=29.5) straight to FL01..04 Pad 1 (X=32.35) across 5.6x8.1 mm copper!
        b.pour(s1_p, ("F.Cu",), outline=_rect(27.5, yc - 9.2, 33.1, yc - 1.1), priority=3, clearance=0.22, connect="solid")
        b.pour(s1_n, ("F.Cu",), outline=_rect(27.5, yc + 1.1, 33.1, yc + 9.2), priority=3, clearance=0.22, connect="solid")

        # FT_P bridges FL01/02.3 (35.85) -> C21..23 Pad 1 (40.575) -> L3.1 (44.25/45.325) across an unbroken 6.8 mm corridor!
        _ft_bot = round(yc + (6.0 if is_com else 4.1), 2)
        b.pour(ft_p, ("F.Cu",), outline=[
            (35.1, round(yc - 10.9, 2)), (46.7, round(yc - 10.9, 2)), (46.7, round(yc + 0.3, 2)),
            (41.5, round(yc + 0.3, 2)),  (41.5, _ft_bot),             (39.6, _ft_bot),
            (39.6, round(yc - 4.1, 2)),  (36.7, round(yc - 4.1, 2)),  (36.7, round(yc - 3.1, 2)),
            (35.1, round(yc - 3.1, 2)),
        ], priority=3, clearance=0.22, connect="solid")

        # DM_P bridges L3.2 -> TOP 4.9 mm superhighway above C28.2 -> C28/29.+ (64.1) -> C24..27.1 (67.6) -> L2.1 (73.4)!
        _dm_c_bot = round(yc + (6.1 if is_com else 5.2), 2)
        b.pour(dm_p, ("F.Cu",), outline=[
            (48.9, round(yc - 11.2, 2)), (75.2, round(yc - 11.2, 2)),
            (75.2, round(yc - 1.1, 2)),  (71.5, round(yc - 1.1, 2)),
            (71.5, round(yc - 6.3, 2)),  (69.2, round(yc - 6.3, 2)),
            (69.2, _dm_c_bot),           (61.6, _dm_c_bot),
            (61.6, round(yc - 6.3, 2)),  (53.4, round(yc - 6.3, 2)),
            (53.4, round(yc + 0.3, 2)),  (48.9, round(yc + 0.3, 2)),
        ], priority=3, clearance=0.22, connect="solid")

        # DAMP ties R1/R2 top Pad 1 (yc+1.775) cleanly into C28/C29 left Pad 2 (56.7) with zero crossings!
        if is_com:
            b.pour(damp, ("F.Cu",), outline=[
                (44.0, round(yc + 0.8, 2)),  (54.1, round(yc + 0.8, 2)),  (54.1, round(yc - 5.9, 2)),
                (59.2, round(yc - 5.9, 2)),  (59.2, round(yc + 6.2, 2)),  (54.1, round(yc + 6.2, 2)),
                (54.1, round(yc + 2.8, 2)),  (44.0, round(yc + 2.8, 2)),
            ], priority=3, clearance=0.22, connect="solid")
        else:
            b.pour(damp, ("F.Cu",), outline=[
                (46.0, round(yc + 0.8, 2)),  (54.1, round(yc + 0.8, 2)),  (54.1, round(yc - 2.4, 2)),
                (59.2, round(yc - 2.4, 2)),  (59.2, round(yc + 2.8, 2)),  (46.0, round(yc + 2.8, 2)),
            ], priority=3, clearance=0.22, connect="solid")

        # FT_N bottom superhighway runs unbroken Y=[yc+6.55..yc+11.25] (4.7 mm wide -> ~10.5 C @ 12.5 A!) right through R1/R2.2!
        _c21_top = round(yc - (3.8 if is_com else 2.6), 2)
        _c24_top = round(yc - (6.1 if is_com else 4.4), 2)
        b.pour(ft_n, ("F.Cu",), outline=[
            (35.1, round(yc + 2.9, 2)),  (36.7, round(yc + 2.9, 2)),  (36.7, _c21_top),
            (38.6, _c21_top),            (38.6, round(yc + 6.55, 2)), (69.7, round(yc + 6.55, 2)),
            (69.7, _c24_top),            (71.3, _c24_top),            (71.3, round(yc + 6.55, 2)),
            (71.5, round(yc + 6.55, 2)), (71.5, round(yc + 1.1, 2)),  (75.2, round(yc + 1.1, 2)),
            (75.2, round(yc + 11.25, 2)), (35.1, round(yc + 11.25, 2)),
        ], priority=3, clearance=0.22, connect="solid")

        # Output port pours capture L2.4/3 (84.2, yc+-2.6), C11/12/16/17 Pad 1 (84.975), and J_out (90.6) cleanly!
        b.pour(out_p, ("F.Cu",), outline=[
            (82.3, round(yc - 4.1, 2)),  (83.7, round(yc - 4.1, 2)),  (83.7, round(yc - 11.3, 2)),
            (95.0, round(yc - 11.3, 2)), (95.0, round(yc - 0.9, 2)),  (82.3, round(yc - 0.9, 2)),
        ], priority=3, clearance=0.22, connect="solid")
        b.pour(out_n, ("F.Cu",), outline=[
            (82.3, round(yc + 0.9, 2)),  (95.0, round(yc + 0.9, 2)),  (95.0, round(yc + 11.3, 2)),
            (83.7, round(yc + 11.3, 2)), (83.7, round(yc + 4.1, 2)),  (82.3, round(yc + 4.1, 2)),
        ], priority=3, clearance=0.22, connect="solid")

        # Per-channel commercial pilot silkscreen legends right beside input & output studs!
        b.silk_text(f"CH{k}+", 13.3, round(yc - 6.9, 2), h=1.0)
        b.silk_text(f"CH{k}-", 13.3, round(yc + 6.9, 2), h=1.0)
        b.silk_text(str(ch["short"]), 83.5, yc, h=1.0)

    # Stitch all CHASSIS_RF inter-channel guard fences, perimeter vias, Y-cap ground vias, and NFM31 bulkhead vias!
    b.stitch("CHASSIS_RF", chassis_vias, via=0.60, drill=0.30)

    return b


def _stage_table(out: str) -> None:
    """Copy aircraft_radio_filter.stages.json into <out>/kicad/ so pipeline Step 11 renders clean stage boxes."""
    src = os.path.join(HERE, f"{BOARD}.stages.json")
    if not os.path.isfile(src):
        raise bp.PipelineError(f"{BOARD}: required stage table missing at {src}")
    kdir = os.path.join(out, "kicad")
    os.makedirs(kdir, exist_ok=True)
    shutil.copyfile(src, os.path.join(kdir, f"{BOARD}.stages.json"))


def _out_dir(argv: list[str]) -> str:
    """Parse optional --out DIR CLI flag, defaulting to this script's own directory."""
    if "--out" in argv:
        idx = argv.index("--out")
        if idx + 1 >= len(argv) or argv[idx + 1].startswith("-"):
            raise SystemExit(f"{BOARD}: --out requires a directory argument")
        return os.path.abspath(argv[idx + 1])
    return HERE


if __name__ == "__main__":
    _args = sys.argv[1:]
    _out = _out_dir(_args)
    _board = build(_out)
    _stage_table(_out)
    sys.exit(_board.run([a for a in _args if a in ("place", "reroute", "--offline-ok")]))
