#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 gen_aircraft_28v_14v_sc.py - Experimental Aircraft 28V->14V 10A Ultra-Low-EMI LTC7820 Converter PCB Generator
=======================================================================================================================
 Interpreter: KiCad 10 bundled Python (invoked via `nihil gate pcb aircraft_28v_14v_sc [place|reroute]`)
 Board:       4-layer rigid FR-4 Tg155 (JLCPCB JLC04161H-7628), 118.0 x 56.0 x 1.6 mm, 2 oz outer / 1 oz inner, ENIG.
 Architecture:
   - Priority #1 ultra-compact v2 design synced 1:1 with docs/architecture/ARCHITECTURE.md & BOM_SPEC.json (4cde8ec).
   - 2:1 fixed-ratio switched-capacitor divider (LTC7820IUFD#PBF @ 202.2 kHz, 4x Infineon BSC027N06LS5 60V logic-level
     MOSFETs, 12x Murata 10 uF 50V X7R flying caps) enclosed inside a 2-piece Laird BMI-S-206-F/C Faraday shield can
     with a <= 2.4 mm stitched GND via fence (<= lambda/20 to 5.85 GHz in air).
   - Bidirectional all-SMD dual-stage CM + DM EMI filtering (<= 10.2 mm max component height!) on BOTH 28V & 14V ports:
       2x Murata PLT10HH401100PNL (10A, 400R @ 10MHz) + Coilcraft XAL7070-682MEC (6.8 uH) + 2x PLT10HH101150PNL (15A)
       + XAL1010-102ME (1.0 uH) + Middlebrook polymer dampers + Murata NFM31HK feedthroughs + quad-decade C0G/X7R Y-caps
       (2.2 nF // 1.0 nF // 100 pF // 22 pF) targeting VOR/ILS, VHF COM, ILS GS, ADS-B 978/1090, GPS L5/L2/L1, 2.4/5G.
   - Clean, compact, 100% self-resetting protection (zero one-time fuses, PROT-01 / TVS-01 / TVS-02):
       Input: 5.0SMDJ33CA (53.3V clamp) + LT4363HMS-2 (33.79V active surge clamp, 8.33A auto-retry, -60V rev-pol via
       common-drain BSC040N10NS5 + IPB020N10N5LF linear FET with ADI 4363fb Fig. 6 + p. 20 D4 zero-standby blocking).
       Output: TPS259827ONRGER (No-OVLO, 2.7 mOhm, 12.48A auto-retry, C_DVDT=1.0nF 4.6 V/ms SOA-safe, EN/UVLO gated by
       LTC7820 /FAULT, SS34 freewheeling Schottky + 10 uF snubber) + SMDJ17A (27.6V clamp < 30V abs max).
   - Zero ground-loop isolation: RTN_28V, GND (internal unbroken L2/L4/L6 planes), RTN_14V, and CHASSIS_RF (4x M3
     plated mounting holes) stay strictly isolated at DC across the CM chokes, with a single 10 nF // 1 MOhm RF/ESD
     bond between GND and CHASSIS_RF.
=======================================================================================================================
"""
from __future__ import annotations

import math
import os
import shutil
import sys

# ---------------------------------------------------------------------------------------------------------------------
#  Windows console UTF-8 safety (descriptions contain ohm, micro, degree symbols) and local path anchoring
# ---------------------------------------------------------------------------------------------------------------------
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))

import board_pipeline as bp  # noqa: E402  (provided on sys.path by `nihil gate pcb`)


# =====================================================================================================================
#  Board Mechanical Envelope & Key Coordinates (compact 118 x 56 mm all-SMD-filter rev, shared with @cad-engineer)
# =====================================================================================================================
BOARD = "aircraft_28v_14v_sc"
BOARD_W = 118.0     # mm, X length (-48.1% area vs 172x74 mm; compact dual-PLT10HH SMD CM filters, max comp H=10.2 mm!)
BOARD_H = 56.0      # mm, Y width (tight avionics footprint with 5.0 mm corner M3 inset & 24.0 mm M4 stud pitch)
BOARD_T = 1.6       # mm, JLCPCB JLC04161H-7628 4-layer FR-4 Tg155 (2 oz / 1 oz / 1 oz / 2 oz, ENIG)

# Four symmetric M3 plated mounting holes (CHASSIS_RF), 5.0 mm inset from every edge (>= 8.5 mm annular keepout clear)
MOUNT_HOLES = [
    ("H1",   5.0,  5.0),
    ("H2",   5.0, 51.0),
    ("H3", 113.0,  5.0),
    ("H4", 113.0, 51.0),
]

# Laird BMI-S-206-F compact 2-piece shield center (36.83 x 33.68 x 5.08 mm; outer CrtYd X=[39.93..78.07], Y=[10.51..45.49])
SHIELD_CX = 59.0
SHIELD_CY = 28.0


# =====================================================================================================================
#  Verified Passive Part Tables (live-verified against LCSC product detail API 2026-12-08)
# =====================================================================================================================
# UNI-ROYAL 0603WAF 1% thick-film resistors: (MPN, LCSC code, ohms, value_text)
RES_0603 = {
    "2R2":  ("0603WAF220KT5E", "C22939", 2.2,      "2.2R"),
    "4R7":  ("0603WAF470KT5E", "C23164", 4.7,      "4.7R"),
    "10R":  ("0603WAF100JT5E", "C22859", 10.0,     "10R"),
    "22R":  ("0603WAF220JT5E", "C23345", 22.0,     "22R"),
    "100R": ("0603WAF1000T5E", "C22775", 100.0,    "100R"),
    "118R": ("0603WAF1180T5E", "C22784", 118.0,    "118R"),
    "1k":   ("0603WAF1001T5E", "C21190", 1000.0,   "1k"),
    "10k":  ("0603WAF1002T5E", "C25804", 10000.0,  "10k"),
    "15k":  ("0603WAF1502T5E", "C22809", 15000.0,  "15k"),
    "39k2": ("0603WAF3922T5E", "C23037", 39200.0,  "39.2k"),
    "47k":  ("0603WAF4702T5E", "C25819", 47000.0,  "47k"),
    "64k9": ("0603WAF6492T5E", "C14891", 64900.0,  "64.9k"),
    "100k": ("0603WAF1003T5E", "C25803", 100000.0, "100k"),
    "110k": ("0603WAF1103T5E", "C25805", 110000.0, "110k"),
    "200k": ("0603WAF2003T5E", "C25811", 200000.0, "200k"),
    "255k": ("0603WAF2553T5E", "C23354", 255000.0, "255k"),
}

# Verified MLCC table: (MPN, LCSC code, farad, v_rated, dielectric, esr_ohm, esl_h, footprint, height_mm, label)
CAPS = {
    "10u_50v_1210":  ("CL32B106KBJNNNE",    "C138687",  10.0e-6, 50.0,  "X7R", 0.005, 1.4e-9,
                      "Capacitor_SMD:C_1210_3225Metric", 2.7, "10uF 50V"),
    "4u7_100v_1210": ("TCC1210X7R475K101MT", "C49451356", 4.7e-6, 100.0, "X7R", 0.006, 1.4e-9,
                      "Capacitor_SMD:C_1210_3225Metric", 2.7, "4.7uF 100V"),
    "2u2_100v_1210": ("GRM32ER72A225KA35L", "C86054",   2.2e-6,  100.0, "X7R", 0.005, 1.3e-9,
                      "Capacitor_SMD:C_1210_3225Metric", 2.2, "2.2uF 100V"),
    "2n2_500v_1206": ("GRM31A7U2H222JW31D", "C162456",  2.2e-9,  500.0, "U2J", 0.015, 1.0e-9,
                      "Capacitor_SMD:C_1206_3216Metric", 1.4, "2.2nF 500V"),
    "1n_500v_1206":  ("CL31B102KGFNNNE",    "C35216",   1.0e-9,  500.0, "X7R", 0.020, 1.0e-9,
                      "Capacitor_SMD:C_1206_3216Metric", 1.4, "1.0nF 500V"),
    "10n_100v_1206": ("C1206N103J101T",     "C105968",  10.0e-9, 100.0, "C0G", 0.015, 1.0e-9,
                      "Capacitor_SMD:C_1206_3216Metric", 1.6, "10nF 100V"),
    "1u_100v_1206":  ("CC1206KKX7R0BB105",  "C70463",   1.0e-6,  100.0, "X7R", 0.012, 1.2e-9,
                      "Capacitor_SMD:C_1206_3216Metric", 1.8, "1uF 100V"),
    "4u7_25v_0805":  ("CL21B475KAFNNNE",    "C98195",   4.7e-6,  25.0,  "X7R", 0.010, 0.9e-9,
                      "Capacitor_SMD:C_0805_2012Metric", 1.35, "4.7uF 25V"),
    "220n_50v_0603": ("GCM188R71H224KA64D", "C97857",   220e-9,  50.0,  "X7R", 0.025, 0.7e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "220nF 50V"),
    "100n_50v_0603": ("C0603C104K5RACAUTO", "C129621",  100e-9,  50.0,  "X7R", 0.030, 0.7e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "100nF 50V"),
    "22n_50v_0603":  ("CL10B223KB8NNNC",    "C21122",   22e-9,   50.0,  "X7R", 0.040, 0.7e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "22nF 50V"),
    "10n_50v_0603":  ("CL10B103KB8NNNC",    "C1589",    10.0e-9, 50.0,  "X7R", 0.045, 0.7e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "10nF 50V"),
    "1n_50v_0603":   ("CL10B102KB8NNNC",    "C1588",    1.0e-9,  50.0,  "X7R", 0.060, 0.7e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "1.0nF 50V"),
    "100p_100v_0603": ("CC0603JRNPO0BN101", "C107033",  100e-12, 100.0, "C0G", 0.050, 0.65e-9,
                       "Capacitor_SMD:C_0603_1608Metric", 0.9, "100pF 100V"),
    "22p_100v_0603":  ("0603CG220J101NT",   "C111955",  22e-12,  100.0, "C0G", 0.060, 0.60e-9,
                       "Capacitor_SMD:C_0603_1608Metric", 0.9, "22pF 100V"),
}


# =====================================================================================================================
#  Helper Builders for Clean, Defensive Part Declarations & Custom Manufacturer Land Patterns
# =====================================================================================================================
def add_res_0603(b: bp.Board, ref: str, key: str, net1: str, net2: str, *, series: bool = False) -> None:
    """Declare one verified 0603 1% resistor with full 75 V rating and thermal/power limits."""
    if key not in RES_0603:
        raise bp.PipelineError(f"{ref}: unknown 0603 resistor key {key!r}")
    mpn, code, ohms, label = RES_0603[key]
    b.part(
        ref, label, mpn, "Resistor_SMD:R_0603_1608Metric",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": net1, "2": net2},
        code=code, height_mm=0.55, series=series,
        abs_max_v={"1": {"min": -75.0, "max": 75.0}, "2": {"min": -75.0, "max": 75.0}},
        model={
            "kind": "R", "r": ohms, "p_rated_w": 0.1, "tempco_ppm": 100.0, "tol": 0.01,
            "src": f"UNI-ROYAL 0603WAF ({mpn}, LCSC {code}): {label} +-1%, 100 mW, 75 V",
        },
        thermal={
            "tj_max_c": 155.0, "rth_ja_k_per_w": 300.0, "margin_c": 20.0,
            "src": "UNI-ROYAL 0603WAF datasheet: -55..+155 C, 100 mW @ 70 C",
        },
    )


def add_cap(b: bp.Board, ref: str, key: str, net1: str, net2: str) -> None:
    """Declare one verified MLCC with exact ESR/ESL, voltage rating, and derating metadata."""
    if key not in CAPS:
        raise bp.PipelineError(f"{ref}: unknown capacitor key {key!r}")
    mpn, code, farad, v_rated, diel, esr, esl, fp, h_mm, label = CAPS[key]
    b.part(
        ref, label, mpn, fp,
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": net1, "2": net2},
        code=code, height_mm=h_mm,
        abs_max_v={"1": {"min": -v_rated, "max": v_rated}, "2": {"min": -v_rated, "max": v_rated}},
        model={
            "kind": "C", "c": farad, "v_rated": v_rated, "dielectric": diel,
            "esr": esr, "esl": esl, "tol": 0.10, "tc_max_c": 125.0,
            "src": f"{mpn} (LCSC {code}): {label} {diel}, ESR={esr*1e3:g} mOhm, ESL={esl*1e9:g} nH [BOM_SPEC]",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 180.0, "margin_c": 20.0,
            "src": f"{mpn} AEC-Q200/X7R/C0G MLCC operating range -55..+125 C",
        },
    )


def add_custom_footprints(b: bp.Board) -> tuple[str, str, str, str]:
    """
    Create exact manufacturer-drawing land patterns for parts absent from KiCad 10 stock libraries:
      1. TDK ACM12V SMD high-current AEC-Q200 CM choke (TDK cmf_automotive_power_acm12v_en.pdf / EasyEDA Pro filter-smd_4p-l12.0-w11.0-tl).
      2. TDK YFF31AH / Murata NFM31 3-terminal 1206 10 A feedthrough capacitor (pad-compatible 1206 3-term land pattern).
      3. TI TPS259827ONRGER 24-VQFN RGE0024M with DUAL exposed pads (TI Drawing 4223975/B, p. 53-54).
      4. Keystone 8199 US Imperial #6-32 x 1/4" 30 A 6-pin solder-in brass PCB screw terminal (Catalog M70 p. 74).
    """
    # ---- 1. TDK ACM12V-701-2PL-TL00 / ACM12V-351-2PL-TL00 (TDK cmf_automotive_power_acm12v_en.pdf & EasyEDA Pro
    #      filter-smd_4p-l12.0-w11.0-tl exact 0.000 mm match): 12.0 x 11.0 x 6.0 mm max body, 4.00 x 3.20 mm pads at
    #      x = +-5.15 mm, y = +-2.60 mm (KiCad Y-down). Windings: Pin 1 (top-left) <-> Pin 4 (top-right);
    #      Pin 2 (bot-left) <-> Pin 3 (bot-right).
    acm12v_pads = [
        {"num": "1", "kind": "smd", "shape": "rect", "at": (-5.15, -2.60), "size": (4.00, 3.20)},
        {"num": "4", "kind": "smd", "shape": "rect", "at": ( 5.15, -2.60), "size": (4.00, 3.20)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": (-5.15,  2.60), "size": (4.00, 3.20)},
        {"num": "3", "kind": "smd", "shape": "rect", "at": ( 5.15,  2.60), "size": (4.00, 3.20)},
    ]
    fp_acm12v = b.custom_footprint(
        "TDK_ACM12V_CMChoke", acm12v_pads,
        descr="TDK ACM12V SMD AEC-Q200 CM choke 12.0x11.0x6.0mm (1-4 & 2-3 windings; EasyEDA filter-smd_4p-l12.0-w11.0-tl)",
        courtyard=(14.9, 11.6), body=(12.0, 11.0),
        model_3d="pcb/aircraft_28v_14v_sc/3d/TDK_ACM12V.step",
    )

    # ---- 2. Murata NFM31HK 3-terminal feedthrough cap (JEMCPS-02916 P21 Reflow Land Pattern):
    #      Signal pads 1 & 3: outer span 4.4 mm, inner gap 2.5 mm -> width 0.95 mm at x = +-1.725 mm, height 1.4 mm.
    #      Center GND pad 2: two symmetrical lands top/bottom spanning y = [-1.5..+1.5] with 0.6 mm center gap ->
    #      1.0 x 1.2 mm at y = +-0.90 mm (plus thru-hole 0.4 mm GND vias placed outside by stitch/router).
    nfm_pads = [
        {"num": "1", "kind": "smd", "shape": "rect", "at": (-1.725,  0.0), "size": (0.95, 1.40)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.0,   -1.05), "size": (1.00, 0.90)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.0,    1.05), "size": (1.00, 0.90)},
        {"num": "3", "kind": "smd", "shape": "rect", "at": ( 1.725,  0.0), "size": (0.95, 1.40)},
    ]
    fp_nfm = b.custom_footprint(
        "Murata_NFM31HK_1206_3Term", nfm_pads,
        descr="Murata NFM31HK 1206 3-terminal 10A feedthrough capacitor, Spec JEMCPS-02916 P21",
        courtyard=(5.0, 3.6), body=(3.2, 1.6),
    )

    # ---- 3. TI TPS259827ONRGER 24-pin VQFN RGE0024M (TI Drawing 4223975/B, datasheet p. 53-54):
    #      CRITICAL: Dual exposed thermal pads! Pad 25 = IN (2.70 x 1.45 mm @ y=-0.625), Pad 26 = GND (2.70 x 0.85 mm @ y=+0.925).
    #      0.40 mm clear isolation between Pad 25 and Pad 26; 24 peripheral pads 0.575 x 0.24 mm at 0.50 mm pitch on +-1.9125 mm.
    rge_pads = []
    pitches = (-1.25, -0.75, -0.25, 0.25, 0.75, 1.25)
    for idx, y in enumerate(pitches, start=1):                      # Pins 1..6 down left side (-X)
        rge_pads.append({"num": str(idx), "kind": "smd", "shape": "roundrect", "at": (-1.9125, y), "size": (0.575, 0.24)})
    for idx, x in enumerate(pitches, start=7):                      # Pins 7..12 across bottom (+Y)
        rge_pads.append({"num": str(idx), "kind": "smd", "shape": "roundrect", "at": (x, 1.9125), "size": (0.24, 0.575)})
    for idx, y in enumerate(reversed(pitches), start=13):           # Pins 13..18 up right side (+X)
        rge_pads.append({"num": str(idx), "kind": "smd", "shape": "roundrect", "at": (1.9125, y), "size": (0.575, 0.24)})
    for idx, x in enumerate(reversed(pitches), start=19):           # Pins 19..24 across top (-Y)
        rge_pads.append({"num": str(idx), "kind": "smd", "shape": "roundrect", "at": (x, -1.9125), "size": (0.24, 0.575)})
    # Dual exposed thermal pads (Pad 25 = IN, Pad 26 = GND) per TI 4223975/B
    rge_pads.append({"num": "25", "kind": "smd", "shape": "rect", "at": (0.0, -0.625), "size": (2.70, 1.45)})
    rge_pads.append({"num": "26", "kind": "smd", "shape": "rect", "at": (0.0,  0.925), "size": (2.70, 0.85)})
    fp_rge = b.custom_footprint(
        "TI_TPS25982_RGE0024M_2EP", rge_pads,
        descr="TI TPS25982 24-VQFN 4x4mm Dual-EPAD (Pad 25=IN, Pad 26=GND), TI Drawing 4223975/B",
        courtyard=(4.9, 4.9), body=(4.0, 4.0),
    )

    # ---- 4. Keystone 8199 US Imperial #6-32 x 1/4" 30 A Vertical Screw Terminal (Keystone Catalog M70 p. 74 [C23]):
    #      6x thru-hole pins (all electrically common pin "1"), 1.93 mm (0.076") drill on 10.00 x 7.00 mm grid
    #      (x in {-5.0, 0.0, +5.0}, y in {-3.5, +3.5}), 2.85 mm round pads (0.46 mm annular ring), body 10.00 x 7.87 x 12.88 mm H.
    k8199_pads = [
        {"num": "1", "kind": "thru_hole", "shape": "circle", "at": (px, py), "size": (2.85, 2.85), "drill": 1.93}
        for px in (-5.0, 0.0, 5.0)
        for py in (-3.5, 3.5)
    ]
    fp_k8199 = b.custom_footprint(
        "Keystone_8199_6-32_30A_THT", k8199_pads,
        descr="Keystone 8199 #6-32 x 1/4 in 30A 6-pin brass vertical screw terminal (10.00x7.87x12.88 mm, M70 p. 74)",
        courtyard=(13.2, 10.2), body=(10.00, 7.87), attr="through_hole",
    )
    return fp_acm12v, fp_nfm, fp_rge, fp_k8199


def _we_cmb_vert_origin(cx: float, cy: float) -> tuple[float, float]:
    """
    Compute KiCad footprint origin (x, y) for `L_CommonMode_Wuerth_WE-CMB-M` in vertical orientation (rot=0) so its
    body center lands at (cx, cy). Local CrtYd spans X=[-1.40..12.10] (center 5.35, width 13.5 mm) and
    Y=[-8.00..15.50] (center 3.75, height 23.5 mm), saving 10 mm of X length per choke (20 mm total)!
    """
    return (round(cx - 5.35, 3), round(cy - 3.75, 3))


# =====================================================================================================================
#  Main Board Declaration
# =====================================================================================================================
def build(out: str) -> bp.Board:
    """Declare the complete 4-layer 10A 28V->14V ultra-low-EMI LTC7820 converter board (Rev B.2)."""
    # Negotiated PathFinder router preserves a 100% unbroken L2 (In1.Cu) GND shield plane, and uses 100x layer_cost
    # penalties on In2.Cu for status/gate/bootstrap nets so ZERO traces ever slice SW1/SW3/power pours!
    route_cfg = {
        "plane_layers": ["In1.Cu"],
        "routing_layers": ["F.Cu", "In2.Cu", "B.Cu"],
        "pour_first_nets": [
            "V28_IN", "RTN_28V", "V28_CM1", "RTN_CM1", "V28_CM2", "VIN_B2B",
            "VIN_SNS_IN", "VIN_CLAMP", "VIN_DM", "VIN_SC",
            "SW1", "SW3", "V14_SC_EXT", "V14_EFUSE", "V14_DM",
            "V14_CM2", "RTN_14_CM2", "V14_OUT", "RTN_14V", "CHASSIS_RF",
        ],
        "width": {
            "V28_IN": 0.5, "RTN_28V": 0.5, "V28_CM1": 0.5, "RTN_CM1": 0.5, "V28_CM2": 0.18,
            "VIN_B2B": 0.5, "VIN_SNS_IN": 0.18, "VIN_CLAMP": 0.18, "VIN_DM": 0.5,
            "VIN_SC_PRE": 0.18, "VIN_SC": 0.18, "SW1": 0.18, "SW3": 0.18, "VLOW_SC": 0.18,
            "V14_SC_EXT": 0.18, "V14_EFUSE": 0.18, "V14_DM": 0.5, "V14_CM2": 0.5,
            "RTN_14_CM2": 0.5, "V14_OUT": 0.5, "RTN_14V": 0.5, "CHASSIS_RF": 0.5,
            "GND": 0.18,
        },
        "widen": {
            "V28_IN": 2.5, "RTN_28V": 2.5, "V28_CM1": 2.5, "RTN_CM1": 2.5, "V28_CM2": 2.5,
            "VIN_B2B": 2.5, "VIN_SNS_IN": 2.5, "VIN_CLAMP": 2.5, "VIN_DM": 2.5,
            "VIN_SC_PRE": 2.5, "VIN_SC": 2.5, "SW1": 2.5, "SW3": 2.5, "VLOW_SC": 3.5,
            "V14_SC_EXT": 3.5, "V14_EFUSE": 3.5, "V14_DM": 3.5, "V14_CM2": 3.5,
            "RTN_14_CM2": 3.5, "V14_OUT": 3.5, "RTN_14V": 3.5, "CHASSIS_RF": 1.2,
        },
        "layer_cost": {
            "SW1":        {"F.Cu": 1.0,  "In2.Cu": 1.0,   "B.Cu": 10.0},
            "SW3":        {"F.Cu": 1.0,  "In2.Cu": 1.0,   "B.Cu": 10.0},
            "VLOW_SC":    {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "VIN_SC_PRE": {"F.Cu": 80.0,  "In2.Cu": 1.0,   "B.Cu": 2.0},
            "SC_INTVCC":  {"F.Cu": 1.0,   "In2.Cu": 50.0,  "B.Cu": 1.0},
            "SC_FAULT":   {"F.Cu": 150.0, "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_PGOOD":   {"F.Cu": 150.0, "In2.Cu": 100.0, "B.Cu": 1.0},
            "Q6_GATE":    {"F.Cu": 1.0,   "In2.Cu": 100.0, "B.Cu": 80.0},
            "Q6_G_DRV":   {"F.Cu": 1.0,   "In2.Cu": 100.0, "B.Cu": 80.0},
            "VIN_SNS_IN": {"F.Cu": 1.0,   "In2.Cu": 50.0,  "B.Cu": 100.0},
            "SC_BST1":    {"F.Cu": 1.0,   "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_BST2":    {"F.Cu": 1.0,   "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_BST3":    {"F.Cu": 80.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_G1":      {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "GATE_Q1":    {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_G2":      {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "GATE_Q2":    {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_G3":      {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "GATE_Q3":    {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "SC_G4":      {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
            "GATE_Q4":    {"F.Cu": 1.0,  "In2.Cu": 100.0, "B.Cu": 1.0},
        },
        "grid": 0.1,
        "minutes": 25,
    }

    b = bp.Board(
        BOARD,
        "Experimental Aircraft 28V->14V 10A Ultra-Low-EMI LTC7820 Converter",
        "B",
        out,
        layers=4,
        thickness=BOARD_T,
        router="negotiated",
        router_config=route_cfg,
        router_timeout_s=1800,
        company="emf_volt Avionics",
        keep_polarity_marks=True,
    )

    # ---- Rigid 4-layer stackup, FR-4 Tg155 laminate, and field-solver declaration (JLCPCB JLC04161H-7628)
    b.stackup(
        copper_oz=[2.0, 1.0, 1.0, 2.0],
        finish="ENIG",
        src="Rev B.2: JLCPCB 4L JLC04161H-7628 1.6mm 2oz outer / 1oz inner ENIG (unbroken L2 GND plane)",
    )
    b.laminate(
        er=4.5, loss_tangent=0.02,
        src="JLCPCB FR-4 Tg155 JLC04161H-7628 laminate datasheet (er=4.5, tan_d=0.02 @ 100 MHz)",
    )
    b.environment(
        ambient_min=-20.0, ambient_max=70.0, ambient_nominal=25.0,
        enclosure="vented", trace_rise_c=20.0,
        src="REQUIREMENTS.md & DESIGN_STANDARDS sec. 0: -20..+70 C avionics bay, 20 C max copper rise @ 1.25x",
    )
    b.thermal_board(
        cell_mm=2.0, copper_oz=[2.0, 1.0, 1.0, 2.0],
        k_fr4=0.3, k_cu=385.0, h_conv=12.0, emissivity=0.88,
        src="IPC-2221B / JLCPCB 4L 2oz/1oz FR-4 thermal grid inside vented aircraft enclosure",
    )
    b.fields(
        enabled=True,
        src="REQUIREMENTS.md & DESIGN_STANDARDS EMC-01..06: post-route RE and TLM PDN field verification",
        re={
            "standard": "FCC 15.109 class B", "distance_m": 3.0, "f_min_hz": 30e6, "f_max_hz": 1e9,
            "cell_mm": 1.0, "air_mm": 10, "cpml_cells": 8, "detector": "peak", "margin_db": 6,
            "src": "Native Nihil RE solver @ 3 m (FCC 15.109 class B; emi-sim scales +9.54 dB to 1 m DO-160G Cat M 34 dBuV/m)",
        },
        peec={
            "radius_mm": 5.0, "pkg_l_nh_default": 1.0,
            "pkg_src": "Standard SMD/QFN package inductance reference",
        },
    )

    # Register exact vendor custom land patterns (incl. TDK ACM12V & Keystone 8199 US Imperial #6-32 30A terminal)
    fp_acm12v, fp_nfm, fp_rge, fp_k8199 = add_custom_footprints(b)

    # =================================================================================================================
    #  STAGE 1: 28V Input #6-32 Bolted Screw Terminals, #4-40 Chassis Mounts, 5 kW Input TVS & Outer Input Y-Caps
    # =================================================================================================================
    # 4x 3.2 mm plated mounting holes (free-fits US #4-40 screws per #98/#109!) bonded to isolated CHASSIS_RF
    for href, _, _ in MOUNT_HOLES:
        b.part(
            href, "#4-40 CHASSIS", "4-40_MOUNT_CHASSIS_RF", "MountingHole:MountingHole_3.2mm_M3_Pad_Via",
            [("1", "CHASSIS", "passive")], {"1": "CHASSIS_RF"},
            in_bom=False, height_mm=0.1,
            note="3.2 mm plated mounting hole (fits US #4-40 screw & legacy M3) tied to isolated CHASSIS_RF",
        )

    # Opposing-end US Imperial Keystone 8199 #6-32 x 1/4" 30 A screw terminals (3.0x margin, RED-01 bolted lug!)
    for jref, jval, jnet in [
        ("J1", "28V_IN #6-32",  "V28_IN"),
        ("J2", "28V_RTN #6-32", "RTN_28V"),
        ("J3", "14V_OUT #6-32", "V14_OUT"),
        ("J4", "14V_RTN #6-32", "RTN_14V"),
    ]:
        b.part(
            jref, jval, "8199", fp_k8199,
            [("1", "STUD", "passive")], {"1": jnet},
            code="", height_mm=12.88,
            note="Keystone 8199 #6-32 x 1/4 in 30A 6-pin brass vertical screw terminal (92k DigiKey $1.04; opt. 8199-SEMS)",
            abs_max_v={"1": {"min": -250.0, "max": 250.0}},
            model={
                "kind": "connector", "i_rated_a": 30.0, "r_contact": 0.0005,
                "src": "Keystone Electronics Catalog M70 p. 74: 8199 #6-32 brass matte-tin terminal, 30 A, 0.5 mOhm [C23]",
            },
            thermal={
                "tc_max_c": 150.0, "rth_ja_k_per_w": 25.0, "margin_c": 20.0,
                "src": "Keystone 8199 brass matte-tin screw terminal: -55..+150 C [C23]",
            },
        )

    # Input 5 kW bidirectional DO-160G Section 17 spike TVS directly across J1/J2 (Brightking/YAGEO deep-stock C112941!)
    b.part(
        "D1", "5.0SMDJ33CA", "5.0SMDJ33CA/TR13", "Diode_SMD:D_SMC",
        [("1", "A1", "passive"), ("2", "A2", "passive")], {"1": "V28_IN", "2": "RTN_28V"},
        code="C112941", height_mm=2.62,
        tvs={"vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3},
        model={
            "kind": "tvs", "vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3, "ipp": 93.9,
            "p_max_w": 5000.0, "bidirectional": True, "pins": {"a": "2", "k": "1"},
            "src": "Brightking/YAGEO 5.0SMDJ33CA/TR13 (LCSC C112941): VRWM 33V, VBR 36.7V min, VC 53.3V @ 93.9A [C6]",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 50.0, "margin_c": 20.0,
            "src": "Brightking 5.0SMDJ SMC thermal spec: -55..+150 C",
        },
    )

    # Outer Input Y-Caps (quad-decade 2.2 nF // 1.0 nF // 100 pF // 22 pF C0G -> CHASSIS_RF: HF/VHF/ILS/ADS-B/GPS/2.4G!)
    add_cap(b, "CY1",  "2n2_500v_1206",  "V28_IN",  "CHASSIS_RF")
    add_cap(b, "CY2",  "2n2_500v_1206",  "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY3",  "1n_500v_1206",   "V28_IN",  "CHASSIS_RF")
    add_cap(b, "CY4",  "1n_500v_1206",   "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY9",  "100p_100v_0603", "V28_IN",  "CHASSIS_RF")  # UHF / ILS GS / ADS-B 978 MHz shunt (SRF ~620 MHz)
    add_cap(b, "CY10", "22p_100v_0603",  "V28_IN",  "CHASSIS_RF")  # ADS-B 1090 / GPS L1 1575 / 2.4G shunt (SRF ~1.35 GHz)
    add_cap(b, "CY11", "100p_100v_0603", "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY12", "22p_100v_0603",  "RTN_28V", "CHASSIS_RF")

    # =================================================================================================================
    #  STAGE 2: 28V Input Bidirectional CM/DM Filter & LT4363HMS-2 Surge Stopper / -60V Rev-Pol / 8.33A eFuse
    # =================================================================================================================
    # Stage 2A & 2B: Dual Cascaded SMD AEC-Q200 NiZn VHF/UHF/L-Band CM Chokes (TDK ACM12V-701-2PL-TL00, C136497:
    # 700 Ohm @ 100 MHz, 7.6 uH ref, 8 A @ 85 C, 6.0 mOhm max, 80 V, 6.0 mm tall; Windings 1-4 & 2-3 per TDK spec!)
    b.part(
        "L1", "700R 8A CM", "ACM12V-701-2PL-TL00", fp_acm12v,
        [("1", "IN1", "passive"), ("4", "OUT1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive")],
        {"1": "V28_IN", "4": "V28_CM1", "2": "RTN_28V", "3": "RTN_CM1"},
        code="C136497", height_mm=6.0, series=True,
        abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 7.6e-6, "k": 0.985, "dcr": 0.0060, "r_core": 1400.0,
            "c_w": 0.45e-12, "c_inter": 2.0e-12, "i_rated": 8.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "TDK ACM12V-701-2PL-TL00 (LCSC C136497): 7.6 uH ref, 700R @ 100MHz, 8A, 6.0 mOhm, 80V AEC-Q200",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 32.0, "margin_c": 20.0,
            "src": "TDK ACM12V-701-2PL-TL00: -40..+125 C operating",
        },
    )

    # Stage 2B: Inner HF NiZn VHF/UHF CM Choke (TDK ACM12V-701-2PL-TL00: Winding 1 = 1-4 [RTN_CM1->GND],
    # Winding 2 = 2-3 [V28_CM1->V28_CM2]; dots on left pins 1 & 2 -> zero-crossing planar F.Cu RTN_CM1 link!)
    b.part(
        "L2", "700R 8A CM", "ACM12V-701-2PL-TL00", fp_acm12v,
        [("1", "IN1", "passive"), ("4", "OUT1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive")],
        {"1": "RTN_CM1", "4": "GND", "2": "V28_CM1", "3": "V28_CM2"},
        code="C136497", height_mm=6.0, series=True,
        abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 7.6e-6, "k": 0.985, "dcr": 0.0060, "r_core": 1400.0,
            "c_w": 0.45e-12, "c_inter": 2.0e-12, "i_rated": 8.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "TDK ACM12V-701-2PL-TL00 (LCSC C136497): 7.6 uH ref, 700R @ 100MHz, 8A, 6.0 mOhm, 80V AEC-Q200",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 32.0, "margin_c": 20.0,
            "src": "TDK ACM12V-701-2PL-TL00: -40..+125 C operating",
        },
    )

    # Post-CM2 differential bypass & VHF C0G caps (4x 4.7 uF per #29/#30 EMI upgrade -> +19.8 dB Cat M / +11.5 dB CISPR 25!)
    add_cap(b, "C1",  "4u7_100v_1210", "V28_CM2", "GND")
    add_cap(b, "C2",  "4u7_100v_1210", "V28_CM2", "GND")
    add_cap(b, "C55", "4u7_100v_1210", "V28_CM2", "GND")
    add_cap(b, "C56", "4u7_100v_1210", "V28_CM2", "GND")
    add_cap(b, "C3",  "10n_100v_1206", "V28_CM2", "GND")
    add_cap(b, "C4",  "10n_100v_1206", "V28_CM2", "GND")

    # LT4363IMS-2#TRPBF Surge Stopper & Auto-Retry Input eFuse (MSOP-12, deep-stock C118131, verified against 4363fb.pdf p. 2:
    # 1:FB, 2:OUT, 3:SNS, 4:GATE, 5:VCC, 6:SHDN, 7:OV, 8:UV, 9:GND, 10:FLT, 11:ENOUT, 12:TMR)
    b.part(
        "U1", "LT4363IMS-2", "LT4363IMS-2#TRPBF", "Package_SO:MSOP-12_3x4.039mm_P0.65mm",
        [
            ("1",  "FB",    "input"),          ("2",  "OUT",   "passive"),
            ("3",  "SNS",   "input"),          ("4",  "GATE",  "output"),
            ("5",  "VCC",   "power_in"),       ("6",  "SHDN",  "input"),
            ("7",  "OV",    "input"),          ("8",  "UV",    "input"),
            ("9",  "GND",   "power_in"),       ("10", "FLT",   "open_collector"),
            ("11", "ENOUT", "no_connect"),     ("12", "TMR",   "passive"),
        ],
        {
            "1": "SURGE_FB", "2": "VIN_CLAMP", "3": "VIN_SNS_IN", "4": "LT4363_GATE",
            "5": "V28_CM2", "6": "SURGE_SHDN", "7": "GND", "8": "SURGE_UV",
            "9": "GND", "10": "SURGE_FLT", "12": "SURGE_TMR",
        },
        code="C118131", height_mm=1.1,
        note="I-grade (-40..+85 C) deep-stock JLCPCB C118131 (2,549 stk); MSOP-12 pinout verified per 4363fb.pdf p. 2",
        abs_max_v={
            "1": {"min": -0.3, "max": 10.0},   "2": {"min": -60.0, "max": 100.0},
            "3": {"min": -60.0, "max": 100.0}, "4": {"min": -0.3, "max": 115.0},
            "5": {"min": -60.0, "max": 100.0}, "6": {"min": -60.0, "max": 100.0},
            "7": {"min": -60.0, "max": 100.0}, "8": {"min": -60.0, "max": 100.0},
            "10": {"min": -0.3, "max": 100.0}, "12": {"min": -0.3, "max": 10.0},
        },
    )

    # Back-to-back COMMON-DRAIN N-channel MOSFETs per ADI 4363fb.pdf Fig. 6 (p. 15) & p. 20 (-80V low-standby):
    #   - Q6 (left, FH3210GS C5453915): S=V28_CM2, D=VIN_B2B (100V 4.5 mOhm rev-pol blocker; gate clamped by Q7)
    #   - Q5 (right, IPB020N10N5LF C536484): D=VIN_B2B, S=VIN_SNS_IN (wide-FBSOA linear surge pass FET regulated by LT4363 GATE)
    b.part(
        "Q6", "FH3210GS", "FH3210GS", "Package_TO_SOT_SMD:TDSON-8-1",
        [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"),
         ("4", "G", "input"), ("5", "D", "passive")],
        {"1": "V28_CM2", "2": "V28_CM2", "3": "V28_CM2", "4": "Q6_GATE", "5": "VIN_B2B"},
        code="C5453915", height_mm=1.1,
        abs_max_v={"5": {"min": -60.0, "max": 100.0}, "4": {"min": -60.0, "max": 115.0},
                   "1": {"min": -60.0, "max": 100.0}, "2": {"min": -60.0, "max": 100.0}, "3": {"min": -60.0, "max": 100.0}},
        model={
            "kind": "mosfet", "type": "nmos", "vth": 2.0, "kp": 130.0, "lambda": 0.008,
            "rds_on": 0.0045, "vgs_rds_on": 10.0, "cgs": 3.24e-9, "cgd": 0.052e-9,
            "i_max_a": 78.0, "p_max_w": 76.0, "vds_max_v": 100.0, "vgs_max_v": 20.0,
            "pins": {"d": "5", "g": "4", "s": "1"},
            "src": "XIN FEI HONG FH3210GS (LCSC C5453915): 100V, 4.5 mOhm @ 10V, 78A, Qg=51.3 nC (4363fb Fig. 6 Q2 blocker)",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 45.0, "rth_jc_k_per_w": 1.6, "pad_mm2": 22.0, "margin_c": 25.0,
            "src": "FH3210GS PDFN5x6-8L: -55..+150 C, Pmax 76 W",
        },
    )
    b.part(
        "Q5", "IPB020N10N5LF", "IPB020N10N5LF", "Package_TO_SOT_SMD:TO-263-2",
        [("1", "G", "input"), ("2", "D", "passive"), ("3", "S", "passive")],
        {"G": "Q5_GATE", "D": "VIN_B2B", "S": "VIN_SNS_IN"},
        code="C536484", height_mm=4.6,
        abs_max_v={"D": {"min": -60.0, "max": 100.0}, "S": {"min": -0.3, "max": 100.0}, "G": {"min": -0.3, "max": 115.0}},
        model={
            "kind": "mosfet", "type": "nmos", "vth": 3.0, "kp": 250.0, "lambda": 0.005,
            "rds_on": 0.0020, "vgs_rds_on": 10.0, "cgs": 5.5e-9, "cgd": 0.15e-9,
            "i_max_a": 176.0, "p_max_w": 250.0, "vds_max_v": 100.0, "vgs_max_v": 20.0,
            "pins": {"d": "2", "g": "1", "s": "3"},
            "src": "Infineon IPB020N10N5LF datasheet: 100V, 2.0 mOhm @ 10V, 176A linear-FBSOA pass FET [C4]",
        },
        thermal={
            "tj_max_c": 175.0, "rth_ja_k_per_w": 35.0, "rth_jc_k_per_w": 0.5, "pad_mm2": 100.0, "margin_c": 25.0,
            "src": "Infineon IPB020N10N5LF PG-TO263-3: TJmax 175 C, RthJC 0.5 K/W",
        },
    )

    # ADI 4363fb.pdf Fig. 6 (p. 15) + p. 20 low-standby -60V reverse-polarity gate-turnoff network:
    #   - R35 (10R): LT4363 GATE -> Q5_GATE (Fig. 6 R3 gate stopper)
    #   - R1 (1M 1206 200V): LT4363 GATE -> Q6_G_DRV (Fig. 6 R5 HV reverse isolation)
    #   - R36 (10R): Q6_G_DRV -> Q6_GATE (Fig. 6 R4 gate stopper)
    #   - Q7 (MMBT5551LT1G NPN 160V SOT-23 Style 6: 1=B, 2=E, 3=C): clamps Q6_G_DRV to V28_CM2 during -60V rev-pol
    #   - D3 (BAS16HT1G): A=V28_CM2, K=REV_BASE (clamps Q7 reverse Vbe to -0.7V in forward mode)
    #   - R37 (10k 1206 250mW 200V) + D4 (BAS16HT1G, A=GND, K=REV_R7_BOT): 0 mW forward standby, turns Q7 ON at rev-pol
    add_res_0603(b, "R35", "10R", "LT4363_GATE", "Q5_GATE")
    add_res_0603(b, "R36", "10R", "Q6_G_DRV",    "Q6_GATE")
    b.part(
        "R1", "1M 200V", "1206W4F1004T5E", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "LT4363_GATE", "2": "Q6_G_DRV"},
        code="C17927", height_mm=0.65,
        abs_max_v={"1": {"min": -100.0, "max": 200.0}, "2": {"min": -100.0, "max": 200.0}},
        model={
            "kind": "R", "r": 1.0e6, "p_rated_w": 0.25, "tempco_ppm": 100.0, "tol": 0.01,
            "src": "UNI-ROYAL 1206W4F1004T5E (LCSC C17927): 1 MOhm 1% 250 mW 200V (4363fb Fig. 6 R5)",
        },
        thermal={"tj_max_c": 155.0, "rth_ja_k_per_w": 200.0, "margin_c": 20.0, "src": "UNI-ROYAL 1206W4F"},
    )
    b.part(
        "R37", "10k 250mW", "1206W4F1002T5E", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "REV_BASE", "2": "REV_R7_BOT"},
        code="C17902", height_mm=0.65,
        abs_max_v={"1": {"min": -100.0, "max": 200.0}, "2": {"min": -100.0, "max": 200.0}},
        model={
            "kind": "R", "r": 10000.0, "p_rated_w": 0.25, "tempco_ppm": 100.0, "tol": 0.01,
            "src": "UNI-ROYAL 1206W4F1002T5E (LCSC C17902): 10 kOhm 1% 250 mW 200V (4363fb Fig. 6 R7)",
        },
        thermal={"tj_max_c": 155.0, "rth_ja_k_per_w": 200.0, "margin_c": 20.0, "src": "UNI-ROYAL 1206W4F"},
    )
    b.part(
        "Q7", "MMBT5551", "MMBT5551LT1G", "Package_TO_SOT_SMD:SOT-23",
        [("1", "B", "input"), ("2", "E", "passive"), ("3", "C", "passive")],
        {"1": "REV_BASE", "2": "V28_CM2", "3": "Q6_G_DRV"},
        code="C41095", height_mm=1.1,
        abs_max_v={"1": {"min": -60.0, "max": 160.0}, "2": {"min": -60.0, "max": 160.0}, "3": {"min": -60.0, "max": 160.0}},
        model={
            "kind": "bjt", "polarity": "npn", "is": 1.0e-14, "bf": 120.0,
            "vceo_max_v": 160.0, "vbe_max_v": 6.0, "ic_max_a": 0.6, "p_rated_w": 0.225, "tj_max_c": 150.0,
            "pins": {"b": "1", "e": "2", "c": "3"},
            "src": "onsemi MMBT5551LT1G Rev. 12 (SOT-23 Style 6: 1=B, 2=E, 3=C): VCEO 160V, VEBO 6V, IC 600mA [C1]",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 417.0, "margin_c": 25.0,
            "src": "onsemi MMBT5551LT1G datasheet p. 1: TJmax 150 C, RthJA 417..556 K/W",
        },
    )
    b.part(
        "D3", "BAS16HT1G", "BAS16HT1G", "Diode_SMD:D_SOD-323",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "REV_BASE", "A": "V28_CM2"},
        code="C131148", height_mm=1.0,
        abs_max_v={"1": {"min": -85.0, "max": 85.0}, "2": {"min": -85.0, "max": 85.0}},
        model={
            "kind": "diode", "is_a": 5e-9, "n": 1.8, "rs": 1.2, "bv": 85.0, "i_max_a": 0.2, "p_max_w": 0.2,
            "pins": {"a": "2", "k": "1"},
            "src": "onsemi BAS16HT1G (LCSC C131148): VRRM 85V, IF 200 mA (4363fb Fig. 6 D2 Vbe clamp) [C1]",
        },
        thermal={"tj_max_c": 150.0, "rth_ja_k_per_w": 556.0, "margin_c": 25.0, "src": "onsemi BAS16HT1G SOD-323: TJmax 150 C"},
    )
    b.part(
        "D4", "BAS16HT1G", "BAS16HT1G", "Diode_SMD:D_SOD-323",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "REV_R7_BOT", "A": "GND"},
        code="C131148", height_mm=1.0,
        abs_max_v={"1": {"min": -85.0, "max": 85.0}, "2": {"min": -85.0, "max": 85.0}},
        model={
            "kind": "diode", "is_a": 5e-9, "n": 1.8, "rs": 1.2, "bv": 85.0, "i_max_a": 0.2, "p_max_w": 0.2,
            "pins": {"a": "2", "k": "1"},
            "src": "onsemi BAS16HT1G (LCSC C131148): VRRM 85V (4363fb p. 20 D3 zero-standby-current blocking diode)",
        },
        thermal={"tj_max_c": 150.0, "rth_ja_k_per_w": 556.0, "margin_c": 25.0, "src": "onsemi BAS16HT1G SOD-323: TJmax 150 C"},
    )

    # Input eFuse sense resistor (RALEC LR2512-22R006F4 6.0 mOhm 2W 25 ppm -> 50 mV / 6 mOhm = 8.33 A auto-retry trip)
    b.part(
        "R2", "6mR 2W", "LR2512-22R006F4", "Resistor_SMD:R_2512_6332Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "VIN_SNS_IN", "2": "VIN_CLAMP"},
        code="C323799", height_mm=0.7, series=True,
        abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
        model={
            "kind": "R", "r": 0.006, "p_rated_w": 2.0, "tempco_ppm": 25.0, "tol": 0.01,
            "src": "RALEC LR2512-22R006F4 (LCSC C323799): 6.0 mOhm +-1%, 2.0 W, +-25 ppm/C",
        },
        thermal={
            "tj_max_c": 170.0, "rth_ja_k_per_w": 65.0, "margin_c": 25.0,
            "src": "RALEC LR2512 2W metal-strip shunt: -55..+170 C",
        },
    )

    # LT4363 dividers & timer (FB=33.79V clamp, UV=15.3V crank ride-through, TMR=220nF ~9ms SOA-safe surge cutoff)
    add_res_0603(b, "R3", "255k", "VIN_CLAMP", "SURGE_FB")
    add_res_0603(b, "R4", "10k",  "SURGE_FB",  "GND")
    add_res_0603(b, "R5", "110k", "V28_CM2",   "SURGE_UV")
    add_res_0603(b, "R6", "10k",  "SURGE_UV",  "GND")
    add_res_0603(b, "R7", "100k", "V28_CM2",   "SURGE_SHDN")
    add_res_0603(b, "R8", "100k", "VIN_CLAMP", "SURGE_FLT")
    add_cap(b, "C5", "220n_50v_0603", "SURGE_TMR", "GND")

    # Input DM Filter Inductor (YJYCOIN YSPIT0770A-6R8M C19188698: 6.8 uH, 12.8 A Irms / 9.5 A Isat, 19.6 mOhm) + Damper
    b.part(
        "L3", "6.8uH 12.8A", "YSPIT0770A-6R8M", "Inductor_SMD:L_Coilcraft_XAL7070-XXX",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "VIN_CLAMP", "2": "VIN_DM"},
        code="C19188698", height_mm=7.0, series=True,
        abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
        model={
            "kind": "L", "l": 6.8e-6, "dcr": 0.0196, "i_sat": 9.5, "l_sat_frac": 0.7, "tc_max_c": 125.0,
            "src": "YJYCOIN YSPIT0770A-6R8M (LCSC C19188698): 6.8 uH, 19.6 mOhm max, 12.8 A Irms / 9.5 A Isat (5 A nom / 7.8 A crank)",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 30.0, "margin_c": 25.0,
            "src": "YJYCOIN YSPIT0770A molded alloy inductor: -40..+125 C",
        },
    )
    for cref in ("C6", "C7"):
        b.part(
            cref, "33uF 63V", "HBW330M1JTR-0810", "Capacitor_SMD:CP_Elec_8x10.5",
            [("1", "+", "passive"), ("2", "-", "passive")], {"+": "VIN_DM", "-": "DAMP_IN_MID"},
            code="C3031615", height_mm=10.0,
            abs_max_v={"1": {"min": -63.0, "max": 63.0}, "2": {"min": -63.0, "max": 63.0}},
            model={
                "kind": "C", "c": 33.0e-6, "v_rated": 63.0, "dielectric": "electrolytic",
                "esr": 0.040, "esl": 3.0e-9, "tol": 0.20, "tc_max_c": 125.0,
                "src": "Lelon HBW330M1JTR-0810 (LCSC C3031615): 33 uF 63V (>53.3V TVS) -55..+125 C hybrid polymer, 40 mOhm",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 45.0, "margin_c": 20.0,
                "src": "Lelon HBW 8x10 hybrid polymer: -55..+125 C (4,000 h @ 125 C)",
            },
        )
    b.part(
        "R9", "0.39R 1W", "25121WF390LT4E", "Resistor_SMD:R_2512_6332Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "DAMP_IN_MID", "2": "GND"},
        code="C60780", height_mm=0.7,
        abs_max_v={"1": {"min": -80.0, "max": 80.0}, "2": {"min": -80.0, "max": 80.0}},
        model={
            "kind": "R", "r": 0.39, "p_rated_w": 1.0, "tempco_ppm": 200.0, "tol": 0.01,
            "src": "UNI-ROYAL 25121WF390LT4E (LCSC C60780, JLCPCB in-stock): 0.39 Ohm +-1%, 1 W Input Middlebrook damper",
        },
        thermal={
            "tj_max_c": 155.0, "rth_ja_k_per_w": 65.0, "margin_c": 25.0,
            "src": "UNI-ROYAL 25121WF: -55..+155 C",
        },
    )

    # =================================================================================================================
    #  STAGE 3: Shielded LTC7820 2:1 Switching Core (inside compact Laird BMI-S-206-F 36.83 x 33.68 x 5.08 mm Cage)
    # =================================================================================================================
    # Soldered 2-piece Nickel-Silver RF Shield Frame (Laird BMI-S-206-F + snap lid BMI-S-206-C, >48 dB VHF SE)
    b.part(
        "SH1", "BMI-S-206-F", "BMI-S-206-F", "RF_Shielding:Laird_Technologies_BMI-S-206-F_36.83x33.68mm",
        [("1", "SHIELD", "passive")], {"1": "GND"},
        code="", height_mm=5.08,
        note="Laird BMI-S-206-F frame + BMI-S-206-C snap cover (36.83x33.68x5.08mm), DigiKey/Mouser hand-fit",
    )

    # Input bulkhead 3-terminal feedthrough cap at shield entry (TDK YFF31AH2A104MT0Y0N C433069: 100 nF, 100 V, 10 A, 125 C!)
    b.part(
        "FL1", "100nF 10A FT", "YFF31AH2A104MT0Y0N", fp_nfm,
        [("1", "IN", "passive"), ("2", "GND", "passive"), ("3", "OUT", "passive")],
        {"1": "VIN_DM", "2": "GND", "3": "VIN_SC_PRE"},
        code="C433069", height_mm=1.3, series=True,
        abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}, "3": {"min": -100.0, "max": 100.0}},
        model={
            "kind": "connector", "i_rated_a": 10.0, "r_contact": 0.0015, "pairs": [["1", "3"]],
            "src": "TDK YFF31AH2A104MT0Y0N (LCSC C433069, 3,852 stk): 10 A, 100 V, 100 nF, -55..+125 C 3-term FT",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 120.0, "margin_c": 20.0,
            "src": "TDK YFF31AH2A104MT0Y0N: -55..+125 C operating",
        },
    )

    # LTC7820 ISENSE current-sense resistor (RALEC LR2512-23R003F4 3.0 mOhm 3W 25 ppm -> 50 mV / 3 mOhm = 16.7 A peak OCP!)
    b.part(
        "R10", "3mR 3W", "LR2512-23R003F4", "Resistor_SMD:R_2512_6332Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "VIN_SC_PRE", "2": "VIN_SC"},
        code="C154686", height_mm=0.7, series=True,
        abs_max_v={"1": {"min": -80.0, "max": 80.0}, "2": {"min": -80.0, "max": 80.0}},
        model={
            "kind": "R", "r": 0.003, "p_rated_w": 3.0, "tempco_ppm": 25.0, "tol": 0.01,
            "src": "RALEC LR2512-23R003F4 (LCSC C154686): 3.0 mOhm +-1%, 3.0 W, +-25 ppm/C",
        },
        thermal={
            "tj_max_c": 170.0, "rth_ja_k_per_w": 65.0, "margin_c": 25.0,
            "src": "RALEC LR2512 3W metal-strip shunt: -55..+170 C",
        },
    )

    # Core VIN_SC local bypass bank inside shield can (6x 4.7 uF + 2x 2.2 uF 100V X7R 1210 = 32.6 uF nom / ~22 uF eff)
    for cref in ("C8", "C9", "C10", "C11", "C12", "C13"):
        add_cap(b, cref, "4u7_100v_1210", "VIN_SC", "GND")
    for cref in ("C14", "C15"):
        add_cap(b, cref, "2u2_100v_1210", "VIN_SC", "GND")

    # LTC7820IUFD#PBF 2:1 Fixed-Ratio High-Power Charge-Pump Controller (QFN-28 4x5mm + EPAD Pin 29)
    # Exact pin table verified against LTC7820 datasheet Rev C (7820fc.pdf p. 2) and mapped to native `ltc7820` C++ model!
    b.part(
        "U2", "LTC7820IUFD", "LTC7820IUFD#PBF",
        "Package_DFN_QFN:QFN-28-1EP_4x5mm_P0.5mm_EP2.65x3.65mm",
        [
            ("1",  "VHIGH_SENSE", "input"),          ("2",  "NC2",        "no_connect"),
            ("3",  "HYS_PRGM",    "passive"),        ("4",  "TIMER",      "passive"),
            ("5",  "FREQ",        "passive"),        ("6",  "RUN",        "input"),
            ("7",  "PGOOD",       "open_collector"), ("8",  "UV",         "input"),
            ("9",  "FAULT",       "open_collector"), ("10", "NC10",       "no_connect"),
            ("11", "EXTVCC",      "power_in"),       ("12", "INTVCC",     "power_out"),
            ("13", "NC13",        "no_connect"),     ("14", "VCC",        "power_in"),
            ("15", "G4",          "output"),         ("16", "SW3",        "passive"),
            ("17", "G3",          "output"),         ("18", "BOOST3",     "passive"),
            ("19", "VLOW_SENSE",  "input"),          ("20", "VLOW",       "power_out"),
            ("21", "G2",          "output"),         ("22", "BOOST2",     "passive"),
            ("23", "BOOST1",      "passive"),        ("24", "G1",         "output"),
            ("25", "SW1",         "passive"),        ("26", "NC26",       "no_connect"),
            ("27", "ISENSE_P",    "input"),          ("28", "ISENSE_N",   "input"),
            ("29", "GND",         "power_in"),
        ],
        {
            "1": "VIN_SC",       "3": "SC_HYS",      "4": "SC_TIMER",   "5": "SC_FREQ",
            "6": "SC_RUN",       "7": "SC_PGOOD",    "8": "SC_INTVCC",  "9": "SC_FAULT",
            "11": "VLOW_SC",     "12": "SC_INTVCC",  "14": "SC_VCC",    "15": "SC_G4",
            "16": "SW3",         "17": "SC_G3",      "18": "SC_BST3",   "19": "VLOW_SC",
            "20": "VLOW_SC",     "21": "SC_G2",      "22": "SC_BST2",   "23": "SC_BST1",
            "24": "SC_G1",       "25": "SW1",        "27": "VIN_SC_PRE","28": "SC_ISNS_N",
            "29": "GND",
        },
        code="C690243", height_mm=0.8,
        abs_max_v={
            "1":  {"min": -0.3, "max": 80.0}, "3":  {"min": -0.3, "max": 6.0},
            "4":  {"min": -0.3, "max": 6.0},  "5":  {"min": -0.3, "max": 6.0},
            "6":  {"min": -0.3, "max": 6.0},  "7":  {"min": -0.3, "max": 45.0},
            "8":  {"min": -0.3, "max": 6.0},  "9":  {"min": -0.3, "max": 80.0},
            "11": {"min": -0.3, "max": 45.0}, "12": {"min": -0.3, "max": 6.0},
            "14": {"min": -0.3, "max": 80.0}, "15": {"min": -0.3, "max": 6.0},
            "16": {"min": -5.0, "max": 45.0}, "17": {"min": -5.0, "max": 51.0},
            "18": {"min": -0.3, "max": 51.0}, "19": {"min": -0.3, "max": 45.0},
            "20": {"min": -0.3, "max": 45.0}, "21": {"min": -0.3, "max": 51.0},
            "22": {"min": -0.3, "max": 51.0}, "23": {"min": -0.3, "max": 86.0},
            "24": {"min": -5.0, "max": 86.0}, "25": {"min": -5.0, "max": 80.0},
            "27": {"min": -0.3, "max": 80.0}, "28": {"min": -0.3, "max": 80.0},
        },
        model={
            "kind": "ltc7820", "f_sw": 202200.0, "t_dead_s": 50e-9, "v_drv": 5.6,
            "t_rise_s": 30e-9, "t_fall_s": 25e-9, "r_drv_hi": 6.2, "r_drv_lo": 3.3,
            "r_eq_avg": 0.01764, "uvlo_on": 4.5, "uvlo_off": 4.0, "i_q": 0.002,
            "qg_total_c": 1.12e-7, "extvcc_vout": 1, "fidelity": "averaged",
            "pins": {
                "vin": "1", "gnd": "29", "vout": "20", "sw1": "25", "sw2": "16",
                "tg1": "24", "bg1": "21", "tg2": "17", "bg2": "15", "run": "6",
            },
            "src": "ADI LTC7820 datasheet Rev C (7820fc.pdf p. 3: t_dead 50ns, INTVCC 5.6V) [R1]",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 43.0, "rth_jc_k_per_w": 3.4, "pad_mm2": 9.7, "margin_c": 25.0,
            "src": "ADI LTC7820 datasheet p. 2 UFD-28: TJmax 125 C, RthJA 43 K/W, RthJC(bot) 3.4 K/W [R1]",
        },
    )

    # LTC7820 configuration passives (202.2 kHz, +/-1V HYS, 65 ms TIMER, RUN divider, RC-filtered VCC, INTVCC decoupling)
    add_res_0603(b, "R11", "64k9", "SC_FREQ",   "GND")         # R_FREQ = 64.9k -> 202.2 kHz
    add_res_0603(b, "R12", "100k", "SC_HYS",    "GND")         # R_HYS = 100k -> +/-1.0V pre-balance window
    add_cap(b,      "C16", "100n_50v_0603", "SC_TIMER", "GND") # C_TIMER = 100nF -> ~65 ms retry period
    add_res_0603(b, "R13", "110k", "VIN_SC",    "SC_RUN")      # RUN divider: 14.64V typ / 15.36V max ON (<18V crank)
    add_res_0603(b, "R14", "10k",  "SC_RUN",    "GND")
    add_res_0603(b, "R15", "10R",  "VIN_SC",    "SC_VCC")      # Quiet RC filter for LTC7820 VCC pin
    add_cap(b,      "C17", "1u_100v_1206", "SC_VCC", "GND")
    add_cap(b,      "C18", "4u7_25v_0805", "SC_INTVCC", "GND")
    add_cap(b,      "C19", "100n_50v_0603", "SC_INTVCC", "GND")
    add_res_0603(b, "R16", "10k",  "SC_INTVCC", "SC_PGOOD")    # PGOOD pull-up
    # LTC7820 /FAULT pull-up divider from regulated SC_INTVCC -> TPS25982 EN/UVLO (4.46V typ / 4.70V max < 6.0V Rec Max!)
    add_res_0603(b, "R17", "10k",  "SC_INTVCC", "SC_FAULT")
    add_res_0603(b, "R18", "39k2", "SC_FAULT",  "GND")
    # LTC7820 ISENSE- RC filter (100 Ohm + 100 nF per 7820fc.pdf p. 9 & 11 for clean OCP noise blanking)
    add_res_0603(b, "R34", "100R", "VIN_SC",    "SC_ISNS_N", series=True)
    add_cap(b,      "C53", "100n_50v_0603", "VIN_SC_PRE", "SC_ISNS_N")

    # Bootstrap cascade (3x 1N5819WS 40V 1A Schottky + 10R/22R/22R inrush/EMI damping resistors + 220nF/100nF/100nF)
    # Series resistors limit first-edge charge-sharing spikes < 0.7 A, eliminate VHF bootstrap ringing, and keep
    # BOOST3 strictly positive (> +1.5 V >> -0.3 V abs max) during the first SW3 falling edge!
    for rref, rkey, src_net, mid_net, dref, dst_net in [
        ("R38", "10R", "SC_INTVCC", "BST3_A", "D5", "SC_BST3"),
        ("R39", "22R", "SC_BST3",   "BST2_A", "D6", "SC_BST2"),
        ("R40", "22R", "SC_BST2",   "BST1_A", "D7", "SC_BST1"),
    ]:
        add_res_0603(b, rref, rkey, src_net, mid_net)
        b.part(
            dref, "1N5819WS", "1N5819WS", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": dst_net, "A": mid_net},
            code="C191023", height_mm=1.0,
            abs_max_v={"1": {"min": -5.0, "max": 86.0}, "2": {"min": -5.0, "max": 86.0}},
            model={
                "kind": "diode", "is_a": 2.0e-6, "n": 1.05, "rs": 0.45, "bv": 40.0, "i_max_a": 1.0, "p_max_w": 1.0,
                "pins": {"a": "2", "k": "1"},
                "src": "1N5819WS (LCSC C191023) SOD-323: 40V, 1.0A continuous, 9A IFSM (bootstrap charge pump)",
            },
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 500.0, "margin_c": 20.0, "src": "1N5819WS SOD-323: TJmax 125 C"},
        )
    add_cap(b, "C20", "220n_50v_0603", "SC_BST3", "SW3")       # 220nF reservoir feeds C21/C22 without BOOST3 droop
    add_cap(b, "C21", "100n_50v_0603", "SC_BST2", "VLOW_SC")   # 100nF per LTC7820 7820fc.pdf p. 1
    add_cap(b, "C22", "100n_50v_0603", "SC_BST1", "SW1")       # 100nF per LTC7820 7820fc.pdf p. 1

    # Gate slew-rate control networks for Q1..Q4 (R_G_ON=4.7R // [R_G_OFF=2.2R + 1.0A fast turn-off Schottky 1N5819WS])
    # Unified onto 1N5819WS (C191023, 1.0 A cont / 9 A peak, same SOD-323 as D5..D7) to handle CRSM034N06L2's 0.32 A turn-off pulse!
    gate_triplets = [
        ("R19", "R20", "D8",  "SC_G1", "GATE_Q1", "GOFF_Q1"),
        ("R21", "R22", "D9",  "SC_G2", "GATE_Q2", "GOFF_Q2"),
        ("R23", "R24", "D10", "SC_G3", "GATE_Q3", "GOFF_Q3"),
        ("R25", "R26", "D11", "SC_G4", "GATE_Q4", "GOFF_Q4"),
    ]
    for ron, roff, dref, drv_net, g_net, off_net in gate_triplets:
        add_res_0603(b, ron,  "4R7", drv_net, g_net)
        add_res_0603(b, roff, "2R2", g_net,   off_net)
        b.part(
            dref, "1N5819WS", "1N5819WS", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": drv_net, "A": off_net},
            code="C191023", height_mm=1.0,
            abs_max_v={"1": {"min": -5.0, "max": 86.0}, "2": {"min": -5.0, "max": 86.0}},
            model={
                "kind": "diode", "is_a": 2.0e-6, "n": 1.05, "rs": 0.45, "bv": 40.0, "i_max_a": 1.0, "p_max_w": 1.0,
                "pins": {"a": "2", "k": "1"},
                "src": "1N5819WS (LCSC C191023) SOD-323: 40V, 1.0A cont / 9A IFSM fast gate turn-off Schottky",
            },
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 500.0, "margin_c": 20.0, "src": "1N5819WS SOD-323: TJmax 125 C"},
        )

    # 4x Logic-Level 60V Switching Power MOSFETs (CRMICRO CRSM034N06L2 C467174: 60V, 2.8 mOhm @ 10V, 80A, 22,996 stk!)
    # 4x FETs @ 202 kHz draws ~22 mA from LTC7820 INTVCC (well below 50 mA min capability — zero f_sw reduction needed!)
    for qref, dnet, gnet, snet in [
        ("Q1", "VIN_SC",  "GATE_Q1", "SW1"),
        ("Q2", "SW1",     "GATE_Q2", "VLOW_SC"),
        ("Q3", "VLOW_SC", "GATE_Q3", "SW3"),
        ("Q4", "SW3",     "GATE_Q4", "GND"),
    ]:
        b.part(
            qref, "CRSM034N06L2", "CRSM034N06L2", "Package_TO_SOT_SMD:TDSON-8-1",
            [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"),
             ("4", "G", "input"), ("5", "D", "passive")],
            {"1": snet, "2": snet, "3": snet, "4": gnet, "5": dnet},
            code="C467174", height_mm=1.1,
            abs_max_v={
                "5": {"min": -5.0, "max": 60.0}, "4": {"min": -5.0, "max": 60.0},
                "1": {"min": -5.0, "max": 60.0}, "2": {"min": -5.0, "max": 60.0}, "3": {"min": -5.0, "max": 60.0},
            },
            model={
                "kind": "mosfet", "type": "nmos", "vth": 1.7, "kp": 210.0, "lambda": 0.008,
                "rds_on": 0.0038, "vgs_rds_on": 4.5, "cgs": 3.22e-9, "cgd": 0.16e-9,
                "i_max_a": 80.0, "p_max_w": 79.1, "vds_max_v": 60.0, "vgs_max_v": 20.0,
                "pins": {"d": "5", "g": "4", "s": "1"},
                "src": "CRMICRO CRSM034N06L2 (LCSC C467174): 60V logic-level, 2.8 mOhm @10V / 3.8 mOhm @4.5V, 80A, Qg=54.2 nC",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 45.0, "rth_jc_k_per_w": 1.6, "pad_mm2": 22.0, "margin_c": 25.0,
                "src": "CRMICRO CRSM034N06L2 DFN5x6: -55..+150 C, Pmax 79.1 W",
            },
        )

    # Flying Capacitor Bank (12x Samsung CL32B106KBJNNNE C138687 10 uF 50V X7R 1210 = 120 uF nom / 92.4 uF eff)
    for idx in range(23, 35):   # C23 .. C34
        add_cap(b, f"C{idx}", "10u_50v_1210", "SW1", "SW3")

    # Core Output Ceramic Reservoir inside shield can (6x 10 uF 50V X7R 1210 = 60 uF nom / 46.2 uF eff)
    for idx in range(35, 41):   # C35 .. C40
        add_cap(b, f"C{idx}", "10u_50v_1210", "VLOW_SC", "GND")

    # Dual Parallel Exit Bulkhead 3-Terminal Feedthroughs (FL2 // FL3 = 20 A combined, TDK YFF31AH2A104MT0Y0N C433069!)
    for flref in ("FL2", "FL3"):
        b.part(
            flref, "100nF 10A FT", "YFF31AH2A104MT0Y0N", fp_nfm,
            [("1", "IN", "passive"), ("2", "GND", "passive"), ("3", "OUT", "passive")],
            {"1": "VLOW_SC", "2": "GND", "3": "V14_SC_EXT"},
            code="C433069", height_mm=1.3, series=True,
            abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}, "3": {"min": -100.0, "max": 100.0}},
            model={
                "kind": "connector", "i_rated_a": 10.0, "r_contact": 0.0015, "pairs": [["1", "3"]],
                "src": "TDK YFF31AH2A104MT0Y0N (LCSC C433069): 10 A each (2x parallel = 20 A exit bulkhead), 100 V, 100 nF, 125 C",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 120.0, "margin_c": 20.0,
                "src": "TDK YFF31AH2A104MT0Y0N: -55..+125 C operating",
            },
        )

    # Single-Point RF & Static Bleed Bond between internal GND plane and isolated CHASSIS_RF ring
    add_cap(b, "C41", "10n_100v_1206", "GND", "CHASSIS_RF")
    b.part(
        "R27", "1M 200V", "1206W4F1004T5E", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "GND", "2": "CHASSIS_RF"},
        code="C17927", height_mm=0.65,
        abs_max_v={"1": {"min": -200.0, "max": 200.0}, "2": {"min": -200.0, "max": 200.0}},
        model={
            "kind": "R", "r": 1.0e6, "p_rated_w": 0.25, "tempco_ppm": 100.0, "tol": 0.01,
            "src": "UNI-ROYAL 1206W4F1004T5E (LCSC C17927): 1 MOhm 1% 250 mW 200 V ESD bleed",
        },
        thermal={"tj_max_c": 155.0, "rth_ja_k_per_w": 200.0, "margin_c": 20.0, "src": "UNI-ROYAL 1206W4F: -55..+155 C"},
    )

    # Bench Status LEDs (Green 14V Output Good, Red LTC7820 /FAULT) outside shield top edge
    add_res_0603(b, "R28", "10k", "V14_EFUSE", "LED_PG_A")
    b.part(
        "D12", "LED GRN 14V", "KT-0603G", "LED_SMD:LED_0603_1608Metric",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "GND", "A": "LED_PG_A"},
        code="C12624", height_mm=0.8,
        model={
            "kind": "led", "vf_v": 2.9, "if_a": 0.005, "n": 2.0, "rs": 8.0, "i_max_a": 0.020,
            "color": "green", "pins": {"a": "2", "k": "1"},
            "src": "KENTO KT-0603G (LCSC C12624): green status LED (~1.1 mA @ 14V via 10k)",
        },
    )
    add_res_0603(b, "R29", "1k", "SC_INTVCC", "LED_FLT_A")
    b.part(
        "D13", "LED RED FLT", "KT-0603R", "LED_SMD:LED_0603_1608Metric",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "SC_FAULT", "A": "LED_FLT_A"},
        code="C2286", height_mm=0.8,
        model={
            "kind": "led", "vf_v": 2.0, "if_a": 0.005, "n": 2.0, "rs": 8.0, "i_max_a": 0.020,
            "color": "red", "pins": {"a": "2", "k": "1"},
            "src": "KENTO KT-0603R (LCSC C2286): red fault indicator (~3.6 mA when /FAULT pulls low)",
        },
    )

    # =================================================================================================================
    #  STAGE 4: 14V Output Auto-Retry eFuse (TPS259827ONRGER) & Bidirectional Output EMI Filter
    # =================================================================================================================
    # TI TPS259827ONRGER (No-OVLO, 2.7 mOhm, 12.36 A auto-retry, Dual-EPAD RGE0024M: Pad 25=IN, Pad 26=GND!)
    b.part(
        "U3", "TPS259827O", "TPS259827ONRGER", fp_rge,
        [
            ("1",  "IN1",       "power_in"),   ("2",  "IN2",       "power_in"),
            ("3",  "IN3",       "power_in"),   ("4",  "GND1",      "power_in"),
            ("5",  "GND2",      "power_in"),   ("6",  "EN_UVLO",   "input"),
            ("7",  "ITIMER",    "passive"),    ("8",  "ILIM",      "passive"),
            ("9",  "IMON",      "output"),     ("10", "RETRY_DLY", "passive"),
            ("11", "NRETRY",    "input"),      ("12", "LDSTRT",    "input"),
            ("13", "PG",        "open_collector"), ("14", "GND3",  "power_in"),
            ("15", "DVDT",      "passive"),    ("16", "IN4",       "power_in"),
            ("17", "OUT1",      "power_out"),  ("18", "OUT2",      "passive"),
            ("19", "OUT3",      "passive"),    ("20", "OUT4",      "passive"),
            ("21", "OUT5",      "passive"),    ("22", "OUT6",      "passive"),
            ("23", "OUT7",      "passive"),    ("24", "OUT8",      "passive"),
            ("25", "EPAD_IN",   "power_in"),   ("26", "EPAD_GND",  "power_in"),
        ],
        {
            "1": "V14_SC_EXT", "2": "V14_SC_EXT", "3": "V14_SC_EXT", "16": "V14_SC_EXT", "25": "V14_SC_EXT",
            "4": "GND", "5": "GND", "14": "GND", "26": "GND", "11": "GND", "12": "GND",
            "6": "SC_FAULT", "7": "EF_ITIMER", "8": "EF_ILIM", "9": "EF_IMON",
            "10": "EF_RETRY", "13": "EF_PG", "15": "EF_DVDT",
            "17": "V14_EFUSE", "18": "V14_EFUSE", "19": "V14_EFUSE", "20": "V14_EFUSE",
            "21": "V14_EFUSE", "22": "V14_EFUSE", "23": "V14_EFUSE", "24": "V14_EFUSE",
        },
        code="C2155761", height_mm=1.0,
        abs_max_v={
            **{p: {"min": -0.3, "max": 30.0} for p in ("1", "2", "3", "16", "25",
                                                       "17", "18", "19", "20", "21", "22", "23", "24")},
            "6": {"min": -0.3, "max": 7.0}, "7": {"min": -0.3, "max": 7.0},
            "8": {"min": -0.3, "max": 7.0}, "9": {"min": -0.3, "max": 7.0},
            "10": {"min": -0.3, "max": 7.0}, "11": {"min": -0.3, "max": 7.0},
            "12": {"min": -0.3, "max": 7.0}, "13": {"min": -0.3, "max": 30.0}, "15": {"min": -0.3, "max": 30.0},
        },
        model={
            "kind": "efuse", "i_limit": 12.48, "tol": 0.05, "dvdt_v_per_s": 4600.0,
            "r_on": 0.0027, "uvlo_on": 2.7, "uvlo_off": 2.5, "en_on": 1.2, "en_off": 1.1,
            "v_in_max": 24.0, "retry": "auto", "t_retry_s": 0.160, "t_sd_c": 155.0,
            "t_sd_hyst_c": 15.0, "r_flt_ohm": 25.0,
            "pins": {"in": "1", "out": "17", "flt": "13", "en": "6", "ilim": "8"},
            "src": "TI TPS259827ONRGER SLVSEI3D: 2.7 mOhm, 12.48A, C_DVDT=1nF -> 4.6 V/ms SOA-safe startup into 10A load [C2]",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 36.2, "rth_jc_k_per_w": 3.5, "pad_mm2": 6.2, "c_j_per_k": 0.015, "margin_c": 20.0,
            "src": "TI TPS25982 RGE0024M (SLVSEI3D Fig. 29): TJmax 125 C, RthJA 36.2 K/W, RthJC 3.5 K/W, Cj 15 mJ/K [C2]",
        },
    )

    # TPS259827O configuration & mandatory inductive-load output freewheeling protection (SLVSEI3D p. 34, 42, 44)
    add_res_0603(b, "R30", "118R", "EF_ILIM",  "GND")          # R_ILIM = 118R -> 1460/118 + 0.11 = 12.48 A trip
    add_res_0603(b, "R31", "1k",   "EF_IMON",  "GND")          # IMON sense termination (1.0 V @ 10 A bench probe)
    add_res_0603(b, "R32", "10k",  "V14_EFUSE", "EF_PG")       # PG open-drain pull-up (PG abs max 30V)
    add_cap(b,      "C42", "1n_50v_0603",   "EF_DVDT",   "GND") # 1.0 nF -> 4.6 V/ms SOA-safe ramp into full 10A load
    # TI SLVSEI3D p.24 Eq.(6)-(7) & Table 7-1 Note 2: C_ITIMER < t_GHI/53000 (39.4 nF min @ 18V crank / 77.9 nF @ 14V).
    # 10 nF gives t_ITIMER = 10nF*0.98V/2.1uA = 4.67 ms (>> 100 us min) and 3.94x worst-case margin against false short-to-GND trip.
    add_cap(b,      "C43", "10n_50v_0603",  "EF_ITIMER", "GND") # 10 nF transient overload blanking timer (SLVSEI3D safe)
    add_cap(b,      "C44", "100n_50v_0603", "EF_RETRY",  "GND") # ~160 ms auto-retry cooldown
    # Mandatory output Schottky freewheeling diode & local ceramic at U3 OUT (absorbs L4 flyback on hard short trip!)
    b.part(
        "D14", "SS34 40V 3A", "SS34", "Diode_SMD:D_SMA",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "V14_EFUSE", "A": "GND"},
        code="C8678", height_mm=2.3,
        abs_max_v={"1": {"min": -40.0, "max": 40.0}, "2": {"min": -40.0, "max": 40.0}},
        model={
            "kind": "diode", "is_a": 1.0e-5, "n": 1.08, "rs": 0.08, "bv": 40.0, "i_max_a": 3.0, "p_max_w": 3.0,
            "pins": {"a": "2", "k": "1"},
            "src": "SS34 (LCSC C8678) SMA 40V 3A Schottky: TPS25982 SLVSEI3D p. 42/44 inductive output kickback clamp",
        },
        thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 75.0, "margin_c": 20.0, "src": "SS34 SMA: TJmax 125 C"},
    )
    add_cap(b, "C54", "10u_50v_1210", "V14_EFUSE", "GND")      # Local U3 OUT ceramic snubber ahead of L4

    # Output DM Filter Inductor (cjiang FEXU1050S1R0MBS C49232951: 1.0 uH, 28 A Irms / 34 A Isat, 1.5 mOhm, 5.0 mm H, native JLCPCB 3D!)
    b.part(
        "L4", "1.0uH 28A", "FEXU1050S1R0MBS", "Inductor_SMD:L_Coilcraft_XAL1010-XXX",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "V14_EFUSE", "2": "V14_DM"},
        code="C49232951", height_mm=5.0, series=True,
        abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
        model={
            "kind": "L", "l": 1.0e-6, "dcr": 0.00150, "i_sat": 34.0, "l_sat_frac": 0.7, "tc_max_c": 125.0,
            "src": "cjiang FEXU1050S1R0MBS (LCSC C49232951, 51 stk): 1.0 uH, 1.50 mOhm max, 28 A Irms / 34 A Isat",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 24.0, "margin_c": 25.0,
            "src": "cjiang FEXU1050S molded alloy inductor (11.5x10.3x5.0 mm): -40..+125 C",
        },
    )
    for cref in ("C45", "C46"):
        b.part(
            cref, "100uF 50V", "HBW101M1HTR-1010", "Capacitor_SMD:CP_Elec_10x10.5",
            [("1", "+", "passive"), ("2", "-", "passive")], {"+": "V14_DM", "-": "DAMP_OUT_MID"},
            code="C2902973", height_mm=10.0,
            abs_max_v={"1": {"min": -50.0, "max": 50.0}, "2": {"min": -50.0, "max": 50.0}},
            model={
                "kind": "C", "c": 100.0e-6, "v_rated": 50.0, "dielectric": "electrolytic",
                "esr": 0.028, "esl": 3.0e-9, "tol": 0.20, "tc_max_c": 125.0,
                "src": "Lelon HBW101M1HTR-1010 (LCSC C2902973): 100 uF 50V -55..+125 C hybrid polymer, 28 mOhm ESR",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 40.0, "margin_c": 20.0,
                "src": "Lelon HBW 10x10 hybrid polymer: -55..+125 C (4,000 h @ 125 C)",
            },
        )
    b.part(
        "R33", "0.18R 1W", "SR73W3ATTER180F", "Resistor_SMD:R_2512_6332Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "DAMP_OUT_MID", "2": "GND"},
        code="C186678", height_mm=0.7,
        abs_max_v={"1": {"min": -50.0, "max": 50.0}, "2": {"min": -50.0, "max": 50.0}},
        model={
            "kind": "R", "r": 0.18, "p_rated_w": 1.0, "tempco_ppm": 100.0, "tol": 0.01,
            "src": "KOA Speer SR73W3ATTER180F (LCSC C186678, JLCPCB in-stock): 0.18 Ohm +-1%, 1 W Output Middlebrook damper",
        },
        thermal={
            "tj_max_c": 155.0, "rth_ja_k_per_w": 65.0, "margin_c": 25.0,
            "src": "KOA Speer SR73W3A 2512: -55..+155 C",
        },
    )

    # Load-side fast di/dt ground-bounce reservoir (4x 10 uF 50V 1210 + 2x 10 nF 100V C0G 1206)
    for idx in range(47, 51):   # C47 .. C50
        add_cap(b, f"C{idx}", "10u_50v_1210", "V14_DM", "GND")
    add_cap(b, "C51", "10n_100v_1206", "V14_DM", "GND")
    add_cap(b, "C52", "10n_100v_1206", "V14_DM", "GND")

    # Stage 4B & 4C: Dual Cascaded Output SMD AEC-Q200 NiZn CM Chokes (TDK ACM12V-351-2PL-TL00, C24009256:
    # 350 Ohm @ 100 MHz, 2.7 uH ref, 16 A, 2.9 mOhm max, 80 V, 6.0 mm tall; L5 puts GND on 1-4 & V14_DM on 2-3
    # so L4.2->L5.2 & L5.3->L6.1 flow on unbroken zero-via 2 oz F.Cu while RTN_14_CM2 uses unobstructed 2 oz B.Cu!)
    b.part(
        "L5", "350R 16A CM", "ACM12V-351-2PL-TL00", fp_acm12v,
        [("1", "IN1", "passive"), ("4", "OUT1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive")],
        {"1": "GND", "4": "RTN_14_CM2", "2": "V14_DM", "3": "V14_CM2"},
        code="C24009256", height_mm=6.0, series=True,
        abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 2.7e-6, "k": 0.985, "dcr": 0.0029, "r_core": 700.0,
            "c_w": 0.50e-12, "c_inter": 2.2e-12, "i_rated": 16.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "TDK ACM12V-351-2PL-TL00 (LCSC C24009256, 2,769 stk): 2.7 uH ref, 350R @ 100MHz, 16A, 2.9 mOhm, 80V AEC-Q200",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 30.0, "margin_c": 20.0,
            "src": "TDK ACM12V-351-2PL-TL00: -40..+125 C operating",
        },
    )

    # Stage 4C: Outer Output SMD AEC-Q200 NiZn CM Choke (TDK ACM12V-351-2PL-TL00: 16A, 350R @ 100MHz, 6.0 mm tall!)
    b.part(
        "L6", "350R 16A CM", "ACM12V-351-2PL-TL00", fp_acm12v,
        [("1", "IN1", "passive"), ("4", "OUT1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive")],
        {"1": "V14_CM2", "4": "V14_OUT", "2": "RTN_14_CM2", "3": "RTN_14V"},
        code="C24009256", height_mm=6.0, series=True,
        abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 2.7e-6, "k": 0.985, "dcr": 0.0029, "r_core": 700.0,
            "c_w": 0.50e-12, "c_inter": 2.2e-12, "i_rated": 16.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "TDK ACM12V-351-2PL-TL00 (LCSC C24009256, 2,769 stk): 2.7 uH ref, 350R @ 100MHz, 16A, 2.9 mOhm, 80V AEC-Q200",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 30.0, "margin_c": 20.0,
            "src": "TDK ACM12V-351-2PL-TL00: -40..+125 C operating",
        },
    )

    # =================================================================================================================
    #  STAGE 5: 14V Output TVS & Outer Output Y-Caps (J3/J4 declared above)
    # =================================================================================================================
    b.part(
        "D2", "SMDJ17A", "SMDJ17A", "Diode_SMD:D_SMC",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "V14_OUT", "A": "RTN_14V"},
        code="C310108", height_mm=2.62,
        tvs={"vrwm": 17.0, "vbr_min": 18.9, "vc_max": 27.6},
        model={
            "kind": "tvs", "vrwm": 17.0, "vbr_min": 18.9, "vc_max": 27.6, "ipp": 108.7,
            "p_max_w": 3000.0, "bidirectional": False, "pins": {"a": "2", "k": "1"},
            "src": "Littelfuse SMDJ17A datasheet: VRWM 17.0V, VBR 18.9V min, VC 27.6V < 30V TPS25982 [C6]",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 50.0, "margin_c": 20.0,
            "src": "Littelfuse SMDJ SMC thermal spec: TJmax 150 C",
        },
    )
    add_cap(b, "CY5",  "2n2_500v_1206",  "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY6",  "2n2_500v_1206",  "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY7",  "1n_500v_1206",   "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY8",  "1n_500v_1206",   "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY13", "100p_100v_0603", "V14_OUT", "CHASSIS_RF")  # UHF / ILS GS / ADS-B 978 MHz shunt
    add_cap(b, "CY14", "22p_100v_0603",  "V14_OUT", "CHASSIS_RF")  # ADS-B 1090 / GPS L1 1575 / 2.4G shunt
    add_cap(b, "CY15", "100p_100v_0603", "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY16", "22p_100v_0603",  "RTN_14V", "CHASSIS_RF")

    # =================================================================================================================
    #  Interactive Nihil Sandbox Test Loads & External Sources (#80 Mandate: live knobs, load toggles & thermal view!)
    # =================================================================================================================
    # Passive 0V-EMF steady avionics bus load (usb_source with v_oc=0 -> pure passive programmable resistance r_src:
    # 1.40 Ohm = 10 A nominal, 2.80 Ohm = 5 A cruise, unplugged = 0 A no-load; never backfeeds or pulls rail negative!)
    b.external_source(
        "LOAD_STEADY", "usb_source", net="V14_OUT", gnd="RTN_14V",
        v_oc=0.0, r_src=1.40, r_cable=0.0, l_cable_uh=0.0, plugged=1,
        src="Off-board programmable steady 14V avionics bus load (1.40 Ohm = 10 A @ 14 V, live slider in Sandbox)",
    )
    # Fast switchable +5 A VHF/ADS-B TX pulse step load in parallel across output studs (2.80 Ohm @ 14 V = +5 A step)
    b.external_source(
        "LOAD_TX_STEP", "dc_source", net="V14_OUT", gnd="RTN_14V", v=0.0, r_src=2.80, plugged=0,
        src="Off-board switchable +5 A fast avionics TX pulse step load (2.80 Ohm parallel across J3/J4)",
    )

    # External 28V aircraft bus source (V28_IN vs RTN_28V) and IC internal floating bias regulators
    b.external_source(
        "BUS_28V", "dc_source", net="V28_IN", gnd="RTN_28V", v=28.0, r_src=0.02, plugged=1,
        src="Experimental aircraft 28V nominal alternator bus (20 mOhm harness + battery source R)",
    )
    b.external_source(
        "U1_CP", "dc_source", net="LT4363_GATE", gnd="VIN_CLAMP", v=10.5, r_src=500.0, plugged=1,
        src="LT4363HMS-2 internal floating gate charge pump (delta V_GATE = 10.5 V typ above OUT)",
    )
    b.external_source(
        "U2_INTVCC_REG", "dc_source", net="SC_INTVCC", gnd="GND", v=5.6, r_src=2.0, plugged=1,
        src="LTC7820 internal 5.6 V INTVCC linear regulator (7820fc.pdf Table, 150 mA limit)",
    )

    # =================================================================================================================
    #  TVS-02 Protection Coordination & STRESS-04 Rail Window Declarations
    # =================================================================================================================
    b.net_limits("V28_IN",     operating_max=32.2, basis="DO-160G Sec 16 Cat B continuous abnormal OV 32.2V")
    b.net_limits("VIN_CLAMP",  operating_max=32.2, worst=33.8, basis="LT4363HMS-2 active clamp 1.275*(1+255k/10k)=33.79V")
    b.net_limits("VIN_DM",     operating_max=32.2, worst=33.8, basis="Downstream of LT4363 33.79V active surge clamp")
    b.net_limits("VIN_SC_PRE", operating_max=32.2, worst=33.8, basis="Downstream of LT4363 33.79V active surge clamp")
    b.net_limits("VIN_SC",     operating_max=32.2, worst=33.8, basis="Downstream of LT4363 33.79V active surge clamp")
    b.net_limits("SC_VCC",     operating_max=32.2, worst=33.8, basis="10R RC-filtered from VIN_SC (33.8V max)")
    b.net_limits("SURGE_FB",   worst=33.8 * 10.0 / 265.0, basis="R3/R4 255k:10k divider of 33.8V clamped bus (1.28V)")
    b.net_limits("SURGE_UV",   worst=53.3 * 10.0 / 120.0, basis="R5/R6 110k:10k divider of 53.3V D1 clamp (4.44V)")
    b.net_limits("SC_RUN",     worst=33.8 * 10.0 / 120.0, basis="R13/R14 110k:10k divider of 33.8V VIN_SC (2.82V < 6V)")
    b.net_limits("SC_FAULT",   worst=5.9 * 39.2 / 49.2,   basis="R17/R18 10k:39.2k divider of 5.9V SC_INTVCC (4.70V < 6.0V TPS25982 EN)")
    b.net_limits("SC_INTVCC",  operating_max=5.9, worst=5.9, basis="LTC7820 internal 5.6V LDO (5.9V max)")
    b.net_limits("V14_OUT",    operating_max=16.63, min=8.0, max=17.0, settle_s=0.004,
                 basis="2:1 LTC7820 output across 18V crank (8.7V) to 28.8V cruise (14.1V) and 33.8V clamp (16.6V) after 3.0 ms U3 soft-start")
    b.net_limits("VLOW_SC",    operating_max=16.9, worst=27.6, basis="Clamped by SMDJ17A 27.6V < 45V LTC7820 VLOW")
    b.net_limits("V14_SC_EXT", operating_max=16.9, worst=27.6, basis="Clamped by SMDJ17A 27.6V < 30V TPS25982 IN")
    b.net_limits("V14_EFUSE",  operating_max=16.9, worst=27.6, basis="Clamped by SMDJ17A 27.6V < 30V TPS25982 OUT")
    b.net_limits("V14_DM",     operating_max=16.9, worst=27.6, basis="Clamped by SMDJ17A 27.6V")
    b.net_limits("V14_CM2",    operating_max=16.9, worst=27.6, basis="Clamped by SMDJ17A 27.6V")

    # Scenarios directory & interactive Nihil Sandbox UI controls (sliders, toggles, live scopes & IR thermal!)
    b.scenario_dir(os.path.join(HERE, "scenarios"))
    b.sim_param("BUS_28V.v", label="Aircraft 28V Bus Voltage", min=18.0, max=32.0, step=0.5, unit="V", default=28.0,
                group="INPUT", probes=["V28_IN", "VIN_SC", "V14_OUT"])
    b.sim_param("BUS_28V.plugged", label="Aircraft Master Bus Power", kind="toggle", default=1.0,
                group="INPUT", probes=["V28_IN", "V14_OUT"])
    b.sim_param("LOAD_STEADY.r_src", label="Avionics Steady Load (1.4R=10A, 2.8R=5A)", min=1.4, max=50.0, step=0.2,
                unit="ohm", default=1.4, group="LOAD", probes=["V14_OUT", "LOAD_STEADY.I"])
    b.sim_param("LOAD_STEADY.plugged", label="Steady Avionics Bus Load ON", kind="toggle", default=1.0,
                group="LOAD", probes=["V14_OUT", "LOAD_STEADY.I"])
    b.sim_param("LOAD_TX_STEP.plugged", label="Fast +5A VHF/ADS-B TX Pulse Step", kind="toggle", default=0.0,
                group="LOAD", probes=["V14_OUT", "LOAD_TX_STEP.I"])
    b.sim_param("env.ambient_c", label="Avionics Bay Ambient Temp", min=25.0, max=70.0, step=1.0, unit="degC",
                default=25.0, group="ENVIRONMENT")
    b.sim_ui(
        groups=["INPUT", "LOAD", "ENVIRONMENT", "EMI_IN", "CORE", "EMI_OUT", "OUTPUT"],
        probes=["V28_IN", "VLOW_SC", "V14_OUT", "LOAD_STEADY.I"],
    )

    # =================================================================================================================
    #  Board Outline & Silkscreen Identification (ultra-compact 118 x 56 mm, -48.1% area, max magnetic H = 10.2 mm!)
    # =================================================================================================================
    b.outline([(0.0, 0.0), (BOARD_W, 0.0), (BOARD_W, BOARD_H), (0.0, BOARD_H)])
    b.silk_text("EMF-VOLT 28V-14V 10A LTC7820 REV B2", 59.0, 2.5, h=1.0)
    b.silk_text("28V+",  10.2,  8.7, h=0.8)
    b.silk_text("28V-",  10.2, 47.3, h=0.8)
    b.silk_text("14V+", 107.8,  8.7, h=0.8)
    b.silk_text("14V-", 107.8, 47.3, h=0.8)

    # =================================================================================================================
    #  Hand Placement (ultra-compact 118 x 56 mm 5-stage SMD EMI flow, double-sided quiet control SMT, zero overlaps)
    # =================================================================================================================
    # ---- Mounting holes (CHASSIS_RF, 5.0 mm inset from every edge, 3.2 mm drill free-fits US #4-40)
    for href, hx, hy in MOUNT_HOLES:
        b.place(href, hx, hy, 0)

    # ---- STAGE 1: Opposing -X #6-32 studs (Keystone 8199 rot=90 -> X=[2.56..10.44], 24 mm Y pitch), 5 kW TVS D1, quad Y-caps
    b.place("J1",    6.5, 16.0, 90)          # 28V_IN Keystone 8199 #6-32 30A terminal (6x 1.93 mm THT pins)
    b.place("D1",    6.5, 28.0, 90)          # 5.0SMDJ33CA vertical right between J1 & J2
    b.place("J2",    6.5, 40.0, 90)          # 28V_RTN Keystone 8199 #6-32 30A terminal (24.0 mm Y pitch from J1)
    b.place("CY1",  11.4,  3.5, 0)           # Outer input Y-cap 2.2 nF 500V -> CHASSIS_RF near H1
    b.place("CY3",  11.4,  6.7, 0)           # Outer input Y-cap 1.0 nF 500V -> CHASSIS_RF near H1
    b.place("CY2",  11.4, 49.3, 0)           # Outer input Y-cap 2.2 nF 500V -> CHASSIS_RF near H2
    b.place("CY4",  11.4, 52.5, 0)           # Outer input Y-cap 1.0 nF 500V -> CHASSIS_RF near H2
    b.place("CY9",  11.4,  2.5, 0, "bottom") # UHF / ILS GS / ADS-B 978 MHz 100 pF 100V C0G on B.Cu CHASSIS_RF
    b.place("CY10", 11.4,  5.2, 0, "bottom") # ADS-B 1090 / GPS L1 / 2.4G 22 pF 100V C0G on B.Cu CHASSIS_RF
    b.place("CY11", 11.4, 50.8, 0, "bottom")
    b.place("CY12", 11.4, 53.5, 0, "bottom")

    # ---- STAGE 2 (Top): Staggered dual TDK ACM12V-701 CM chokes L1/L2 (6.0 mm tall, pure RF moat!), Q6->Q5, R2, L3, R9, C6/C7
    b.place("L1",   19.2, 20.6, 0)           # TDK ACM12V-701 8A CM1 (body X=[13.2..25.2], Y=[15.1..26.1], clears J1/divider!)
    b.place("L2",   22.4, 34.4, 0)           # TDK ACM12V-701 8A CM2 (body X=[16.4..28.4], Y=[28.9..39.9], 2.2 mm below L1!)
    b.place("Q6",   17.8,  8.2, 0)           # FH3210GS TDSON-8 100V Rev-Pol FET (S=V28_CM2 left, D=VIN_B2B right)
    b.place("Q5",   28.8,  8.2, 180)         # IPB020N10N5LF D2PAK Linear Surge Pass FET (D=VIN_B2B left, S=VIN_SNS_IN right)
    b.place("R2",   33.5, 18.0, 270)         # RALEC LR2512 6 mOhm 2W sense (rot=270: pin 1 TOP->Q5.3, pin 2 BOT->L3.1!)
    b.place("L3",   35.0, 28.0, 0)           # YJYCOIN YSPIT0770A-6R8M 6.8 uH Input DM inductor (X=[30.9..39.1])
    b.place("R9",   33.5, 37.5, 90)          # 2512 0.39 Ohm Input Middlebrook damping resistor
    b.place("C6",   20.4, 48.0, 0)           # Lelon HBW 33 uF 63V 125C hybrid polymer cap 1 (X=[14.25..26.55])
    b.place("C7",   33.3, 48.0, 0)           # Lelon HBW 33 uF 63V 125C hybrid polymer cap 2 (X=[27.15..39.45])

    # ---- STAGE 2 (Bottom B.Cu): 4x C_IN_PRE + 2x C_VHF strictly on clean side of L2 (X=32.5 -> pin 1 @ 31.03, clear of L2!)
    b.place("C55",  32.5, 21.6, 0, "bottom") # 4x 4.7 uF 100V post-CM2 bypass (strictly over clean GND plane X>=26.8!)
    b.place("C1",   32.5, 24.8, 0, "bottom")
    b.place("C2",   32.5, 28.0, 0, "bottom")
    b.place("C56",  32.5, 31.2, 0, "bottom")
    b.place("C3",   32.5, 36.2, 0, "bottom") # 2x 10 nF 100V C0G VHF bypass (strictly clean side right of L2.3/L2.4!)
    b.place("C4",   32.5, 38.8, 0, "bottom")
    b.place("R36",  37.0, 17.8, 0, "bottom") # 10R Q6 gate stopper (clear of VIN_SNS_IN vias & C55 courtyard!)
    b.place("R35",  37.0, 20.6, 0, "bottom") # 10R Q5 gate stopper (4363fb Fig. 6 R3)
    b.place("U1",   25.0, 45.8, 0, "bottom") # LT4363HMS-2 MSOP-12 surge stopper controller
    b.place("Q7",   31.5, 42.5, 0, "bottom") # MMBT5551LT1G 160V NPN reverse-polarity gate clamp
    b.place("D3",   36.2, 41.2, 0, "bottom") # BAS16HT1G Vbe clamp diode
    b.place("D4",   36.2, 44.0, 0, "bottom") # BAS16HT1G zero-standby blocking diode
    b.place("R37",  35.5, 47.2, 0, "bottom") # 10k 1206 reverse-polarity base pull-down
    b.place("R1",   35.5, 50.4, 0, "bottom") # 1M 1206 200V reverse-polarity gate isolation
    b.place("R3",   17.0, 41.2, 0, "bottom") # 255k FB upper divider
    b.place("R4",   17.0, 43.6, 0, "bottom") # 10k FB lower divider
    b.place("R5",   17.0, 46.0, 0, "bottom") # 110k UV upper divider
    b.place("R6",   17.0, 48.4, 0, "bottom") # 10k UV lower divider
    b.place("R7",   17.0, 50.8, 0, "bottom") # 100k SHDN pull-up
    b.place("R8",   25.0, 50.8, 0, "bottom") # 100k FLT pull-up
    b.place("C5",   29.8, 50.8, 0, "bottom") # 220 nF C_TMR SOA-safe surge timer

    # ---- STAGE 3: Shielded LTC7820 Core inside compact Laird BMI-S-206-F (center 59.0, 28.0; inner X=[41.43..76.57], Y=[12.02..43.98])
    b.place("SH1", SHIELD_CX, SHIELD_CY, 0)  # Laird BMI-S-206-F 36.83 x 33.68 x 5.08 mm 2-piece Faraday frame

    # Top-side power core inside Faraday shield: clean left-to-right high-current flow with wide solid pours!
    b.place("FL1",  44.3, 14.2, 0)           # NFM31KC 10A entry feedthrough cap
    b.place("R10",  45.1, 20.3, 270)         # WSL2512 3 mOhm OCP sense (X=45.1 clears FL1.1 5x1.10/0.80mm via column!)
    b.place("C8",   43.7, 26.8, 90)          # 4x 4.7 uF 100V core VIN_SC local bypass along left shield wall
    b.place("C9",   43.7, 31.8, 90)
    b.place("C10",  43.7, 36.8, 90)
    b.place("C11",  43.7, 41.5, 90)
    b.place("U2",   50.3, 28.0, 0)           # LTC7820IUFD QFN-28 4x5mm controller
    # C14/C15 nudged +0.8 mm down to widen the 2 oz VIN_SC F.Cu bridge above C14.2 to 1.97 mm (CUR-02 < 9 C!)
    b.place("C14",  50.3, 15.6, 0)           # 2x 2.2 uF + 2x 4.7 uF 100V VIN_SC caps above/below U2
    b.place("C15",  50.3, 19.3, 0)
    b.place("C12",  50.3, 37.5, 0)
    b.place("C13",  50.3, 41.2, 0)

    # 4x Switching MOSFETs Q1..Q4 stacked in exact 2:1 electrical order (Y+0.6 mm widens VIN_SC top bridge >= 1.75 mm!)
    b.place("Q1",   56.8, 16.6, 0)           # Top HS FET: VIN_SC -> SW1
    b.place("Q2",   56.8, 24.1, 0)           # Upper Mid FET: SW1 -> VLOW_SC
    b.place("Q3",   56.8, 31.6, 0)           # Lower Mid FET: VLOW_SC -> SW3
    b.place("Q4",   56.8, 39.1, 0)           # Bottom LS FET: SW3 -> GND

    # 12x Flying MLCCs C23..C34 in two parallel vertical columns with alternating 90/270 deg rows so adjacent
    # rows pair identically (SW1-SW1 and SW3-SW3) into solid 3.5 mm 2 oz F.Cu bus bars fed by split In2.Cu columns!
    for i, cy in enumerate((15.0, 20.1, 25.2, 30.3, 35.4, 40.5)):
        crot = 90 if (i % 2 == 0) else 270
        b.place(f"C{23 + i}", 63.1, cy, crot)  # Col A: 6x 10 uF 50V 1210 (SW1 <-> SW3)
        b.place(f"C{29 + i}", 66.9, cy, crot)  # Col B: 6x 10 uF 50V 1210 (SW1 <-> SW3)

    # 6x Core VLOW_SC output ceramics C35..C40 + 2x parallel exit feedthroughs FL2/FL3 along right shield wall
    for i, cy in enumerate((15.0, 20.1, 25.2, 30.3, 35.4, 40.5)):
        b.place(f"C{35 + i}", 70.6, cy, 90)  # 6x 10 uF 50V VLOW_SC <-> GND
    b.place("FL2",  74.3, 21.0, 90)          # Exit feedthrough 1 (10 A, rot=90 -> X=[72.5..76.1])
    b.place("FL3",  74.3, 33.0, 90)          # Exit feedthrough 2 (10 A, parallel = 20 A)

    # Stage 3 quiet control, bootstrap & gate-slew passives on B.Cu (clear of VIN_SC_PRE, Q1.5 vias, C23..C34 VIPs & VLOW_SC!)
    # R34/C53 rot=180 aligns SC_ISNS_N (X=48.72) straight above U2.28 (49.05) — zero crossing of U2.27/U2.25!
    b.place("C53",  49.5, 19.6, 180, "bottom")
    b.place("R34",  49.5, 22.1, 180, "bottom")
    b.place("R12",  43.8, 20.6, 0, "bottom")
    b.place("R11",  43.8, 23.4, 0, "bottom")
    b.place("C16",  43.8, 26.2, 0, "bottom")
    b.place("R13",  43.8, 29.0, 0, "bottom")
    b.place("R14",  43.8, 31.8, 0, "bottom")
    b.place("R16",  43.8, 34.6, 0, "bottom")
    b.place("R17",  43.8, 37.4, 0, "bottom")
    b.place("R18",  43.8, 40.2, 0, "bottom")
    b.place("R38",  49.0, 14.5, 0, "bottom")
    b.place("D5",   49.0, 17.5, 0, "bottom")
    # C20 (SC_BST3 <-> SW3) sits cleanly in open B.Cu bay (60.5, 42.5) directly under SW3 In4.Cu with direct SW3 via!
    b.place("C20",  60.5, 42.5, 0, "bottom")
    b.place("R39",  53.5, 13.5, 0, "bottom")
    b.place("D6",   53.5, 16.3, 0, "bottom")
    b.place("C21",  53.5, 19.1, 0, "bottom")
    # R40/D7/C22 tucked cleanly around Q1.5 vias in the north B.Cu bay (Y<=20.6):
    #   1. Keeps SC_BST2 100% NORTH of VLOW_SC B.Cu (zero diagonal cut across Q3.5 -> FL2/FL3 2 oz bus!)
    #   2. Places C22.2 (SW1) at (58.78, 20.10) directly under SW1 F.Cu + In2.Cu with a direct SW1 via (0 long tracks!)
    b.place("R40",  58.0, 13.5, 0, "bottom")
    b.place("D7",   61.1, 16.5, 90, "bottom")
    b.place("C22",  58.0, 20.1, 0, "bottom")
    b.place("C18",  50.0, 33.5, 0, "bottom")
    b.place("C19",  50.0, 36.5, 0, "bottom")
    b.place("R15",  50.0, 39.2, 0, "bottom")
    b.place("C17",  50.0, 42.0, 0, "bottom")
    # Q1/Q2 gate-slew passives at X=65.0 & X=70.5 (strictly between C23..C34 via-in-pads at X=63.1 / 66.9!)
    b.place("R19",  65.0, 14.5, 0, "bottom")
    b.place("R20",  65.0, 17.5, 0, "bottom")
    b.place("D8",   65.0, 20.5, 0, "bottom")
    b.place("R21",  70.5, 14.5, 0, "bottom")
    b.place("R22",  70.5, 17.5, 0, "bottom")
    b.place("D9",   70.5, 20.5, 0, "bottom")
    b.place("R23",  56.5, 37.8, 0, "bottom")
    b.place("R24",  56.5, 40.6, 0, "bottom")
    b.place("D10",  56.5, 43.4, 0, "bottom")
    b.place("R25",  65.0, 37.8, 0, "bottom")
    b.place("R26",  65.0, 40.6, 0, "bottom")
    b.place("D11",  65.0, 43.4, 0, "bottom")

    # Single-point GND <-> CHASSIS_RF RF/ESD bond directly below shield bottom wall (zero DC ground loop)
    b.place("C41",  54.0, 49.5, 0)           # 10 nF 100V C0G RF tie
    b.place("R27",  64.0, 49.5, 0)           # 1 MOhm 200V static bleed

    # Status LEDs outside shield top edge (directly aligned with slim CAD lid light ports)
    b.place("R28",  48.5,  6.8, 0)
    b.place("D12",  53.0,  6.8, 0)           # Green 14V OK LED (CAD: x=-6.0, y=+21.2)
    b.place("D13",  65.0,  6.8, 0)           # Red LTC7820 /FAULT LED (CAD: x=+6.0, y=+21.2)
    b.place("R29",  69.5,  6.8, 0)

    # ---- STAGE 4: 14V Auto-Retry eFuse (TPS259827O), SS34 clamp, Output DM choke L4 + Damper, Load Reservoir, Dual PLT10HH
    # rot=180 aims U3 OUT pins 17..24 STRAIGHT DOWN into D14 -> C54 -> L4.1 on unbroken 2 oz F.Cu (zero crossing!)
    b.place("U3",   82.5, 14.2, 180)         # TPS259827ONRGER Dual-EPAD VQFN-24 (OUT bottom, IN EPAD via-fed from In4.Cu)
    b.place("D14",  83.0, 20.6, 0)           # SS34 40V 3A output freewheeling Schottky right at U3 OUT
    b.place("C54",  83.0, 25.2, 0)           # 10 uF 50V local ceramic snubber at U3 OUT ahead of L4
    b.place("L4",   84.4, 34.8, 0)           # YJYCOIN YSPIT1010A-1R0M 1.0 uH 40A Output DM inductor (X=[78.45..90.35])
    b.place("C45",  84.8, 48.2, 90)          # Lelon HBW 100 uF 50V 125C hybrid polymer 1 (rot=90 -> X=[79.3..90.3])
    b.place("C46",  96.8, 48.2, 90)          # Lelon HBW 100 uF 50V 125C hybrid polymer 2 (rot=90 -> X=[91.3..102.3])
    # Stage 4 bottom passives directly above U3's rot=180 control pins (leaves B.Cu clear under U3 IN EPAD vias!)
    b.place("R30",  81.5,  5.2, 0, "bottom") # 118R ILIM (12.48 A trip)
    b.place("R31",  81.5,  8.0, 0, "bottom") # 1k IMON termination
    b.place("R32",  81.5, 10.8, 0, "bottom") # 10k PG pull-up
    b.place("C42",  86.0,  5.2, 0, "bottom") # 1.0 nF dV/dt soft-start (4.6 V/ms SOA-safe)
    b.place("C43",  86.0,  8.0, 0, "bottom") # 10 nF ITIMER blanking (SLVSEI3D p.24 safe: 3.94x below 39.4 nF crank max)
    b.place("C44",  86.0, 10.8, 0, "bottom") # 100 nF RETRY_DLY auto-retry
    b.place("R33",  91.0, 47.0, 0, "bottom") # WSL2512 0.18 Ohm Output Middlebrook damping resistor

    # Load-side fast di/dt ground-bounce ceramic reservoir along open Stage 4 top bay (right above L5/L6)
    b.place("C47",  88.5,  5.5, 0)           # 4x 10 uF 50V 1210
    b.place("C48",  88.5,  9.5, 0)
    b.place("C49",  94.5,  5.5, 0)
    b.place("C50",  94.5,  9.5, 0)
    b.place("C51", 100.5,  5.5, 0)           # 2x 10 nF 100V C0G VHF shunt
    b.place("C52", 100.5,  9.0, 0)

    # Staggered dual Output SMD AEC-Q200 NiZn CM Chokes (2x TDK ACM12V-351-2PL-TL00, 16A, 6.0 mm tall, pure RF moat!)
    b.place("L5",   94.0, 21.2, 0)           # TDK ACM12V-351 16A inner CM (body X=[88.0..100.0], Y=[15.7..26.7], clears V14_SC_EXT!)
    b.place("L6",   98.8, 34.4, 0)           # TDK ACM12V-351 16A outer CM (body X=[92.8..104.8], Y=[28.9..39.9], clears J3/J4/divider!)

    # ---- STAGE 5: Quad-decade Output Y-Caps, 3 kW Output TVS D2, and Opposing +X M4 Studs (exact mirror of Stage 1!)
    b.place("CY5",  106.6,  3.5, 0)          # Outer output Y-cap 2.2 nF 500V -> CHASSIS_RF near H3
    b.place("CY7",  106.6,  6.7, 0)          # Outer output Y-cap 1.0 nF 500V -> CHASSIS_RF near H3
    b.place("CY6",  106.6, 49.3, 0)          # Outer output Y-cap 2.2 nF 500V -> CHASSIS_RF near H4
    b.place("CY8",  106.6, 52.5, 0)          # Outer output Y-cap 1.0 nF 500V -> CHASSIS_RF near H4
    b.place("CY13", 106.6,  2.5, 0, "bottom")# UHF / ILS GS / ADS-B 978 MHz 100 pF 100V C0G on B.Cu CHASSIS_RF
    b.place("CY14", 106.6,  5.2, 0, "bottom")# ADS-B 1090 / GPS L1 / 2.4G 22 pF 100V C0G on B.Cu CHASSIS_RF
    b.place("CY15", 106.6, 50.8, 0, "bottom")
    b.place("CY16", 106.6, 53.5, 0, "bottom")
    b.place("D2",   111.5, 28.0, 90)         # SMDJ17A vertical right between J3 & J4
    b.place("J3",   111.5, 16.0, 90)         # 14V_OUT Keystone 8199 #6-32 30A terminal (exact mirror of J1)
    b.place("J4",   111.5, 40.0, 90)         # 14V_RTN Keystone 8199 #6-32 30A terminal (24.0 mm Y pitch from J3)

    # =================================================================================================================
    #  Net Classes (IPC-2221B CUR-01 @ 1.25x & JLCPCB 6L 2 oz outer copper >= 0.17 mm clearance / >= 0.18 mm track!)
    # =================================================================================================================
    b.netclass(
        "PWR_28V", track=2.5, clearance=0.17, via=0.6, drill=0.3, current_a=5.0,
        layers=("F.Cu", "B.Cu"),
        nets=["V28_IN", "RTN_28V", "V28_CM1", "RTN_CM1", "V28_CM2", "VIN_B2B",
              "VIN_SNS_IN", "VIN_CLAMP", "VIN_DM", "VIN_SC_PRE", "VIN_SC"],
    )
    b.netclass(
        "PWR_14V", track=3.5, clearance=0.17, via=0.6, drill=0.3, current_a=10.0,
        layers=("F.Cu", "B.Cu"),
        nets=["VLOW_SC", "V14_SC_EXT", "V14_EFUSE", "V14_DM", "V14_CM2", "RTN_14_CM2", "V14_OUT", "RTN_14V"],
    )
    b.netclass(
        "SW_CORE", track=2.5, clearance=0.17, via=0.6, drill=0.3, current_a=7.1,
        layers=("F.Cu", "B.Cu"),
        nets=["SW1", "SW3"],
    )
    b.netclass("GND_PLANE", track=0.18, clearance=0.17, via=0.6, drill=0.3, nets=["GND"])
    # 0.55 mm clearance keeps generous isolation around CHASSIS_RF while fitting 0603 UHF Y-caps (0.65 mm pad gap)
    b.netclass("CHASSIS",   track=1.0,  clearance=0.55, via=0.7, drill=0.35, nets=["CHASSIS_RF"])
    b.netclass(
        "GATE_DRV", track=0.18, clearance=0.17, via=0.6, drill=0.3, current_a=0.1,
        nets=["SC_G2", "SC_G3", "SC_G4", "GATE_Q2", "GATE_Q3", "GATE_Q4",
              "GOFF_Q2", "GOFF_Q3", "GOFF_Q4",
              "BST1_A", "BST2_A", "BST3_A", "LT4363_GATE", "Q5_GATE", "Q6_GATE", "Q6_G_DRV"],
    )
    # Keep core top-half gate/bootstrap & status signals strictly OFF In2.Cu / In4.Cu so SW1 & SW3 planes stay 100% unbroken!
    b.netclass(
        "CORE_OUTER_SIG", track=0.18, clearance=0.17, via=0.6, drill=0.3, current_a=0.15,
        layers=("F.Cu", "B.Cu"),
        nets=["SC_FAULT", "SC_PGOOD", "SC_BST1", "SC_BST2", "SC_BST3", "SC_G1", "GATE_Q1", "GOFF_Q1"],
    )
    b.netclass(
        "SIGNAL_FINE", track=0.18, clearance=0.17, via=0.6, drill=0.3, current_a=0.15,
        nets=["SC_HYS", "SC_TIMER", "SC_FREQ", "SC_RUN", "SC_INTVCC",
              "SC_VCC", "SC_ISNS_N", "EF_ITIMER", "EF_ILIM", "EF_IMON", "EF_RETRY", "EF_PG", "EF_DVDT",
              "SURGE_FB", "SURGE_UV", "SURGE_SHDN", "SURGE_FLT", "SURGE_TMR", "REV_BASE", "REV_R7_BOT",
              "LED_PG_A", "LED_FLT_A"],
    )

    # =================================================================================================================
    #  Copper Pours (4L Rev B.2): Unbroken L2 (In1.Cu) GND Shield Plane + Split In2.Cu Power + 2 oz F.Cu/B.Cu Assists!
    # =================================================================================================================
    # 1. SOLID UNBROKEN L2 (In1.Cu) GND SHIELD PLANE strictly between L1/L2 (X>=26.8) and L5/L6 (X<=90.4) — ZERO moat bridging!
    b.pour("GND", ("In1.Cu",), outline=[
        (26.8, 1.2), (101.0, 1.2), (101.0, 14.2), (90.4, 14.2), (90.4, 41.0),
        (101.0, 41.0), (101.0, 54.8), (20.0, 54.8), (20.0, 40.8), (26.8, 40.8),
    ], priority=0, clearance=0.25, connect="solid")
    b.pour("GND", ("B.Cu",), outline=[(26.8, 9.5), (90.4, 9.5), (90.4, 46.6), (26.8, 46.6)],
           priority=0, clearance=0.25, connect="solid")

    # 2. ISOLATED CHASSIS_RF ZONES on B.Cu (strictly disjoint from B.Cu GND and Q6 V28_CM2 vias!)
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(1.2, 1.2), (13.0, 1.2), (13.0, 9.0), (1.2, 9.0)],
           priority=2, clearance=0.45, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(104.0, 1.2), (116.8, 1.2), (116.8, 9.0), (104.0, 9.0)],
           priority=2, clearance=0.45, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[
        (1.2, 47.0), (14.0, 47.0), (14.0, 52.5), (50.0, 52.5), (50.0, 47.5),
        (68.0, 47.5), (68.0, 52.5), (104.0, 52.5), (104.0, 47.0), (116.8, 47.0),
        (116.8, 54.8), (1.2, 54.8),
    ], priority=2, clearance=0.45, connect="solid")

    # 3. STAGE 1 & STAGE 2 INPUT 5A HIGH-CURRENT POURS (Keystone 8199 -> TDK ACM12V L1 -> L2 -> Q6 -> Q5 -> R2 -> L3!)
    b.pour("V28_IN",  ("F.Cu", "In2.Cu"), outline=[(1.5, 10.5), (16.2, 10.5), (16.2, 20.0), (1.5, 20.0)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_28V", ("F.Cu", "In2.Cu"), outline=[
        (1.5, 21.4), (16.2, 21.4), (16.2, 25.0), (14.5, 25.0), (14.5, 46.5), (1.5, 46.5),
    ], priority=1, clearance=0.25, connect="solid")
    # Zero-crossing broadside-coupled Z-corridor between L1 & L2 (pure copper-free RF moats under both ACM12V cores!):
    #   - RTN_CM1 (L1.3 -> L2.1): unbroken 2 oz F.Cu (0 vias!)
    #   - V28_CM1 (L1.4 -> L2.2): unbroken 2 oz B.Cu (6+6 x 1.00/0.70 mm vias, 0 obstacles!)
    b.pour("RTN_CM1", ("F.Cu",), outline=[
        (22.3, 21.5), (26.4, 21.5), (26.4, 29.6), (19.3, 29.6), (19.3, 33.5), (15.2, 33.5), (15.2, 25.4), (22.3, 25.4),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("V28_CM1", ("B.Cu",), outline=[
        (22.3, 16.3), (26.4, 16.3), (26.4, 29.6), (19.3, 29.6), (19.3, 38.7), (15.2, 38.7), (15.2, 25.4), (22.3, 25.4),
    ], priority=1, clearance=0.25, connect="solid")
    # V28_CM2: 4L dual In2.Cu (1 oz) + B.Cu (2 oz!) parallel bus past L2.4 GND vias -> ~4 C CUR-02 @ 6.25 A!
    b.pour("V28_CM2", ("F.Cu",), outline=[(14.1, 2.5), (16.3, 2.5), (16.3, 9.4), (14.1, 9.4)],
           priority=1, clearance=0.22, connect="solid")
    b.pour("V28_CM2", ("F.Cu",), outline=[(25.5, 35.3), (29.7, 35.3), (29.7, 39.8), (25.5, 39.8)],
           priority=1, clearance=0.22, connect="solid")
    b.pour("V28_CM2", ("In2.Cu",), outline=[
        (14.1, 2.5), (31.8, 2.5), (31.8, 16.8), (35.0, 16.8), (35.0, 39.8),
        (25.5, 39.8), (25.5, 35.0), (26.8, 35.0), (26.8, 13.5), (16.5, 13.5), (16.5, 9.6), (14.1, 9.6),
    ], priority=1, clearance=0.22, connect="solid")
    b.pour("V28_CM2", ("B.Cu",), outline=[
        (14.1, 2.5), (31.8, 2.5), (31.8, 39.8), (25.5, 39.8), (25.5, 35.3), (26.9, 35.3), (26.9, 15.5), (14.1, 15.5),
    ], priority=2, clearance=0.22, connect="solid")
    # VIN_B2B -> VIN_SNS_IN (F.Cu + In2.Cu parallel!) -> VIN_CLAMP -> VIN_DM -> VIN_SC_PRE: CUR-02 <= 10 C on every leg!
    b.pour("VIN_B2B", ("F.Cu",), outline=[(17.2, 2.5), (32.1, 2.5), (32.1, 13.5), (17.2, 13.5)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_SNS_IN", ("F.Cu",), outline=[
        (32.5, 3.8), (39.3, 3.8), (39.3, 16.8), (31.5, 16.8), (31.5, 14.0), (32.5, 14.0),
    ], priority=1, clearance=0.22, connect="solid")
    b.pour("VIN_SNS_IN", ("In2.Cu",), outline=[(32.4, 4.0), (36.2, 4.0), (36.2, 16.2), (32.4, 16.2)],
           priority=1, clearance=0.22, connect="solid")
    b.pour("VIN_CLAMP", ("F.Cu",), outline=[
        (31.4, 19.6), (35.8, 19.6), (35.8, 23.2), (33.8, 23.2), (33.8, 31.8), (31.4, 31.8),
    ], priority=1, clearance=0.22, connect="solid")
    # VIN_DM enters shield beneath unbroken L2 (In1.Cu) GND plane via parallel In2.Cu + 2 oz B.Cu bridge (~4 C CUR-02!)
    b.pour("VIN_DM", ("F.Cu",), outline=[(36.2, 23.6), (39.3, 23.6), (39.3, 32.5), (36.2, 32.5)],
           priority=1, clearance=0.22, connect="solid")
    b.pour("VIN_DM", ("F.Cu",), outline=[(41.55, 12.1), (43.5, 12.1), (43.5, 19.1), (41.55, 19.1)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("VIN_DM", ("In2.Cu",), outline=[
        (36.6, 12.1), (43.6, 12.1), (43.6, 22.0), (41.4, 22.0), (41.4, 33.5), (35.8, 33.5), (35.8, 17.0), (36.6, 17.0),
    ], priority=1, clearance=0.22, connect="solid")
    b.pour("VIN_DM", ("B.Cu",), outline=[
        (38.6, 12.1), (43.6, 12.1), (43.6, 19.2), (41.4, 19.2), (41.4, 32.5), (36.6, 32.5), (36.6, 23.6), (38.6, 23.6),
    ], priority=2, clearance=0.22, connect="solid")
    # VIN_SC_PRE: unbroken 2.85 mm wide 2 oz F.Cu bus straight from FL1.3 to R10.1 (U2.27 connects via short 0.5 mm track to 49.55,24.60!)
    b.pour("VIN_SC_PRE", ("F.Cu",), outline=[
        (44.8, 12.5), (47.85, 12.5), (47.85, 19.0), (43.8, 19.0), (43.8, 16.2), (44.8, 16.2),
    ], priority=1, clearance=0.20, connect="solid")

    # 4. STAGE 3 SHIELDED LTC7820 CORE 10A SWITCHING POURS (4L fold: 2 oz VIN_SC F.Cu + split-column In2.Cu SW1/SW3 + 2 oz B.Cu VLOW_SC!)
    # Unified VIN_SC 2 oz F.Cu (pour_first -> ZERO slicing traces!) bridges R10.2 -> C15/C14 -> 2.3 mm corridor -> Q1.5 (~8 C!)
    b.pour("VIN_SC", ("F.Cu",), outline=[
        (42.0, 21.3), (45.8, 21.3), (45.8, 19.4), (48.15, 19.4), (48.15, 11.90), (60.4, 11.90), (60.4, 19.1),
        (55.2, 19.1), (55.2, 14.2), (52.5, 14.2), (52.5, 21.0), (50.0, 21.0),
        (50.0, 23.4), (47.8, 23.4), (47.8, 43.5), (42.0, 43.5),
    ], priority=1, clearance=0.18, connect="solid")
    # SW1: Q1.S/Q2.D 2 oz F.Cu + 3x 3.5 mm horizontal 2 oz F.Cu flying-cap bus bars fed by left-column In2.Cu!
    b.pour("SW1", ("F.Cu",), outline=[
        (52.8, 14.6), (54.9, 14.6), (54.9, 19.7), (60.4, 19.7), (60.4, 26.8), (55.2, 26.8), (55.2, 20.4), (52.8, 20.4),
    ], priority=1, clearance=0.20, connect="solid")
    for y0, y1 in ((15.8, 19.3), (26.0, 29.5), (36.2, 39.7)):
        b.pour("SW1", ("F.Cu",), outline=[(61.6, y0), (68.4, y0), (68.4, y1), (61.6, y1)],
               priority=1, clearance=0.20, connect="solid")
    b.pour("SW1", ("In2.Cu",), outline=[
        (52.8, 13.0), (64.6, 13.0), (64.6, 39.7), (61.0, 39.7), (61.0, 27.4),
        (52.8, 27.4), (52.8, 25.8), (50.1, 25.8), (50.1, 23.2), (52.8, 23.2),
    ], priority=1, clearance=0.20, connect="solid")
    # SW3: Q3.S/Q4.D + U2.16 tongue + bottom bar on 2 oz F.Cu + 3x horizontal 2 oz F.Cu bus bars fed by right-column In2.Cu!
    b.pour("SW3", ("F.Cu",), outline=[
        (51.9, 29.08), (54.9, 29.08), (54.9, 34.8), (60.4, 34.8), (60.4, 41.2), (68.4, 41.2),
        (68.4, 42.7), (55.2, 42.7), (55.2, 35.4), (52.3, 35.4), (52.3, 29.42), (51.9, 29.42),
    ], priority=1, clearance=0.17, connect="solid")
    for y0, y1 in ((12.8, 14.3), (20.9, 24.4), (31.1, 34.6)):
        b.pour("SW3", ("F.Cu",), outline=[(61.6, y0), (68.4, y0), (68.4, y1), (61.6, y1)],
               priority=1, clearance=0.20, connect="solid")
    b.pour("SW3", ("In2.Cu",), outline=[
        (65.2, 12.8), (68.8, 12.8), (68.8, 43.2), (52.7, 43.2), (52.7, 28.2), (60.4, 28.2), (60.4, 40.4), (65.2, 40.4),
    ], priority=1, clearance=0.20, connect="solid")
    # VLOW_SC: F.Cu islands at Q2.S/Q3.D & C35..C40/FL2/FL3 bridged by unbroken 2 oz B.Cu superhighway!
    b.pour("VLOW_SC", ("F.Cu",), outline=[(52.8, 21.6), (54.9, 21.6), (54.9, 25.3), (52.8, 25.3)],
           priority=1, clearance=0.22, connect="solid")
    b.pour("VLOW_SC", ("F.Cu",), outline=[
        (54.8, 27.1), (60.4, 27.1), (60.4, 34.2), (55.2, 34.2), (55.2, 28.4), (54.8, 28.4),
    ], priority=1, clearance=0.20, connect="solid")
    b.pour("VLOW_SC", ("F.Cu",), outline=[
        (68.8, 13.0), (76.2, 13.0), (76.2, 15.1), (72.6, 15.1), (72.6, 21.8), (76.2, 21.8),
        (76.2, 26.9), (72.6, 26.9), (72.6, 33.8), (76.2, 33.8), (76.2, 43.0), (68.8, 43.0),
    ], priority=1, clearance=0.22, connect="solid")
    # Wide 2 oz B.Cu superhighway (3.6 mm entry into FL2.1 + 4.6 mm into FL3.1 + 9.7 mm core trunk; SC_BST2 stays north!)
    b.pour("VLOW_SC", ("B.Cu",), outline=[
        (52.7, 21.3), (55.5, 21.3), (55.5, 26.5), (68.6, 26.5), (68.6, 23.2), (76.4, 23.2),
        (76.4, 26.8), (72.3, 26.8), (72.3, 33.2), (76.4, 33.2), (76.4, 37.8), (68.6, 37.8),
        (68.6, 36.2), (55.5, 36.2), (55.5, 28.5), (52.7, 28.5),
    ], priority=2, clearance=0.22, connect="solid")

    # 5. STAGE 4 & STAGE 5 OUTPUT 10A HIGH-CURRENT POURS (4L In2.Cu + 2 oz B.Cu parallel bridge under SH1 wall -> <= 14 C!)
    # V14_SC_EXT exits shield beneath unbroken L2 (In1.Cu) GND plane via BOTH In2.Cu + 2 oz B.Cu -> straight into U3 EPAD 25 + U3.1..3!
    b.pour("V14_SC_EXT", ("F.Cu",), outline=[(72.5, 15.4), (76.4, 15.4), (76.4, 20.1), (72.5, 20.1)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("V14_SC_EXT", ("F.Cu",), outline=[(72.5, 27.3), (76.4, 27.3), (76.4, 32.1), (72.5, 32.1)],
           priority=1, clearance=0.20, connect="solid")
    # Unified U3.16 finger + wide right-side F.Cu entry into U3.1..3 + EPAD 25 (single simple polygon, >=0.17mm 2oz clearance!)
    b.pour("V14_SC_EXT", ("F.Cu",), outline=[
        (79.1, 14.31), (84.8, 14.31), (84.8, 12.3), (88.7, 12.3), (88.7, 15.2),
        (86.0, 15.2), (86.0, 18.2), (84.2, 18.2), (84.2, 16.20), (83.95, 16.20),
        (83.95, 15.62), (81.15, 15.62), (81.15, 14.59), (79.1, 14.59),
    ], priority=1, clearance=0.17, connect="solid")
    b.pour("V14_SC_EXT", ("In2.Cu",), outline=[
        (72.4, 11.5), (79.8, 11.5), (79.8, 12.8), (84.5, 12.8), (84.5, 11.5),
        (88.8, 11.5), (88.8, 15.4), (86.0, 15.4), (86.0, 33.0), (72.4, 33.0),
    ], priority=1, clearance=0.22, connect="solid")
    b.pour("V14_SC_EXT", ("B.Cu",), outline=[
        (72.4, 12.2), (79.8, 12.2), (79.8, 12.8), (84.5, 12.8), (84.5, 12.2),
        (88.8, 12.2), (88.8, 15.4), (86.0, 15.4), (86.0, 32.6), (72.8, 32.6),
        (72.8, 27.3), (77.0, 27.3), (77.0, 22.6), (72.4, 22.6),
    ], priority=2, clearance=0.22, connect="solid")
    # V14_EFUSE: unbroken 2 oz F.Cu straight down from U3 rot=180 OUT pins 17..24 -> D14.1 -> C54.1 -> L4.1!
    b.pour("V14_EFUSE", ("F.Cu",), outline=[
        (79.2, 14.88), (81.0, 14.88), (81.0, 15.85), (83.85, 15.85), (83.85, 18.2), (83.2, 18.2), (83.2, 39.5), (79.2, 39.5),
    ], priority=1, clearance=0.17, connect="solid")
    # V14_DM: unbroken 4.6 mm 2 oz F.Cu straight from L4.2 -> L5.2 + C45/C46, bridged on In2.Cu to C47..C52, clear of V14_SC_EXT & V14_OUT!
    b.pour("V14_DM", ("F.Cu",), outline=[
        (86.2, 22.0), (90.8, 22.0), (90.8, 42.2), (102.2, 42.2),
        (102.2, 54.0), (82.2, 54.0), (82.2, 49.0), (86.2, 49.0),
    ], priority=0, clearance=0.25, connect="solid")
    b.pour("V14_DM", ("F.Cu",), outline=[(86.4, 3.0), (102.2, 3.0), (102.2, 12.2), (86.4, 12.2)],
           priority=0, clearance=0.25, connect="solid")
    b.pour("V14_DM", ("In2.Cu",), outline=[
        (86.4, 3.0), (101.3, 3.0), (101.3, 10.8), (91.2, 10.8), (91.2, 42.2), (101.3, 42.2),
        (101.3, 53.5), (84.0, 53.5), (84.0, 33.8), (86.6, 33.8), (86.6, 16.0), (89.4, 16.0), (89.4, 10.8), (86.4, 10.8),
    ], priority=1, clearance=0.25, connect="solid")
    # Zero-crossing broadside-coupled Z-corridor between L5 & L6 (pure copper-free RF moats under both ACM12V cores!):
    #   - V14_CM2 (L5.3 -> L6.1): unbroken 2 oz F.Cu (4.6 mm wide, 0 vias -> ~14 C CUR-02!)
    #   - RTN_14_CM2 (L5.4 -> L6.2): unbroken 2 oz B.Cu + 12+12 x 1.20/0.90 mm vias (0.679 mm2 > 0.585 mm2 -> ~15 C CUR-02!)
    b.pour("V14_CM2", ("F.Cu",), outline=[
        (97.1, 22.1), (101.2, 22.1), (101.2, 29.8), (95.7, 29.8), (95.7, 33.5), (91.6, 33.5), (91.6, 25.8), (97.1, 25.8),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_14_CM2", ("F.Cu",), outline=[(96.6, 13.6), (101.2, 13.6), (101.2, 20.1), (96.6, 20.1)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_14_CM2", ("F.Cu",), outline=[(91.4, 35.3), (95.9, 35.3), (95.9, 41.3), (91.4, 41.3)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_14_CM2", ("B.Cu",), outline=[
        (96.6, 13.6), (101.2, 13.6), (101.2, 29.8), (95.9, 29.8), (95.9, 41.3), (91.4, 41.3), (91.4, 25.8), (96.6, 25.8),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("V14_OUT", ("F.Cu", "In2.Cu"), outline=[
        (101.9, 9.5), (116.5, 9.5), (116.5, 25.4), (107.6, 25.4), (107.6, 33.6), (101.9, 33.6),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_14V", ("F.Cu", "In2.Cu"), outline=[
        (101.9, 35.2), (108.2, 35.2), (108.2, 30.2), (116.5, 30.2), (116.5, 46.5), (101.9, 46.5),
    ], priority=1, clearance=0.25, connect="solid")

    # =================================================================================================================
    #  EMC-02 Stitched Via Fence (<= 2.4 mm pitch <= lambda/20 @ 5.8 GHz!) + CUR-02 Compliant Power Via Arrays
    # =================================================================================================================
    fence_pts: list[tuple[float, float]] = []
    # Ultra-tight 2.4 mm pitch GND stitching ring directly outside Laird BMI-S-206-F (seals ADS-B/GPS/2.4G/5G slots!)
    x = 39.8
    while x <= 78.2 + 1e-6:
        fence_pts.append((round(x, 2), 10.0))
        fence_pts.append((round(x, 2), 46.0))
        x += 2.4
    y = 12.4
    while y <= 43.6 + 1e-6:
        fence_pts.append((39.6, round(y, 2)))
        fence_pts.append((78.4, round(y, 2)))
        y += 2.4
    # 4x JLCPCB-compliant 0.30 mm drill thermal vias directly under U2 (LTC7820 QFN-28 EPAD at 50.3, 28.0)
    for dx in (-0.65, 0.65):
        for dy in (-0.90, 0.90):
            fence_pts.append((round(50.3 + dx, 2), round(28.0 + dy, 2)))
    # High-current GND return via arrays directly inside L2.4 (5A in return) and L5.1 (10A out return) SMD pads!
    # L5.1 GND vias placed along left edge (X=87.2, 88.2) leaving X=[89.0..91.0] wide open on In4.Cu for V14_DM!
    for vx in (27.2, 28.4):
        for vy in (30.8, 31.8, 32.8):
            fence_pts.append((vx, vy))
    for vx in (87.2, 88.2):
        for vy in (17.6, 18.6, 19.6):
            fence_pts.append((vx, vy))
    b.stitch("GND", fence_pts, via=0.6, drill=0.3)

    # CUR-02 compliant power via arrays (respecting min_hole_to_hole=0.50 mm, annular>=0.13 mm; <= 17 C rise @ 1.25x!)
    b.stitch("V28_IN",     [(11.8, 14.0), (11.8, 16.0), (11.8, 18.0), (13.0, 14.0), (13.0, 16.0), (13.0, 18.0)], via=0.6, drill=0.3)
    b.stitch("RTN_28V",    [(11.8, 36.0), (11.8, 38.0), (11.8, 40.0), (13.0, 36.0), (13.0, 38.0), (13.0, 40.0)], via=0.6, drill=0.3)
    # V28_CM1: 6 + 6 x 1.00/0.70 mm barrels right inside L1.4 and L2.2 pads (0.264 mm2 > 0.225 mm2 -> ~15 C CUR-02!)
    b.stitch("V28_CM1",    [
        (23.0, 17.3), (24.35, 17.3), (25.7, 17.3), (23.0, 18.7), (24.35, 18.7), (25.7, 18.7),
        (15.9, 36.3), (17.25, 36.3), (18.6, 36.3), (15.9, 37.7), (17.25, 37.7), (18.6, 37.7),
    ], via=1.00, drill=0.70)
    # V28_CM2: 9 x 0.90/0.60 mm at Q6.S + 8 x 1.00/0.70 mm at L2.3 (0.352 mm2 > 0.225 mm2 -> ~9 C CUR-02, 0 dangling!)
    b.stitch("V28_CM2",    [
        (14.65, 3.2), (14.65, 4.5), (14.65, 5.8), (14.65, 7.1), (14.65, 8.4),
        (15.80, 3.85), (15.80, 5.15), (15.80, 6.45), (15.80, 7.75),
    ], via=0.90, drill=0.60)
    b.stitch("V28_CM2",    [
        (26.2, 36.3), (27.6, 36.3), (29.0, 36.3), (26.2, 37.7), (27.6, 37.7), (29.0, 37.7),
        (26.9, 39.1), (28.3, 39.1),
    ], via=1.00, drill=0.70)
    b.stitch("V28_CM2",    [
        (31.03, 21.6), (31.03, 24.8), (31.03, 28.0), (31.03, 31.2),
        (31.03, 36.2), (31.03, 38.8),
    ], via=0.6, drill=0.3)
    # VIN_SNS_IN: 4 + 4 x 0.90/0.60 mm barrels + In2.Cu assist (all >=1.20 mm pitch inside X>=32.4!) -> ~8 C CUR-02 PASS!
    b.stitch("VIN_SNS_IN", [
        (33.2, 5.7), (34.4, 5.7), (35.6, 5.7), (33.5, 7.2),
        (32.8, 15.0), (34.0, 15.0), (35.2, 15.0), (34.0, 13.8),
    ], via=0.90, drill=0.60)
    # VIN_DM: 7 x 0.90/0.60 mm at L3.2 + 5 x 1.10/0.80 mm column at FL1.1 -> In2.Cu + 2 oz B.Cu (~4 C CUR-02 PASS!)
    b.stitch("VIN_DM",     [
        (37.3, 24.4), (37.3, 25.8), (37.3, 27.2), (37.3, 28.6), (37.3, 30.0), (37.3, 31.4), (38.6, 27.9),
    ], via=0.90, drill=0.60)
    b.stitch("VIN_DM",     [
        (42.2, 12.75), (42.2, 14.15), (42.2, 15.55), (42.2, 16.95), (42.2, 18.35),
    ], via=1.10, drill=0.80)
    # VIN_SC_PRE: direct Kelvin sense vias at R10.1 (45.1, 17.5) & U2.27 (49.55, 24.60) -> routes strictly on In2.Cu, zero VIN_SC F.Cu slice!
    b.stitch("VIN_SC_PRE", [(45.1, 17.5), (49.55, 24.60)], via=0.60, drill=0.30)
    # VIN_SC runs 100% on unbroken 2 oz F.Cu (>=2.1 mm corridor -> ~8 C CUR-02; 0 dangling inner vias!)
    # SW1 & SW3 (4L split-column In2.Cu + alternating-row 3.5 mm 2 oz F.Cu bus bars, clear of B.Cu R19..D11 at X=65.0!):
    b.stitch("SW1",        [
        (53.30, 14.95), (54.60, 14.95), (53.30, 17.55), (54.60, 17.55),
        (56.6, 23.0), (57.8, 23.0), (59.0, 23.0), (56.6, 25.0), (57.8, 25.0), (59.0, 25.0),
    ], via=0.85, drill=0.50)
    b.stitch("SW1",        [
        (50.55, 24.60), (58.78, 20.10),
        (63.1, 16.48), (63.1, 17.55), (63.1, 18.62),
        (63.1, 26.68), (63.1, 27.75), (63.1, 28.82),
        (63.1, 36.88), (63.1, 37.95), (63.1, 39.02),
    ], via=0.60, drill=0.30)
    b.stitch("SW3",        [
        (58.4, 37.9), (59.6, 37.9), (58.4, 39.1), (59.6, 39.1), (58.4, 40.3), (59.6, 40.3),
    ], via=0.85, drill=0.50)
    # Direct SW3 via at (53.10, 29.25) anchors U2.16 straight into SW3 In2.Cu + 1-col vias along X=66.9 into all 4 SW3 F.Cu bars!
    b.stitch("SW3",        [
        (53.10, 29.25), (53.1, 30.8), (53.1, 32.0), (61.3, 42.5),
        (66.9, 13.53),
        (66.9, 21.58), (66.9, 22.65), (66.9, 23.72),
        (66.9, 31.78), (66.9, 32.85), (66.9, 33.92),
        (66.9, 41.98),
    ], via=0.60, drill=0.30)
    # VLOW_SC: 14 + 17 x 1.10/0.80 mm barrels (0.704 / 0.855 mm2 > 0.585 mm2 needed @ 12.5 A -> ~13 C CUR-02 PASS!)
    b.stitch("VLOW_SC",    [
        (53.4, 22.0), (53.4, 23.4), (53.4, 24.8), (55.4, 27.7), (56.8, 27.7),
        (56.4, 30.1), (57.8, 30.1), (59.2, 30.1), (56.4, 31.5), (57.8, 31.5), (59.2, 31.5),
        (56.4, 32.9), (57.8, 32.9), (59.2, 32.9),
        (69.2, 26.7), (70.6, 26.7), (72.0, 26.7), (69.2, 31.8), (70.6, 31.8), (72.0, 31.8),
        (69.2, 36.9), (70.6, 36.9), (72.0, 36.9),
        (73.0, 24.1), (74.4, 24.1), (75.8, 24.1), (73.7, 25.5), (75.1, 25.5),
        (73.0, 35.9), (74.4, 35.9), (75.8, 35.9),
    ], via=1.10, drill=0.80)
    # V14_SC_EXT: 12 x 1.10/0.80 mm at FL2.3/FL3.3 + 7 x 1.10/0.80 mm right of U3 (clear of U3.4/U3.5 & L5.1!) + 2 EPAD + 1 U3.16!
    b.stitch("V14_SC_EXT", [
        (73.0, 16.1), (74.4, 16.1), (75.8, 16.1), (73.0, 17.5), (74.4, 17.5), (75.8, 17.5),
        (73.0, 28.0), (74.4, 28.0), (75.8, 28.0), (73.0, 29.4), (74.4, 29.4), (75.8, 29.4),
        (86.6, 13.0), (88.0, 13.0),
        (85.2, 14.7), (86.6, 14.4), (88.0, 14.4),
        (85.2, 16.1), (85.2, 17.5),
    ], via=1.10, drill=0.80)
    b.stitch("V14_SC_EXT", [(81.80, 15.05), (83.20, 15.05)], via=1.15, drill=0.85)
    b.stitch("V14_SC_EXT", [(79.6, 14.45)], via=0.85, drill=0.50)
    b.stitch("V14_DM",     [
        (87.7, 30.8), (87.7, 32.2), (87.7, 33.6), (87.7, 35.0), (87.7, 36.4), (87.7, 37.8),
        (87.6, 23.0), (89.0, 23.0), (87.6, 24.4), (89.0, 24.4), (90.0, 11.4), (98.5, 5.5),
        (94.5, 52.1), (99.1, 52.1),
    ], via=0.6, drill=0.3)
    # RTN_14_CM2: 12 + 12 x 1.20/0.90 mm barrels at L5.4 & L6.2 (0.679 mm2 > 0.585 mm2 -> ~15 C CUR-02 PASS @ 12.5 A!)
    b.stitch("RTN_14_CM2", [
        (vx, vy) for vx in (97.3, 98.8, 100.3) for vy in (14.4, 15.9, 17.4, 18.9)
    ] + [
        (vx, vy) for vx in (92.1, 93.6, 95.1) for vy in (36.1, 37.6, 39.1, 40.6)
    ], via=1.20, drill=0.90)
    # V14_OUT / RTN_14V stitching vias kept >= 2.0 mm clear of Keystone 8199 J3/J4 left pins (X=108.0) & L6.3 vias
    b.stitch("V14_OUT",    [(104.0, 14.0), (104.0, 16.0), (104.0, 18.0), (105.4, 14.0), (105.4, 16.0), (105.4, 18.0),
                            (103.3, 31.1), (104.7, 31.1), (103.3, 32.5), (104.7, 32.5)], via=0.6, drill=0.3)
    b.stitch("RTN_14V",    [(104.0, 40.0), (104.0, 41.5), (104.0, 43.0), (105.4, 40.0), (105.4, 41.5), (105.4, 43.0),
                            (103.3, 36.3), (104.7, 36.3), (103.3, 37.7), (104.7, 37.7)], via=0.6, drill=0.3)

    return b


def _stage_table(out: str) -> None:
    """Copy aircraft_28v_14v_sc.stages.json into kicad/ so stages.py draws silkscreen stage boxes in Step 11."""
    src = os.path.join(HERE, f"{BOARD}.stages.json")
    if not os.path.isfile(src):
        raise bp.PipelineError(f"{BOARD}: stage table {src} is missing")
    kdir = os.path.join(out, "kicad")
    os.makedirs(kdir, exist_ok=True)
    shutil.copyfile(src, os.path.join(kdir, f"{BOARD}.stages.json"))


def _out_dir(argv: list[str]) -> str:
    """Resolve optional --out DIR CLI flag, defaulting to this script's folder."""
    if "--out" in argv:
        i = argv.index("--out")
        if i + 1 >= len(argv) or argv[i + 1].startswith("-"):
            raise SystemExit(f"{BOARD}: --out needs a directory path")
        return os.path.abspath(argv[i + 1])
    return HERE


if __name__ == "__main__":
    args = sys.argv[1:]
    out_dir = _out_dir(args)
    board = build(out_dir)
    _stage_table(out_dir)
    sys.exit(board.run([a for a in args if a in ("place", "reroute", "--offline-ok")]))
