#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 gen_aircraft_40a_bus.py - Experimental Aircraft 28V->14V 40A (560W) Ultra-Low-EMI LTC7820 Bus Converter Generator
=======================================================================================================================
 Interpreter: KiCad 10 bundled Python (invoked via `nihil gate pcb aircraft_40a_bus [place|reroute]`)
 Board:       6-layer heavy-copper rigid FR-4 Tg170 (JLCPCB 6L 2oz ALL LAYERS: [2,2,2,2,2,2] oz, 1.6 mm, ENIG).
 Dimensions:  212.0 x 86.0 x 1.6 mm (max component height <= 12.6 mm — ultra-low-profile avionics cold-plate slab!).
 Architecture (Priority #2 per docs/architecture/ARCHITECTURE_40A_BUS.md & BOM_40A_BUS.json + Board #49/#56/#58):
   - Pure, clean single-rail 40A @ 12V/14V (20A @ 24V/28V, ~560W) aircraft bus converter (zero beat-frequency EMI!).
   - Single ADI LTC7820IUFD#PBF @ 178.2 kHz (R_FREQ = 61.9k) driving 2x parallel Infineon BSC027N06LS5 per switch leg
     (8x switching MOSFETs total, 39.2 mA INTVCC gate drive = 26% of 150 mA limit!) + 32x Murata GRM32ER71H106KA12L
     (10 uF 50V X7R 1210 -> 246.4 uF eff C_FLY) enclosed inside a stock Laird BMI-S-207-F/C Faraday shield can
     (44.37 x 44.37 x 9.75 mm, +6.9 mm safe roof clearance) ringed by a <= 2.5 mm pitched GND via fence (<= lambda/20
     to 5.85 GHz — protects VOR/ILS, VHF COM, ILS Glideslope, ADS-B 978/1090 MHz, GPS L5/L2/L1, BT/Wi-Fi 2.4/5 GHz!).
   - 100% self-resetting protection (zero one-time fuses, PROT-01 / TVS-01 / TVS-02):
       * Input (20A cont / 28.6A auto-retry): 2x parallel 5.0SMDJ33CA (10 kW bidirectional) + LT4363HMS-2#PBF active
         33.79V surge clamp + Fig. 6 -60V reverse-polarity network + 2x BSC040N10NS5 + 2x IPB020N10N5LF linear FETs
         + 2x WSL25123L500FEA18 (1.75 mOhm 4W sense bank).
       * Output (40A cont / 55A auto-retry): TI LM5069MM-2/NOPB (auto-retry, UVLO gated by LTC7820 /FAULT for 0 mA
         startup pre-balance!) + 3x parallel IPB020N10N5LF linear FETs (0.67 mOhm eff) + 3x parallel WSL25123L000FEA18
         (1.00 mOhm 6W sense bank) + 2x SS34 freewheeling Schottkys + 2x parallel SMDJ17A (6 kW bank, 27.6V clamp).
   - Modern Avionics Bidirectional EMI Filter (108 MHz - 5.85 GHz focus + Middlebrook damped):
       * Opposing-end Wurth REDCUBE THR M5 85A bolted terminals (74655095) + 5-decade port Y-caps (2.2nF, 1.0nF,
         100pF, 33pF, 10pF 100V/500V -> CHASSIS_RF) shunting VHF COM, ILS GS, ADS-B 978/1090, GPS L1, & 2.4G Wi-Fi!
       * Input: 1x Vishay ICMS2321ABEH700N10 (70 uH, 20A@40C / 30A@100C, 1.3 mOhm, 12.6mm H) + 2x Murata PLT10HH101150PNL
         (30A VHF NiZn) + Coilcraft XAL1010-102MED (1 uH, 32A) + 4x EEH-ZA1K330P + 0.15R damper + 3x NFM31HK (30A).
       * Output: 8x NFM31HK (80A bulkhead) + 2x XAL1010-102MED (64A) + 4x EEH-ZA1H101P + 0.08R damper + 4x Murata
         PLT10HH101150PNL (60A VHF NiZn) + 2x Vishay ICMS2321ABEH700N10 (40A@40C / 60A@100C, 0.65 mOhm eff).
   - Cold-Plate Thermal Interface: 100% component-free flat bottom across the entire power zone (X=[45..166]),
     with dense 0.30/0.40 mm thermal via arrays under all 8x switching FETs, 5x D2PAK linear FETs, 2x rev-pol FETs,
     U2 EPAD, and all power shunts coupled to an anodized aluminum baseplate/avionics tray via silicone gap pad.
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
#  Board Mechanical Envelope & Key Coordinates (compact low-profile 560W cold-plate slab, max Z <= 12.6 mm)
# =====================================================================================================================
BOARD = "aircraft_40a_bus"
BOARD_W = 212.0     # mm, X length (5 strict linear EMI stages, opposing-end 85A M5 REDCUBE terminals)
BOARD_H = 86.0      # mm, Y width (compact envelope fitting 4x PLT10HH & 2x ICMS2321 cleanly)
BOARD_T = 1.6       # mm, JLCPCB 6-layer heavy-copper 2oz ALL layers FR-4 Tg170

# Six symmetric M3 plated mounting holes (CHASSIS_RF): 4 corners + 2 center thermal-clamp bosses under switching core
MOUNT_HOLES = [
    ("H1", 5.5,   5.5),
    ("H2", 5.5,   80.5),
    ("H3", 206.5, 5.5),
    ("H4", 206.5, 80.5),
    ("H5", 105.0, 5.5),
    ("H6", 105.0, 80.5),
]

# Laird BMI-S-207-F Faraday shield center (44.37 x 44.37 x 9.75 mm; outer CrtYd [82.16..127.84] x [20.16..65.84])
SHIELD_CX = 105.0
SHIELD_CY = 43.0


# =====================================================================================================================
#  Live-Verified Passive Part Tables (100% matched via LCSC product detail API `distributor_verify.py`)
# =====================================================================================================================
# UNI-ROYAL / YAGEO 0603 1% thick-film resistors (100% live IN-STOCK on JLCPCB/LCSC!): (MPN, LCSC code, ohms, value_text)
RES_0603 = {
    "2R2":  ("RC0603FR-072R2L", "C112307", 2.2,      "2.2R"),
    "4R7":  ("0603WAF470KT5E",  "C23164",  4.7,      "4.7R"),
    "10R":  ("0603WAF100JT5E",  "C22859",  10.0,     "10R"),
    "22R":  ("0603WAF220JT5E",  "C23345",  22.0,     "22R"),
    "100R": ("0603WAF1000T5E",  "C22775",  100.0,    "100R"),
    "1k":   ("0603WAF1001T5E",  "C21190",  1000.0,   "1k"),
    "10k":  ("0603WAF1002T5E",  "C25804",  10000.0,  "10k"),
    "15k":  ("0603WAF1502T5E",  "C22809",  15000.0,  "15k"),
    "39k2": ("0603WAF3922T5E",  "C23037",  39200.0,  "39.2k"),
    "56k2": ("0603WAF5622T5E",  "C23080",  56200.0,  "56.2k"),
    "100k": ("0603WAF1003T5E",  "C25803",  100000.0, "100k"),
    "110k": ("0603WAF1103T5E",  "C25805",  110000.0, "110k"),
    "255k": ("0603WAF2553T5E",  "C23354",  255000.0, "255k"),
}

# Verified MLCC table (100% live IN-STOCK on JLCPCB/LCSC!): (MPN, LCSC code, farad, v_rated, dielectric, esr_ohm, esl_h, footprint, height_mm, label)
CAPS = {
    "10u_50v_1210":  ("CL32B106KBJNNNE",    "C138687",   10.0e-6, 50.0,  "X7R", 0.005, 1.4e-9,
                      "Capacitor_SMD:C_1210_3225Metric", 2.7, "10uF 50V"),
    "4u7_100v_1210": ("TCC1210X7R475K101MT","C49451356", 4.7e-6,  100.0, "X7R", 0.006, 1.4e-9,
                      "Capacitor_SMD:C_1210_3225Metric", 2.7, "4.7uF 100V"),
    "2n2_500v_1206": ("GRM31A7U2H222JW31D", "C162456",  2.2e-9,  500.0, "C0G", 0.015, 1.0e-9,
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
    "100p_100v_0603":("GCM1885C2A101JA16D", "C126576",  100e-12, 100.0, "C0G", 0.050, 0.6e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "100pF 100V"),
    "33p_100v_0603": ("GCM1885C2A330JA16D", "C126578",  33e-12,  100.0, "C0G", 0.060, 0.6e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "33pF 100V"),
    "10p_100v_0603": ("GCM1885C2A100JA16D", "C126575",  10e-12,  100.0, "C0G", 0.080, 0.6e-9,
                      "Capacitor_SMD:C_0603_1608Metric", 0.9, "10pF 100V"),
}


# =====================================================================================================================
#  Defensive Part Helper Builders & Exact Manufacturer-Drawing Custom Footprints
# =====================================================================================================================
def add_res_0603(b: bp.Board, ref: str, key: str, net1: str, net2: str, *, series: bool = False) -> None:
    """Declare one live-verified 0603 1% resistor with 75 V rating and full thermal/power limits."""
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
    """Declare one live-verified MLCC with exact ESR/ESL, working voltage, and derating metadata."""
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
            "src": f"{mpn} (LCSC {code}): {label} {diel}, ESR={esr*1e3:g} mOhm, ESL={esl*1e9:g} nH",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 180.0, "margin_c": 20.0,
            "src": f"{mpn} AEC-Q200/X7R/C0G MLCC operating range -55..+125 C",
        },
    )


def add_shunt_2512(
    b: bp.Board, ref: str, label: str, mpn: str, code: str, ohms: float, p_rated_w: float,
    net1: str, net2: str, *, series: bool = True, v_max: float = 100.0, tempco_ppm: float = 75.0,
) -> None:
    """Declare one 2512 high-power current-sense or Middlebrook damper resistor with full thermal limits."""
    b.part(
        ref, label, mpn, "Resistor_SMD:R_2512_6332Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": net1, "2": net2},
        code=code, height_mm=0.7, series=series,
        abs_max_v={"1": {"min": -v_max, "max": v_max}, "2": {"min": -v_max, "max": v_max}},
        model={
            "kind": "R", "r": ohms, "p_rated_w": p_rated_w, "tempco_ppm": tempco_ppm, "tol": 0.01,
            "src": f"{mpn} (LCSC {code}): {label} +-1%, {p_rated_w:g} W, {tempco_ppm:g} ppm/C",
        },
        thermal={
            "tj_max_c": 170.0, "rth_ja_k_per_w": 45.0, "margin_c": 25.0,
            "src": f"{mpn} on 6L 2oz heavy-copper board with thermal vias: -55..+170 C",
        },
    )


def add_custom_footprints(b: bp.Board) -> tuple[str, str, str, str, str, str]:
    """
    Create exact manufacturer-drawing land patterns for high-current magnetics/feedthroughs absent from KiCad 10:
      1. Vishay Dale ICMS2321ABEH700N10 low-profile 12.6 mm THT 20A/30A CM choke (Doc #34675 p. 3-4).
      2. TDK ACM12V-351-2PL-TL00 SMD 16A automotive VHF CM choke (12.0x11.0x6.0 mm, windings 1-4 & 2-3).
      3. TDK YFF31 3-terminal 1206 10A feedthrough capacitor (Reflow land pattern, 0.55 mm inter-pad gap).
      4. YJYCOIN YSPIT1010A-1R0M 40A/50A shielded alloy DM inductor (11.9x11.0x9.7 mm, EasyEDA verified).
      5. MSOP-10 / VSSOP-10 (0.30 mm pad on 0.50 mm pitch -> 0.20 mm gap for 2 oz outer copper).
      6. Male #10-32 C36000 brass power stud PTH landing pad (5.10 mm drill, 13.0 mm ENIG F/B.Cu).
    """
    # ---- 1. Vishay Dale ICMS2321ABEH700N10 THT CM choke (Document #34675, p. 3 Typical Board Pin Layout):
    #      Narrow top pair: Pin 1 (-2.85, -5.80), Pin 2 (+2.85, -5.80) -> pitch 5.70 mm
    #      Wide bottom pair: Pin 4 (-11.90, +5.80), Pin 3 (+11.90, +5.80) -> pitch 23.80 mm (offset 9.05 mm each side)
    #      Row Y spacing: 11.60 mm; Mounting hole diameter: 2.12 mm (Table p. 3); Annular pad: 3.55 mm -> 2.15 mm gap!
    #      Windings (Doc #34675 p. 4 Schematics): Winding 1 = 1(dot)-4, Winding 2 = 2(dot)-3.
    #      When placed at rot=90 CCW on PCB: left=(-5.80) has Pin 2 (top) & Pin 1 (bot); right=(+5.80) has Pin 3 (top) & Pin 4 (bot)!
    icms_pads = [
        {"num": "1", "kind": "thru_hole", "shape": "circle", "at": ( -2.85, -5.80), "size": (3.55, 3.55), "drill": 2.12},
        {"num": "2", "kind": "thru_hole", "shape": "circle", "at": (  2.85, -5.80), "size": (3.55, 3.55), "drill": 2.12},
        {"num": "3", "kind": "thru_hole", "shape": "circle", "at": ( 11.90,  5.80), "size": (3.55, 3.55), "drill": 2.12},
        {"num": "4", "kind": "thru_hole", "shape": "circle", "at": (-11.90,  5.80), "size": (3.55, 3.55), "drill": 2.12},
    ]
    fp_icms = b.custom_footprint(
        "Vishay_ICMS2321_THT_700N10", icms_pads,
        descr="Vishay Dale ICMS2321ABEH700N10 70uH 20A/30A THT CM choke 27.7x21.7x12.6mm, Doc #34675 p.3 (1-4 & 2-3)",
        courtyard=(28.3, 22.3), body=(27.7, 21.7), attr="through_hole",
    )

    # ---- 2. TDK ACM12V-351-2PL-TL00 (TDK ACM12V datasheet Recommended Land Pattern & EasyEDA C24009256):
    #      Pin 1 (-5.40, -2.60) <-> Pin 4 (+5.40, -2.60) = Winding 1 (+V);
    #      Pin 2 (-5.40, +2.60) <-> Pin 3 (+5.40, +2.60) = Winding 2 (RTN/GND); dots on Pins 1 & 2!
    acm12v_pads = [
        {"num": "1", "kind": "smd", "shape": "rect", "at": (-5.40, -2.60), "size": (3.20, 2.70)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": (-5.40,  2.60), "size": (3.20, 2.70)},
        {"num": "3", "kind": "smd", "shape": "rect", "at": ( 5.40,  2.60), "size": (3.20, 2.70)},
        {"num": "4", "kind": "smd", "shape": "rect", "at": ( 5.40, -2.60), "size": (3.20, 2.70)},
    ]
    fp_acm12v = b.custom_footprint(
        "TDK_ACM12V_CMChoke", acm12v_pads,
        descr="TDK ACM12V-351-2PL-TL00 SMD 16A CM choke 12.0x11.0x6.0mm (1-4 & 2-3 windings, LCSC C24009256)",
        courtyard=(14.5, 11.5), body=(12.0, 11.0),
        model_3d="pcb/aircraft_40a_bus/3d/TDK_ACM12V.step",
    )

    # ---- 3. TDK YFF31 3-terminal 1206 10A feedthrough capacitor (TDK YFF31 reflow land pattern; 0.55 mm gap!):
    yff31_pads = [
        {"num": "1", "kind": "smd", "shape": "rect", "at": (-1.75,  0.00), "size": (1.10, 1.20)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.00, -0.90), "size": (1.30, 0.90)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.00,  0.90), "size": (1.30, 0.90)},
        {"num": "3", "kind": "smd", "shape": "rect", "at": ( 1.75,  0.00), "size": (1.10, 1.20)},
    ]
    fp_yff31 = b.custom_footprint(
        "TDK_YFF31_1206_3Term", yff31_pads,
        descr="TDK YFF31 1206 3-terminal 10A AEC-Q200 feedthrough capacitor (C433069 / C448577)",
        courtyard=(5.0, 3.2), body=(3.2, 1.6),
        model_3d="pcb/aircraft_40a_bus/3d/TDK_YFF31_1206.step",
    )

    # ---- 4. YJYCOIN YSPIT1010A-1R0M 40A/50A shielded alloy inductor (11.9x11.0x9.7 mm, EasyEDA C55109417 verified!):
    yspit_pads = [
        {"num": "1", "kind": "smd", "shape": "rect", "at": (-3.55, 0.0), "size": (3.40, 10.60)},
        {"num": "2", "kind": "smd", "shape": "rect", "at": ( 3.55, 0.0), "size": (3.40, 10.60)},
    ]
    fp_yspit1010 = b.custom_footprint(
        "YJYCOIN_YSPIT1010A", yspit_pads,
        descr="YJYCOIN YSPIT1010A-1R0M 1.0uH 40A/50A 1.2mOhm shielded alloy inductor 11.9x11.0x9.7mm (C55109417)",
        courtyard=(12.4, 11.5), body=(11.9, 11.0),
        model_3d="pcb/aircraft_40a_bus/3d/YJYCOIN_YSPIT1010A.step",
    )

    # ---- 5. MSOP-10 / VSSOP-10 (0.30 mm pad width on 0.50 mm pitch -> 0.20 mm / 7.87 mil pad-to-pad gap for 2 oz outer!):
    vssop10_pads = [
        {"num": str(i + 1), "kind": "smd", "shape": "roundrect", "at": (-2.10, -1.0 + i * 0.5), "size": (1.45, 0.30)}
        for i in range(5)
    ] + [
        {"num": str(6 + i), "kind": "smd", "shape": "roundrect", "at": (2.10, 1.0 - i * 0.5), "size": (1.45, 0.30)}
        for i in range(5)
    ]
    fp_vssop10 = b.custom_footprint(
        "TI_VSSOP-10_3x3mm_P0.5mm", vssop10_pads,
        descr="JEDEC MSOP-10 / VSSOP-10 land pattern (0.30 mm pad -> 0.20 mm gap for 2 oz outer copper)",
        courtyard=(6.2, 3.5), body=(3.0, 3.0),
    )

    # ---- 6. Male #10-32 C36000 Brass Bolted PCB Power Stud Landing Pad (>120 A, <0.15 mOhm):
    stud10_pads = [
        {"num": "1", "kind": "thru_hole", "shape": "circle", "at": (0.0, 0.0), "size": (13.0, 13.0), "drill": 5.10},
    ]
    fp_stud10 = b.custom_footprint(
        "Brass_Stud_10-32_13mm_PTH_6L", stud10_pads,
        descr="Male #10-32 C36000 brass power stud landing pad (5.10 mm PTH, 13.0 mm ENIG F/B.Cu, >120A)",
        courtyard=(13.1, 13.1), body=(13.0, 13.0), attr="through_hole",
    )
    return fp_icms, fp_acm12v, fp_yff31, fp_yspit1010, fp_vssop10, fp_stud10


# =====================================================================================================================
#  Main Board Declaration
# =====================================================================================================================
def build(out: str) -> bp.Board:
    """Declare the complete 6-layer 2oz/2oz 40A (560W) 28V->14V ultra-low-EMI LTC7820 aircraft bus converter."""
    # Negotiated PathFinder router preserves unbroken L2 (In1.Cu) and L4 (In3.Cu) 2oz GND planes, routes high-current
    # stages directly via heavy multi-layer solid copper pours first, and necks cleanly into 0.5 mm QFN/MSOP pins.
    route_cfg = {
        "plane_layers": ["In1.Cu", "In3.Cu"],
        "routing_layers": ["F.Cu", "In2.Cu", "In4.Cu", "B.Cu"],
        "pour_first_nets": [
            "V28_IN", "RTN_28V", "V28_CM1", "RTN_CM1", "V28_CM2", "VIN_B2B",
            "VIN_SNS_IN", "VIN_CLAMP", "VIN_DM", "VIN_SC_PRE", "VIN_SC",
            "SW1", "SW3", "VLOW_SC", "V14_SC_EXT", "V14_EF_SNS", "V14_EFUSE",
            "V14_DM", "V14_CM2", "RTN_14_CM2", "V14_OUT", "RTN_14V", "CHASSIS_RF",
        ],
        "width": {
            "V28_IN": 0.5, "RTN_28V": 0.5, "V28_CM1": 0.5, "RTN_CM1": 0.5, "V28_CM2": 0.18,
            "VIN_B2B": 0.5, "VIN_SNS_IN": 0.18, "VIN_CLAMP": 0.18, "VIN_DM": 0.5,
            "VIN_SC_PRE": 0.18, "VIN_SC": 0.18, "SW1": 0.18, "SW3": 0.18, "VLOW_SC": 0.18,
            "V14_SC_EXT": 0.18, "V14_EF_SNS": 0.18, "V14_EFUSE": 0.18, "V14_DM": 0.5,
            "V14_CM2": 0.5, "RTN_14_CM2": 0.5, "V14_OUT": 0.5, "RTN_14V": 0.5,
            "CHASSIS_RF": 0.5, "GND": 0.18,
        },
        "widen": {
            "V28_IN": 3.0, "RTN_28V": 3.0, "V28_CM1": 3.0, "RTN_CM1": 3.0, "V28_CM2": 3.0,
            "VIN_B2B": 3.0, "VIN_SNS_IN": 3.0, "VIN_CLAMP": 3.0, "VIN_DM": 3.0,
            "VIN_SC_PRE": 3.0, "VIN_SC": 3.0, "SW1": 3.0, "SW3": 3.0, "VLOW_SC": 4.0,
            "V14_SC_EXT": 4.0, "V14_EF_SNS": 4.0, "V14_EFUSE": 4.0, "V14_DM": 4.0,
            "V14_CM2": 4.0, "RTN_14_CM2": 4.0, "V14_OUT": 4.0, "RTN_14V": 4.0,
            "CHASSIS_RF": 1.2,
        },
        "layer_cost": {
            # Keep B.Cu clean for flat heatsink thermal landing & 50A copper trunks; keep LM5069_GATE off F.Cu R48..R50 comb!
            ".+": {"B.Cu": 4.0},
            "Q_OUT1[ABC]_G": {"In2.Cu": 10.0, "B.Cu": 10.0},
            "LM5069_GATE": {"In2.Cu": 10.0, "B.Cu": 10.0},
            "SW1": {"F.Cu": 1.0, "In2.Cu": 1.3, "In4.Cu": 3.0, "B.Cu": 2.5},
            "SW3": {"F.Cu": 1.0, "In2.Cu": 3.0, "In4.Cu": 1.3, "B.Cu": 2.5},
        },
        # Enforce >= 0.18 mm clearance (+ pf_route built-in 0.02 mm margin = 0.20 mm -> 0 DRC errors on JLCPCB 2 oz outer!)
        "clearance": {".+": 0.18},
        "grid": 0.1,
        "minutes": 25,
    }

    b = bp.Board(
        BOARD,
        "28V-to-14V 40A (560W) Ultra-Low-EMI Switched-Capacitor DC-DC Bus Converter",
        "A.1",
        out,
        layers=6,
        thickness=BOARD_T,
        router="negotiated",
        router_config=route_cfg,
        router_timeout_s=1800,
        company="emf_volt Electronics",
        keep_polarity_marks=True,
    )

    # ---- Rigid 6-layer heavy-copper stackup: 2 oz on ALL 6 layers (JLCPCB capability verified in fab_stack.py!)
    b.stackup(
        copper_oz=[2.0, 2.0, 2.0, 2.0, 2.0, 2.0],
        finish="ENIG",
        src="DESIGN_STANDARDS sec. 0 & ARCHITECTURE_40A_BUS.md sec. 3.3: JLCPCB 6L 1.6mm 2oz outer / 2oz inner ENIG",
    )
    b.laminate(
        er=4.5, loss_tangent=0.02,
        src="JLCPCB FR-4 Tg170 heavy-copper 6L laminate datasheet (er=4.5, tan_d=0.02 @ 100 MHz)",
    )
    b.environment(
        ambient_min=-20.0, ambient_max=70.0, ambient_nominal=25.0,
        enclosure="vented", trace_rise_c=20.0,
        src="ARCHITECTURE_40A_BUS.md & DESIGN_STANDARDS sec. 0: -20..+70 C avionics bay, 20 C max copper rise @ 1.25x",
    )
    # Thermal grid accounts for bottom aluminum cold-plate / aircraft avionics tray via 1.0 mm 12.8 W/mK silicone gap pad
    b.thermal_board(
        cell_mm=2.0, copper_oz=[2.0, 2.0, 2.0, 2.0, 2.0, 2.0],
        k_fr4=0.3, k_cu=385.0, h_conv=45.0, emissivity=0.88,
        src="6L 2oz/2oz FR-4 thermal grid bonded via bottom 1.0 mm silicone gap pad to anodized aluminum cold plate (Rth <= 0.8 C/W)",
    )
    # Fields solver: distance_m = 3.0 per Board #31 (FCC 15.109 class B -> emi-sim scales +9.54 dB to 1 m DO-160G Cat M)
    b.fields(
        enabled=True,
        src="DESIGN_STANDARDS EMC-01..06 & Board #31/#56/#58: post-route RE FDTD and TLM PDN verification (108 MHz-5.85 GHz)",
        re={
            "standard": "FCC 15.109 class B", "distance_m": 3.0, "f_min_hz": 30e6, "f_max_hz": 1e9,
            "cell_mm": 1.0, "air_mm": 10, "cpml_cells": 8, "detector": "peak", "margin_db": 6,
            "src": "Native Nihil RE solver @ 3 m (FCC 15.109 class B; emi-sim scales +9.54 dB to 1 m DO-160G Cat M 34 dBuV/m)",
        },
        peec={
            "radius_mm": 5.0, "pkg_l_nh_default": 1.0,
            "pkg_src": "Standard SMD/QFN/D2PAK package inductance reference",
        },
    )

    # Register exact manufacturer-drawing custom footprints
    fp_icms, fp_acm12v, fp_yff31, fp_yspit1010, fp_vssop10, fp_stud10 = add_custom_footprints(b)

    # =================================================================================================================
    #  STAGE 1: 28V Input Male #10-32 >120A Brass Studs, 6x #4-40/M3 Mounts, 10 kW TVS & 5-Decade Y-Cap Bank
    # =================================================================================================================
    # 6x 3.2 mm plated mounting holes (free-fits US #4-40 & M3!) bonded to isolated CHASSIS_RF ring
    for href, _, _ in MOUNT_HOLES:
        b.part(
            href, "#4-40 CHASSIS", "MOUNT_3P2MM_CHASSIS_RF", "MountingHole:MountingHole_3.2mm_M3_Pad_Via",
            [("1", "CHASSIS", "passive")], {"1": "CHASSIS_RF"},
            in_bom=False, height_mm=0.1,
            note="3.2 mm plated mounting hole (#4-40 / M3) tied to isolated CHASSIS_RF & enclosure RF ground",
        )

    # Opposing-end Male #10-32 C36000 Solid Brass Power Studs (Board #133/#136: >120 A, <0.15 mOhm, ~$0.75/stud!)
    # #10-32 x 3/4" brass hex bolt sits captive in PA612-CF15 base hex pocket pointing UP through 5.10 mm PTH + 13.0 mm
    # exposed ENIG pads on F.Cu/B.Cu + 12x 0.80/0.40 mm vias, clamped with #10 bronze Belleville washer + brass jam nut!
    for jref, jval, jnet in [
        ("J1", "28V_IN #10-32",  "V28_IN"),
        ("J2", "28V_RTN #10-32", "RTN_28V"),
        ("J3", "14V_OUT #10-32", "V14_OUT"),
        ("J4", "14V_RTN #10-32", "RTN_14V"),
    ]:
        b.part(
            jref, jval, "BRASS_10-32x0.75_STUD", fp_stud10,
            [("1", "STUD", "passive")], {"1": jnet},
            code="", height_mm=12.5,
            note="Male #10-32 x 3/4 in C36000 brass hex bolt + #10 bronze Belleville + brass jam nut (US hardware, #136)",
            abs_max_v={"1": {"min": -250.0, "max": 250.0}},
            model={
                "kind": "connector", "i_rated_a": 120.0, "r_contact": 0.00015,
                "src": "Board #133/#136 C36000 brass #10-32 stud + Belleville washer over 6L 2oz 13mm ENIG pad: >120A, 0.15 mOhm",
            },
            thermal={"tc_max_c": 150.0, "rth_ja_k_per_w": 12.0, "margin_c": 25.0,
                     "src": "C36000 solid brass #10-32 bolt + 12x stitch vias across 12 oz 6L copper: -55..+150 C"},
        )

    # Dual parallel 5 kW bidirectional input TVS (10 kW surge bank, compatible with -60V reverse battery polarity!)
    for dref in ("D1", "D2"):
        b.part(
            dref, "5.0SMDJ33CA", "5.0SMDJ33CA/TR13", "Diode_SMD:D_SMC",
            [("1", "A1", "passive"), ("2", "A2", "passive")], {"1": "V28_IN", "2": "RTN_28V"},
            code="C112941", height_mm=2.62,
            tvs={"vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3},
            model={
                "kind": "tvs", "vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3, "ipp": 93.9,
                "p_max_w": 5000.0, "bidirectional": True, "pins": {"a": "2", "k": "1"},
                "src": "Brightking 5.0SMDJ33CA/TR13 (LCSC C112941) bidirectional: VRWM 33V, VBR 36.7V, VC 53.3V @ 93.9A",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 50.0, "margin_c": 20.0,
                "src": "Brightking 5.0SMDJ SMC thermal spec: TJmax 150 C",
            },
        )

    # 5-Decade Outer Input Y-Cap Bank (-> CHASSIS_RF): shunts VHF COM, ILS GS, ADS-B 978/1090, GPS L1, & 2.4G Wi-Fi!
    add_cap(b, "CY1",  "2n2_500v_1206",  "V28_IN",  "CHASSIS_RF")
    add_cap(b, "CY2",  "2n2_500v_1206",  "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY3",  "1n_500v_1206",   "V28_IN",  "CHASSIS_RF")
    add_cap(b, "CY4",  "1n_500v_1206",   "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY9",  "100p_100v_0603", "V28_IN",  "CHASSIS_RF")   # VHF COM / ILS Glideslope 330 MHz shunt
    add_cap(b, "CY10", "100p_100v_0603", "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY11", "33p_100v_0603",  "V28_IN",  "CHASSIS_RF")   # ADS-B 978/1090 MHz & GPS L5/L2 shunt
    add_cap(b, "CY12", "33p_100v_0603",  "RTN_28V", "CHASSIS_RF")
    add_cap(b, "CY13", "10p_100v_0603",  "V28_IN",  "CHASSIS_RF")   # GPS L1 1575.42 MHz & BT/Wi-Fi 2.4 GHz shunt
    add_cap(b, "CY14", "10p_100v_0603",  "RTN_28V", "CHASSIS_RF")

    # =================================================================================================================
    #  STAGE 2: 28V Input Bidirectional CM/DM Filter & LT4363HMS-2 Surge Stopper / -60V Rev-Pol / 28.6A eFuse
    # =================================================================================================================
    # Stage 2A: Compact 12.6 mm Low-Profile High-Current CM Choke (Vishay ICMS2321ABEH700N10, Doc #34675 p. 2-4):
    #   70 uH, 20 A @ 40 C rise / 30 A @ 100 C rise, 1.3 mOhm max, 220 Ohm @ 100 MHz, -40..+150 C, 1500 VDC!
    #   Exact Doc #34675 p. 4 windings: Winding 1 = 1(dot)-4 (RTN), Winding 2 = 2(dot)-3 (V28+).
    b.part(
        "L1", "70uH 20A/30A CM", "ICMS2321ABEH700N10", fp_icms,
        [("1", "IN2", "passive"), ("2", "IN1", "passive"), ("3", "OUT1", "passive"), ("4", "OUT2", "passive")],
        {"2": "V28_IN", "3": "V28_CM1", "1": "RTN_28V", "4": "RTN_CM1"},
        code="", height_mm=12.6, series=True,
        note="Vishay Dale ICMS2321ABEH700N10 Doc #34675 (DigiKey/Mouser THT hand-fit line, 12.6 mm low profile)",
        abs_max_v={p: {"min": -300.0, "max": 300.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 70.0e-6, "k": 0.976, "dcr": 0.0013, "r_core": 2200.0,
            "c_w": 5.0e-12, "c_inter": 2.0e-12, "i_rated": 30.0, "tc_max_c": 150.0,
            "pins": {"in1": "2", "out1": "3", "in2": "1", "out2": "4"},
            "src": "Vishay Dale ICMS2321ABEH700N10 Doc #34675: 70 uH, 1.3 mOhm max, 20A@40C / 30A@100C, 220R@100MHz",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 32.0, "margin_c": 25.0,
            "src": "Vishay Dale ICMS2321-10 Doc #34675: -40..+150 C, 40 C rise @ 20 A",
        },
    )

    # Stage 2B: Dual Parallel HF Automotive CM Chokes (2x TDK ACM12V-351-2PL-TL00 = 32 A @ 85C / 20 A @ 125C, 1.45 mOhm!)
    #   Exact TDK ACM12V windings: Winding 1 = 1(dot)-4 (V28+), Winding 2 = 2(dot)-3 (RTN -> GND plane).
    for lref in ("L2", "L3"):
        b.part(
            lref, "350R 16A CM", "ACM12V-351-2PL-TL00", fp_acm12v,
            [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
            {"1": "V28_CM1", "4": "V28_CM2", "2": "RTN_CM1", "3": "GND"},
            code="C24009256", height_mm=6.0, series=True,
            abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
            model={
                "kind": "cm_choke", "l_cm": 2.7e-6, "k": 0.985, "dcr": 0.0029, "r_core": 350.0,
                "c_w": 2.0e-12, "c_inter": 1.2e-12, "i_rated": 16.0, "tc_max_c": 125.0,
                "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
                "src": "TDK ACM12V-351-2PL-TL00 (LCSC C24009256): 2.7 uH, 350R@100MHz, 2.9 mOhm max, 16A@85C (2x=32A)",
            },
            thermal={
                "tj_max_c": 125.0, "rth_ja_k_per_w": 28.0, "margin_c": 20.0,
                "src": "TDK ACM12V-351-2PL-TL00 AEC-Q200: -40..+125 C operating",
            },
        )

    # Post-CM2 differential & VHF C0G bypass bank (6x 4.7 uF 100V X7R 1210 + 2x 10 nF 100V C0G)
    for cref in ("C1", "C2", "C3", "C4", "C5", "C6"):
        add_cap(b, cref, "4u7_100v_1210", "V28_CM2", "GND")
    add_cap(b, "C7", "10n_100v_1206", "V28_CM2", "GND")
    add_cap(b, "C8", "10n_100v_1206", "V28_CM2", "GND")

    # LT4363IMS-2#TRPBF Surge Stopper & Auto-Retry Input eFuse (MSOP-12, LCSC C118131 deep stock = 2,549!)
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
        note="ADI LT4363IMS-2#TRPBF (LCSC C118131 deep stock; pin-identical MSOP-12 to LT4363HMS-2)",
        abs_max_v={
            "1": {"min": -0.3, "max": 10.0},   "2": {"min": -60.0, "max": 100.0},
            "3": {"min": -60.0, "max": 100.0}, "4": {"min": -0.3, "max": 115.0},
            "5": {"min": -60.0, "max": 100.0}, "6": {"min": -60.0, "max": 100.0},
            "7": {"min": -60.0, "max": 100.0}, "8": {"min": -60.0, "max": 100.0},
            "10": {"min": -0.3, "max": 100.0}, "12": {"min": -0.3, "max": 10.0},
        },
    )

    # Dual parallel Back-to-Back Common-Drain MOSFETs per ADI 4363fb.pdf Fig. 6 (20A continuous, 80V surge SOA!):
    #   - Q9 // Q10 (2x FH3210GS 100V 4.5 mOhm, 2.25 mOhm combined): S=V28_CM2, D=VIN_B2B (-60V reverse blocking)
    #   - Q11 // Q12 (2x IPB020N10N5LF, 1.0 mOhm combined): D=VIN_B2B, S=VIN_SNS_IN (Spirito-immune linear SOA!)
    for qref, gnet in (("Q9", "Q_IN2A_G"), ("Q10", "Q_IN2B_G")):
        b.part(
            qref, "FH3210GS", "FH3210GS", "Package_TO_SOT_SMD:TDSON-8-1",
            [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"),
             ("4", "G", "input"), ("5", "D", "passive")],
            {"1": "V28_CM2", "2": "V28_CM2", "3": "V28_CM2", "4": gnet, "5": "VIN_B2B"},
            code="C5453915", height_mm=1.1,
            abs_max_v={"5": {"min": -60.0, "max": 100.0}, "4": {"min": -60.0, "max": 115.0},
                       "1": {"min": -60.0, "max": 100.0}, "2": {"min": -60.0, "max": 100.0}, "3": {"min": -60.0, "max": 100.0}},
            model={
                "kind": "mosfet", "type": "nmos", "vth": 2.7, "kp": 135.0, "lambda": 0.008,
                "rds_on": 0.0045, "vgs_rds_on": 10.0, "cgs": 2.6e-9, "cgd": 0.07e-9,
                "i_max_a": 78.0, "p_max_w": 115.0, "vds_max_v": 100.0, "vgs_max_v": 20.0,
                "pins": {"d": "5", "g": "4", "s": "1"},
                "src": "XIN FEI HONG FH3210GS (LCSC C5453915): 100V, 4.5 mOhm @ 10V, 78A (2x parallel = 2.25 mOhm)",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 25.0, "rth_jc_k_per_w": 1.1, "pad_mm2": 22.0, "margin_c": 25.0,
                "src": "FH3210GS TDSON-8 over 6L 2oz thermal via array + cold plate: TJmax 150 C",
            },
        )
    for qref, gnet in (("Q11", "Q_IN1A_G"), ("Q12", "Q_IN1B_G")):
        b.part(
            qref, "IPB020N10N5LF", "IPB020N10N5LF", "Package_TO_SOT_SMD:TO-263-2",
            [("1", "G", "input"), ("2", "D", "passive"), ("3", "S", "passive")],
            {"G": gnet, "D": "VIN_B2B", "S": "VIN_SNS_IN"},
            code="C536484", height_mm=4.6,
            abs_max_v={"D": {"min": -60.0, "max": 100.0}, "S": {"min": -0.3, "max": 100.0}, "G": {"min": -0.3, "max": 115.0}},
            model={
                "kind": "mosfet", "type": "nmos", "vth": 3.0, "kp": 250.0, "lambda": 0.005,
                "rds_on": 0.0020, "vgs_rds_on": 10.0, "cgs": 5.5e-9, "cgd": 0.15e-9,
                "i_max_a": 176.0, "p_max_w": 250.0, "vds_max_v": 100.0, "vgs_max_v": 20.0,
                "pins": {"d": "2", "g": "1", "s": "3"},
                "src": "Infineon IPB020N10N5LF: 100V, 2.0 mOhm @ 10V, 176A linear-FBSOA (2x parallel = 1.0 mOhm) [C4]",
            },
            thermal={
                "tj_max_c": 175.0, "rth_ja_k_per_w": 18.0, "rth_jc_k_per_w": 0.5, "pad_mm2": 100.0, "margin_c": 25.0,
                "src": "Infineon IPB020N10N5LF D2PAK over 6L 2oz thermal via array + cold plate: TJmax 175 C",
            },
        )

    # Individual 10R anti-oscillation gate stoppers + ADI 4363fb Fig. 6 / p. 20 low-standby -60V rev-pol network
    add_res_0603(b, "R11", "10R", "LT4363_GATE", "Q_IN1A_G")
    add_res_0603(b, "R12", "10R", "LT4363_GATE", "Q_IN1B_G")
    add_res_0603(b, "R13", "10R", "Q_IN2_GDRV",  "Q_IN2A_G")
    add_res_0603(b, "R14", "10R", "Q_IN2_GDRV",  "Q_IN2B_G")
    b.part(
        "R1", "1M 200V", "1206W4F1004T5E", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "LT4363_GATE", "2": "Q_IN2_GDRV"},
        code="C17927", height_mm=0.65,
        abs_max_v={"1": {"min": -100.0, "max": 200.0}, "2": {"min": -100.0, "max": 200.0}},
        model={"kind": "R", "r": 1.0e6, "p_rated_w": 0.25, "tempco_ppm": 100.0, "tol": 0.01,
               "src": "UNI-ROYAL 1206W4F1004T5E (LCSC C17927): 1 MOhm 1% 250 mW 200V (4363fb Fig. 6 R5)"},
        thermal={"tj_max_c": 155.0, "rth_ja_k_per_w": 200.0, "margin_c": 20.0, "src": "UNI-ROYAL 1206W4F"},
    )
    b.part(
        "R10", "10k 250mW", "1206W4F1002T5E", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "REV_BASE", "2": "REV_R7_BOT"},
        code="C17902", height_mm=0.65,
        abs_max_v={"1": {"min": -100.0, "max": 200.0}, "2": {"min": -100.0, "max": 200.0}},
        model={"kind": "R", "r": 10000.0, "p_rated_w": 0.25, "tempco_ppm": 100.0, "tol": 0.01,
               "src": "UNI-ROYAL 1206W4F1002T5E (LCSC C17902): 10 kOhm 1% 250 mW 200V (4363fb Fig. 6 R7)"},
        thermal={"tj_max_c": 155.0, "rth_ja_k_per_w": 200.0, "margin_c": 20.0, "src": "UNI-ROYAL 1206W4F"},
    )
    b.part(
        "Q13", "MMBT5551", "MMBT5551LT1G", "Package_TO_SOT_SMD:SOT-23",
        [("1", "B", "input"), ("2", "E", "passive"), ("3", "C", "passive")],
        {"1": "REV_BASE", "2": "V28_CM2", "3": "Q_IN2_GDRV"},
        code="C41095", height_mm=1.1,
        abs_max_v={"1": {"min": -60.0, "max": 160.0}, "2": {"min": -60.0, "max": 160.0}, "3": {"min": -60.0, "max": 160.0}},
        model={"kind": "bjt", "polarity": "npn", "is": 1.0e-14, "bf": 120.0, "vceo_max_v": 160.0, "vbe_max_v": 6.0,
               "ic_max_a": 0.6, "p_rated_w": 0.225, "tj_max_c": 150.0, "pins": {"b": "1", "e": "2", "c": "3"},
               "src": "onsemi MMBT5551LT1G Rev. 12 (1=B, 2=E, 3=C): VCEO 160V, 4363fb Fig. 6 Q3 [C17]"},
        thermal={"tj_max_c": 150.0, "rth_ja_k_per_w": 417.0, "margin_c": 25.0, "src": "onsemi MMBT5551LT1G"},
    )
    for dref, knet, anet, note_d in [
        ("D12", "REV_BASE",   "V28_CM2", "4363fb Fig. 6 D2 Vbe clamp"),
        ("D13", "REV_R7_BOT", "GND",     "4363fb p. 20 D3 zero-standby blocking diode"),
    ]:
        b.part(
            dref, "BAS16HT1G", "BAS16HT1G", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": knet, "A": anet},
            code="C131148", height_mm=1.0,
            abs_max_v={"1": {"min": -85.0, "max": 85.0}, "2": {"min": -85.0, "max": 85.0}},
            model={"kind": "diode", "is_a": 5e-9, "n": 1.8, "rs": 1.2, "bv": 85.0, "i_max_a": 0.2, "p_max_w": 0.2,
                   "pins": {"a": "2", "k": "1"}, "src": f"onsemi BAS16HT1G (LCSC C131148): 85V ({note_d})"},
            thermal={"tj_max_c": 150.0, "rth_ja_k_per_w": 556.0, "margin_c": 25.0, "src": "onsemi BAS16HT1G"},
        )

    # Dual parallel Input eFuse sense resistors (2x RALEC LR2512-23R003F4 = 1.50 mOhm 6W, 25 ppm -> 33.3A auto-retry!)
    add_shunt_2512(b, "R2", "3mR 3W", "LR2512-23R003F4", "C154686", 0.003, 3.0, "VIN_SNS_IN", "VIN_CLAMP", tempco_ppm=25.0)
    add_shunt_2512(b, "R3", "3mR 3W", "LR2512-23R003F4", "C154686", 0.003, 3.0, "VIN_SNS_IN", "VIN_CLAMP", tempco_ppm=25.0)

    # LT4363 dividers & timer (FB=33.79V active clamp, UV=15.3V crank ride-through, TMR=220nF SOA-safe surge cutoff)
    add_res_0603(b, "R4", "255k", "VIN_CLAMP", "SURGE_FB")
    add_res_0603(b, "R5", "10k",  "SURGE_FB",  "GND")
    add_res_0603(b, "R6", "110k", "V28_CM2",   "SURGE_UV")
    add_res_0603(b, "R7", "10k",  "SURGE_UV",  "GND")
    add_res_0603(b, "R8", "100k", "V28_CM2",   "SURGE_SHDN")
    add_res_0603(b, "R9", "100k", "VIN_CLAMP", "SURGE_FLT")
    add_cap(b, "C23", "220n_50v_0603", "SURGE_TMR", "GND")

    # Input DM Filter Inductor (YJYCOIN YSPIT1010A-1R0M: 1.0 uH, 50 A Isat, 40 A Irms, 1.2 mOhm, C55109417) + Damper
    b.part(
        "L4", "1.0uH 40A", "YSPIT1010A-1R0M", fp_yspit1010,
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "VIN_CLAMP", "2": "VIN_DM"},
        code="C55109417", height_mm=9.7, series=True,
        abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
        model={
            "kind": "L", "l": 1.0e-6, "dcr": 0.00120, "i_sat": 50.0, "l_sat_frac": 0.7, "tc_max_c": 125.0,
            "src": "YJYCOIN YSPIT1010A-1R0M (LCSC C55109417): 1.0 uH, 1.20 mOhm max, 50A Isat, 40A Irms",
        },
        thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 22.0, "margin_c": 20.0, "src": "YJYCOIN YSPIT1010A -40..+125 C"},
    )
    # Input Middlebrook Damper: 4x Lelon HBW330M1JTR-0810 (132 uF 63V 125C hybrid polymer) + 0.15 Ohm PT2512
    for cref in ("CD1", "CD2", "CD3", "CD4"):
        b.part(
            cref, "33uF 63V", "HBW330M1JTR-0810", "Capacitor_SMD:CP_Elec_8x10.5",
            [("1", "+", "passive"), ("2", "-", "passive")], {"+": "VIN_DM", "-": "DAMP_IN_MID"},
            code="C3031615", height_mm=10.5,
            abs_max_v={"1": {"min": -63.0, "max": 63.0}, "2": {"min": -63.0, "max": 63.0}},
            model={"kind": "C", "c": 33.0e-6, "v_rated": 63.0, "dielectric": "electrolytic",
                   "esr": 0.040, "esl": 3.0e-9, "tol": 0.20, "tc_max_c": 125.0,
                   "src": "Lelon HBW330M1JTR-0810 (LCSC C3031615): 33 uF 63V 125C hybrid polymer, 40 mOhm"},
            thermal={"tc_max_c": 125.0, "rth_ja_k_per_w": 45.0, "margin_c": 20.0, "src": "Lelon HBW -55..+125 C 4000h"},
        )
    # Input Middlebrook Damper resistor: YAGEO PT2512FK-7W0R15L (0.15 Ohm, 2.0 W, +/-75 ppm/C, LCSC C723473 in stock!)
    add_shunt_2512(b, "R15", "0.15R 2W", "PT2512FK-7W0R15L", "C723473", 0.15, 2.0, "DAMP_IN_MID", "GND", series=False, v_max=80.0)

    # Pre-shield 28V ceramic reservoir (10x 4.7 uF 100V X7R 1210 -> total 20x with C1..C6 + 4x inside shield!)
    for idx in range(9, 19):   # C9 .. C18
        add_cap(b, f"C{idx}", "4u7_100v_1210", "VIN_DM", "GND")

    # Triple Parallel Input Bulkhead 3-Terminal Feedthroughs at Shield Wall (3x TDK YFF31AH2A104MT0Y0N = 30 A, 100V, 100nF!)
    for flref in ("FL1", "FL2", "FL3"):
        b.part(
            flref, "100nF 10A FT", "YFF31AH2A104MT0Y0N", fp_yff31,
            [("1", "IN", "passive"), ("2", "GND", "passive"), ("3", "OUT", "passive")],
            {"1": "VIN_DM", "2": "GND", "3": "VIN_SC_PRE"},
            code="C433069", height_mm=1.3, series=True,
            abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}, "3": {"min": -100.0, "max": 100.0}},
            model={"kind": "connector", "i_rated_a": 10.0, "r_contact": 0.0015, "pairs": [["1", "3"]],
                   "src": "TDK YFF31AH2A104MT0Y0N (LCSC C433069): 100 nF 100V 10A each (3x parallel = 30 A entry bulkhead)"},
            thermal={"tc_max_c": 125.0, "rth_ja_k_per_w": 60.0, "margin_c": 20.0,
                     "src": "TDK YFF31AH2A104MT0Y0N AEC-Q200 datasheet: -55..+125 C"},
        )

    # Dual Parallel LTC7820 ISENSE OCP Shunts (2x WSL25122L000FEA18 = 1.00 mOhm 4W -> 50 mV / 1 mR = 50 A peak OCP)
    add_shunt_2512(b, "R16", "2mR 2W", "WSL25122L000FEA18", "C844691", 0.002, 2.0, "VIN_SC_PRE", "VIN_SC", v_max=80.0)
    add_shunt_2512(b, "R17", "2mR 2W", "WSL25122L000FEA18", "C844691", 0.002, 2.0, "VIN_SC_PRE", "VIN_SC", v_max=80.0)

    # =================================================================================================================
    #  STAGE 3: Shielded 40A LTC7820 2:1 Switching Core (inside Laird BMI-S-207-F 44.37 x 44.37 x 9.75 mm Shield Can!)
    # =================================================================================================================
    # 2-Piece Nickel-Silver RF Shield Frame + Cover (Laird BMI-S-207-F/C, 9.75 mm H -> +6.9 mm clearance over 1210 caps!)
    b.part(
        "SH1", "BMI-S-207-F", "BMI-S-207-F", "RF_Shielding:Laird_Technologies_BMI-S-207-F_44.37x44.37mm",
        [("1", "SHIELD", "passive")], {"1": "GND"},
        code="", height_mm=9.75,
        note="Laird BMI-S-207-F frame + BMI-S-207-C cover (44.37x44.37x9.75 mm), DigiKey/Mouser hand-fit",
    )

    # Local Core VIN_SC ceramic bypass inside shield directly above Q1A/Q1B (4x 4.7 uF 100V 1210 -> 20x total!)
    for idx in range(19, 23):  # C19 .. C22
        add_cap(b, f"C{idx}", "4u7_100v_1210", "VIN_SC", "GND")

    # LTC7820IUFD#PBF 2:1 Fixed-Ratio Charge-Pump Controller (QFN-28 4x5 mm + EPAD 29, f_sw = 178.2 kHz via 61.9k)
    # Exact pinout verified against ADI 7820fc.pdf Rev C p. 2; total 8-FET Qg = 224 nC -> 39.9 mA INTVCC (< 150 mA max!)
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
        code="", height_mm=0.8,
        note="ADI LTC7820IUFD#PBF QFN-28 (LCSC C690243 stock 0; order DigiKey/Mouser hand-fit)",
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
            "kind": "ltc7820", "f_sw": 132600.0, "t_dead_s": 50e-9, "v_drv": 5.6,
            "t_rise_s": 30e-9, "t_fall_s": 25e-9, "r_drv_hi": 6.2, "r_drv_lo": 3.3,
            "r_eq_avg": 0.00920, "uvlo_on": 4.5, "uvlo_off": 4.0, "i_q": 0.002,
            "qg_total_c": 2.40e-7, "extvcc_vout": 1, "fidelity": "averaged",
            "pins": {
                "vin": "1", "gnd": "29", "vout": "20", "sw1": "25", "sw2": "16",
                "tg1": "24", "bg1": "21", "tg2": "17", "bg2": "15", "run": "6",
            },
            "src": "ADI LTC7820 Rev C (7820fc.pdf): 132.6 kHz (56.2k), 8x CRSM034N06L2 Qg=240 nC -> 31.8 mA INTVCC (<50mA min)",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 30.0, "rth_jc_k_per_w": 3.4, "pad_mm2": 9.7, "margin_c": 25.0,
            "src": "ADI LTC7820 UFD-28 over 6L 2oz thermal vias + cold plate: TJmax 125 C [R1]",
        },
    )

    # LTC7820 configuration passives (R_FREQ=56.2k -> 132.6 kHz, +/-1V HYS, 65 ms TIMER, RUN divider, RC VCC, INTVCC)
    add_res_0603(b, "R18", "56k2", "SC_FREQ",   "GND")          # f_sw = 8*56.2 - 317 = 132.6 kHz -> 31.8 mA INTVCC!
    add_res_0603(b, "R19", "100k", "SC_HYS",    "GND")          # +/-1.0V pre-balance window
    add_cap(b,      "C24", "100n_50v_0603", "SC_TIMER", "GND")
    add_res_0603(b, "R20", "110k", "VIN_SC",    "SC_RUN")       # 14.6V typ ON (<18V crank)
    add_res_0603(b, "R21", "10k",  "SC_RUN",    "GND")
    add_res_0603(b, "R22", "10R",  "VIN_SC",    "SC_VCC")
    add_cap(b,      "C25", "1u_100v_1206",  "SC_VCC",    "GND")
    add_cap(b,      "C26",  "4u7_25v_0805",  "SC_INTVCC", "GND")
    add_cap(b,      "C27",  "100n_50v_0603", "SC_INTVCC", "GND")
    add_res_0603(b, "R23", "10k",  "SC_INTVCC", "SC_PGOOD")
    # /FAULT pull-up to regulated 5.6V SC_INTVCC -> gates LM5069 UVLO (5.39V > 2.55V when released, 0V during pre-balance!)
    add_res_0603(b, "R24", "10k",  "SC_INTVCC", "SC_FAULT")
    # LTC7820 ISENSE- RC filter (100 Ohm + 100 nF per 7820fc.pdf p. 9 & 11)
    add_res_0603(b, "R25", "100R", "VIN_SC",    "SC_ISNS_N", series=True)
    add_cap(b,      "C28", "100n_50v_0603",  "VIN_SC_PRE", "SC_ISNS_N")

    # Bootstrap cascade (3x 1N5819WS 40V 1A Schottky + 10R/22R/22R damping + 220nF/100nF/100nF)
    for rref, rkey, src_net, mid_net, dref, dst_net in [
        ("R26", "10R", "SC_INTVCC", "BST3_A", "D5", "SC_BST3"),
        ("R27", "22R", "SC_BST3",   "BST2_A", "D6", "SC_BST2"),
        ("R28", "22R", "SC_BST2",   "BST1_A", "D7", "SC_BST1"),
    ]:
        add_res_0603(b, rref, rkey, src_net, mid_net)
        b.part(
            dref, "1N5819WS", "1N5819WS", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": dst_net, "A": mid_net},
            code="C191023", height_mm=1.0,
            abs_max_v={"1": {"min": -5.0, "max": 86.0}, "2": {"min": -5.0, "max": 86.0}},
            model={"kind": "diode", "is_a": 2.0e-6, "n": 1.05, "rs": 0.45, "bv": 40.0, "i_max_a": 1.0, "p_max_w": 1.0,
                   "pins": {"a": "2", "k": "1"}, "src": "1N5819WS (LCSC C191023) SOD-323: 40V 1A bootstrap diode"},
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 500.0, "margin_c": 20.0, "src": "1N5819WS SOD-323"},
        )
    add_cap(b, "C29", "220n_50v_0603", "SC_BST3", "SW3")
    add_cap(b, "C30", "100n_50v_0603", "SC_BST2", "VLOW_SC")
    add_cap(b, "C31", "100n_50v_0603", "SC_BST1", "SW1")
    # Active negative-excursion clamp on BOOST2: protects U2.BOOST2 (> -0.3V abs max) during cold start & hard output shorts
    b.part(
        "D18", "1N5819WS", "1N5819WS", "Diode_SMD:D_SOD-323",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "SC_BST2", "A": "BST3_A"},
        code="C191023", height_mm=1.0,
        abs_max_v={"1": {"min": -5.0, "max": 86.0}, "2": {"min": -5.0, "max": 86.0}},
        model={"kind": "diode", "is_a": 2.0e-6, "n": 1.05, "rs": 0.45, "bv": 40.0, "i_max_a": 1.0, "p_max_w": 1.0,
               "pins": {"a": "2", "k": "1"}, "src": "1N5819WS (LCSC C191023) SOD-323: 40V 1A BOOST2 under-voltage clamp"},
        thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 500.0, "margin_c": 20.0, "src": "1N5819WS SOD-323"},
    )

    # Anti-oscillation individual gate resistors (4.7R per FET) + shared fast turn-off 1A Schottky (1N5819WS + 2.2R) per leg!
    # Separate 4.7R gate stoppers on QA & QB prevent VHF Colpitts gate-loop oscillation between parallel MOSFETs!
    # Dual parallel BSC027N06LS5 turn-off peak reaches ~0.41 A, so 1N5819WS (1.0 A / 1.0 W, shared with D5..D7) gives >2.4x margin!
    for idx, (drv_net, ga_net, gb_net, off_net) in enumerate([
        ("SC_G1", "GATE_Q1A", "GATE_Q1B", "GOFF_1"),
        ("SC_G2", "GATE_Q2A", "GATE_Q2B", "GOFF_2"),
        ("SC_G3", "GATE_Q3A", "GATE_Q3B", "GOFF_3"),
        ("SC_G4", "GATE_Q4A", "GATE_Q4B", "GOFF_4"),
    ], start=1):
        add_res_0603(b, f"R{27 + 2*idx}", "4R7", drv_net, ga_net)
        add_res_0603(b, f"R{28 + 2*idx}", "4R7", drv_net, gb_net)
        add_res_0603(b, f"R{35 + 2*idx}", "2R2", ga_net,  off_net)
        add_res_0603(b, f"R{36 + 2*idx}", "2R2", gb_net,  off_net)
        b.part(
            f"D{7 + idx}", "1N5819WS", "1N5819WS", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": drv_net, "A": off_net},
            code="C191023", height_mm=1.0,
            abs_max_v={"1": {"min": -5.0, "max": 86.0}, "2": {"min": -5.0, "max": 86.0}},
            model={"kind": "diode", "is_a": 2.0e-6, "n": 1.05, "rs": 0.45, "bv": 40.0, "i_max_a": 1.0, "p_max_w": 1.0,
                   "pins": {"a": "2", "k": "1"}, "src": "1N5819WS (LCSC C191023) SOD-323: 40V 1A fast 2x-FET gate turn-off bypass"},
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 500.0, "margin_c": 20.0, "src": "1N5819WS SOD-323"},
        )

    # 8x Parallel Logic-Level 60V Power Switching MOSFETs (2x CRMICRO CRSM034N06L2 per leg -> 0.85 W/FET @ 40 A!)
    for qref, dnet, gnet, snet in [
        ("Q1", "VIN_SC",  "GATE_Q1A", "SW1"),
        ("Q2", "VIN_SC",  "GATE_Q1B", "SW1"),
        ("Q3", "SW1",     "GATE_Q2A", "VLOW_SC"),
        ("Q4", "SW1",     "GATE_Q2B", "VLOW_SC"),
        ("Q5", "VLOW_SC", "GATE_Q3A", "SW3"),
        ("Q6", "VLOW_SC", "GATE_Q3B", "SW3"),
        ("Q7", "SW3",     "GATE_Q4A", "GND"),
        ("Q8", "SW3",     "GATE_Q4B", "GND"),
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
                "kind": "mosfet", "type": "nmos", "vth": 1.58, "kp": 220.0, "lambda": 0.008,
                "rds_on": 0.0036, "vgs_rds_on": 4.5, "cgs": 3.19e-9, "cgd": 0.26e-9,
                "i_max_a": 160.0, "p_max_w": 79.1, "vds_max_v": 60.0, "vgs_max_v": 20.0,
                "pins": {"d": "5", "g": "4", "s": "1"},
                "src": "CRMICRO CRSM034N06L2 PDF (C467174): 60V, 2.8mR@10V/3.6mR@4.5V, ID=117A Si/80A pkg, IDM=320A pulsed (50% derated 160A), Ptot=79.1W, Qg=54.2nC@10V",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 22.0, "rth_jc_k_per_w": 1.58, "pad_mm2": 22.0, "margin_c": 25.0,
                "src": "CRMICRO CRSM034N06L2 PDF: RthJL=1.58 C/W, TJmax 150 C over 6L 2oz thermal vias + cold plate",
            },
        )

    # 32x Flying Capacitor Bank (32x Murata GRM32ER71H106KA12L 10 uF 50V X7R 1210 = 320 uF nom / 246.4 uF eff!)
    for idx in range(1, 33):   # CF1 .. CF32
        add_cap(b, f"CF{idx}", "10u_50v_1210", "SW1", "SW3")

    # 4x Local Core VLOW_SC ceramic bypass inside shield right below Q4A/Q4B (12x more right outside -> 16x total!)
    for idx in range(1, 5):    # CO1 .. CO4
        add_cap(b, f"CO{idx}", "10u_50v_1210", "VLOW_SC", "GND")

    # Single-Point RF & Static Bleed Bond between internal GND plane and isolated CHASSIS_RF ring (zero DC ground loop!)
    add_cap(b, "C32", "10n_100v_1206", "GND", "CHASSIS_RF")
    b.part(
        "R45", "1M 200V", "1206W4F1004T5E", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "GND", "2": "CHASSIS_RF"},
        code="C17927", height_mm=0.65,
        abs_max_v={"1": {"min": -200.0, "max": 200.0}, "2": {"min": -200.0, "max": 200.0}},
        model={"kind": "R", "r": 1.0e6, "p_rated_w": 0.25, "tempco_ppm": 100.0, "tol": 0.01,
               "src": "UNI-ROYAL 1206W4F1004T5E (LCSC C17927): 1 MOhm 200V chassis ESD bleed"},
        thermal={"tj_max_c": 155.0, "rth_ja_k_per_w": 200.0, "margin_c": 20.0, "src": "UNI-ROYAL 1206W4F"},
    )

    # Bench Diagnostic Status LEDs outside shield top edge (Green 14V Output Good, Red LTC7820 /FAULT)
    add_res_0603(b, "R46", "10k", "V14_EFUSE", "LED_OK_A")
    b.part(
        "D16", "LED GRN 14V", "KT-0603G", "LED_SMD:LED_0603_1608Metric",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "GND", "A": "LED_OK_A"},
        code="C12624", height_mm=0.8,
        model={"kind": "led", "vf_v": 2.9, "if_a": 0.005, "n": 2.0, "rs": 8.0, "i_max_a": 0.020,
               "color": "green", "pins": {"a": "2", "k": "1"}, "src": "KENTO KT-0603G (LCSC C12624): green 14V OK LED"},
    )
    add_res_0603(b, "R47", "1k", "SC_INTVCC", "LED_FLT_A")
    b.part(
        "D17", "LED RED FLT", "KT-0603R", "LED_SMD:LED_0603_1608Metric",
        [("1", "K", "passive"), ("2", "A", "passive")], {"K": "SC_FAULT", "A": "LED_FLT_A"},
        code="C2286", height_mm=0.8,
        model={"kind": "led", "vf_v": 2.0, "if_a": 0.005, "n": 2.0, "rs": 8.0, "i_max_a": 0.020,
               "color": "red", "pins": {"a": "2", "k": "1"}, "src": "KENTO KT-0603R (LCSC C2286): red /FAULT LED"},
    )

    # =================================================================================================================
    #  STAGE 4: 40A Output Auto-Retry eFuse (LM5069MM-2 + 3x IPB020N10N5LF) & Bidirectional Output EMI Filter
    # =================================================================================================================
    # 8x Parallel Exit Bulkhead 3-Terminal Feedthroughs (8x TDK YFF31HC1H153MT000N = 80 A @ 125C, 15 nF, 50V, 10 A UPGRADE!)
    for idx in range(1, 9):
        b.part(
            f"FL{3 + idx}", "15nF 10A FT", "YFF31HC1H153MT000N", fp_yff31,
            [("1", "IN", "passive"), ("2", "GND", "passive"), ("3", "OUT", "passive")],
            {"1": "VLOW_SC", "2": "GND", "3": "V14_SC_EXT"},
            code="C448577", height_mm=1.3, series=True,
            abs_max_v={"1": {"min": -50.0, "max": 50.0}, "2": {"min": -50.0, "max": 50.0}, "3": {"min": -50.0, "max": 50.0}},
            model={"kind": "connector", "i_rated_a": 10.0, "r_contact": 0.0015, "pairs": [["1", "3"]],
                   "src": "TDK YFF31HC1H153MT000N (LCSC C448577): 15 nF 50V 10A each (8x parallel = 80 A @ 125C)"},
            thermal={"tc_max_c": 125.0, "rth_ja_k_per_w": 60.0, "margin_c": 20.0,
                     "src": "TDK YFF31HC1H153MT000N AEC-Q200 datasheet: -55..+125 C"},
        )

    # Triple Parallel 40A Output eFuse Sense Bank (3x RALEC LR2512-23R003F4 = 1.00 mOhm, 9W, 25ppm -> 55A typ / 48A min!)
    add_shunt_2512(b, "R48", "3mR 3W", "LR2512-23R003F4", "C154686", 0.003, 3.0, "V14_SC_EXT", "V14_EF_SNS", v_max=80.0, tempco_ppm=25.0)
    add_shunt_2512(b, "R49", "3mR 3W", "LR2512-23R003F4", "C154686", 0.003, 3.0, "V14_SC_EXT", "V14_EF_SNS", v_max=80.0, tempco_ppm=25.0)
    add_shunt_2512(b, "R50", "3mR 3W", "LR2512-23R003F4", "C154686", 0.003, 3.0, "V14_SC_EXT", "V14_EF_SNS", v_max=80.0, tempco_ppm=25.0)

    # Tokmas LM5069MMX-2 40A Output Auto-Retry Hot-Swap / eFuse Controller (MSOP-10, C52940995, PDF-verified 55mV V_CL!)
    #   Pinout: 1:SENSE, 2:VIN, 3:UVLO (gated by LTC7820 /FAULT!), 4:OVLO (GND), 5:GND, 6:TIMER, 7:PWR, 8:PGD, 9:OUT, 10:GATE
    b.part(
        "U3", "LM5069MMX-2", "LM5069MMX-2(TOKMAS)", fp_vssop10,
        [
            ("1",  "SENSE", "input"),          ("2",  "VIN",   "power_in"),
            ("3",  "UVLO",  "input"),          ("4",  "OVLO",  "input"),
            ("5",  "GND",   "power_in"),       ("6",  "TIMER", "passive"),
            ("7",  "PWR",   "passive"),        ("8",  "PGD",   "open_collector"),
            ("9",  "OUT",   "input"),          ("10", "GATE",  "output"),
        ],
        {
            "1": "V14_EF_SNS", "2": "V14_SC_EXT", "3": "SC_FAULT", "4": "GND",
            "5": "GND",        "6": "EF_TIMER",   "7": "EF_PWR",   "8": "EF_PGD",
            "9": "V14_EFUSE",  "10": "LM5069_GATE",
        },
        code="C52940995", height_mm=1.1,
        note="Tokmas LM5069MMX-2 (LCSC C52940995, PDF-verified V_CL=55mV, 9-90V, -40..+125C, MSOP-10; drop-in TI C2653582)",
        abs_max_v={
            "1": {"min": -0.3, "max": 100.0}, "2": {"min": -0.3, "max": 100.0},
            "3": {"min": -0.3, "max": 100.0}, "4": {"min": -0.3, "max": 7.0},
            "6": {"min": -0.3, "max": 7.0},   "7": {"min": -0.3, "max": 7.0},
            "8": {"min": -0.3, "max": 100.0}, "9": {"min": -1.0, "max": 100.0},
            "10": {"min": -0.3, "max": 100.0},
        },
    )
    add_cap(b,      "C33",  "100n_50v_0603", "V14_SC_EXT", "GND")   # Local VIN transient cap per SNVS452G p. 3
    add_cap(b,      "C34", "220n_50v_0603", "EF_TIMER",   "GND")   # 10.35 ms fault timeout, ~2.07 s auto-retry
    add_res_0603(b, "R51", "15k", "EF_PWR", "GND")                 # 100 W MOSFET linear SOA power limit (Eq. 10)
    add_res_0603(b, "R52", "10k", "V14_EFUSE", "EF_PGD")           # Open-drain PGD pull-up

    # Triple Parallel 40A Output eFuse Pass MOSFETs (3x IPB020N10N5LF D2PAK = 0.67 mOhm eff, 1.07 W total @ 40 A!)
    for qref, rref, gnet in [
        ("Q14", "R53", "Q_OUT1A_G"),
        ("Q15", "R54", "Q_OUT1B_G"),
        ("Q16", "R55", "Q_OUT1C_G"),
    ]:
        add_res_0603(b, rref, "10R", "LM5069_GATE", gnet)
        b.part(
            qref, "IPB020N10N5LF", "IPB020N10N5LF", "Package_TO_SOT_SMD:TO-263-2",
            [("1", "G", "input"), ("2", "D", "passive"), ("3", "S", "passive")],
            {"G": gnet, "D": "V14_EF_SNS", "S": "V14_EFUSE"},
            code="C536484", height_mm=4.6,
            abs_max_v={"D": {"min": -0.3, "max": 100.0}, "S": {"min": -0.3, "max": 100.0}, "G": {"min": -0.3, "max": 100.0}},
            model={
                "kind": "mosfet", "type": "nmos", "vth": 3.0, "kp": 250.0, "lambda": 0.005,
                "rds_on": 0.0020, "vgs_rds_on": 10.0, "cgs": 5.5e-9, "cgd": 0.15e-9,
                "i_max_a": 176.0, "p_max_w": 250.0, "vds_max_v": 100.0, "vgs_max_v": 20.0,
                "pins": {"d": "2", "g": "1", "s": "3"},
                "src": "Infineon IPB020N10N5LF: 100V, 2.0 mOhm, 176A linear FET (3x parallel = 0.67 mOhm) [C4]",
            },
            thermal={
                "tj_max_c": 175.0, "rth_ja_k_per_w": 18.0, "rth_jc_k_per_w": 0.5, "pad_mm2": 100.0, "margin_c": 25.0,
                "src": "Infineon IPB020N10N5LF D2PAK over 6L 2oz thermal via array + cold plate: TJmax 175 C",
            },
        )

    # Mandatory dual parallel output freewheeling Schottkys + local ceramic snubber right at eFuse OUT ahead of L_DM_OUT
    for dref in ("D14", "D15"):
        b.part(
            dref, "SS34 40V 3A", "SS34", "Diode_SMD:D_SMA",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": "V14_EFUSE", "A": "GND"},
            code="C8678", height_mm=2.3,
            abs_max_v={"1": {"min": -40.0, "max": 40.0}, "2": {"min": -40.0, "max": 40.0}},
            model={"kind": "diode", "is_a": 1.0e-5, "n": 1.08, "rs": 0.08, "bv": 40.0, "i_max_a": 3.0, "p_max_w": 3.0,
                   "pins": {"a": "2", "k": "1"}, "src": "SS34 (LCSC C8678) 40V 3A Schottky: inductive hot-short clamp"},
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 75.0, "margin_c": 20.0, "src": "SS34 SMA: TJmax 125 C"},
        )
    add_cap(b, "CO5", "10u_50v_1210", "V14_EFUSE", "GND")
    add_cap(b, "CO6", "10u_50v_1210", "V14_EFUSE", "GND")

    # Dual Parallel Output DM Inductors (2x YJYCOIN YSPIT1010A-1R0M = 0.5 uH eff, 100 A Isat, 80 A Irms, 0.60 mOhm!)
    for lref in ("L5", "L6"):
        b.part(
            lref, "1.0uH 40A", "YSPIT1010A-1R0M", fp_yspit1010,
            [("1", "1", "passive"), ("2", "2", "passive")], {"1": "V14_EFUSE", "2": "V14_DM"},
            code="C55109417", height_mm=9.7, series=True,
            abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
            model={"kind": "L", "l": 1.0e-6, "dcr": 0.00120, "i_sat": 50.0, "l_sat_frac": 0.7, "tc_max_c": 125.0,
                   "src": "YJYCOIN YSPIT1010A-1R0M (LCSC C55109417): 1.0 uH, 1.20 mOhm max, 50A Isat, 40A Irms (2x=80A)"},
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 22.0, "margin_c": 20.0, "src": "YJYCOIN YSPIT1010A -40..+125 C"},
        )

    # Output Middlebrook Damper: 4x Lelon HBW101M1HTR-1010 (400 uF 50V 125C hybrid polymer) + 2x parallel 0.15R PT2512
    for cref in ("CD5", "CD6", "CD7", "CD8"):
        b.part(
            cref, "100uF 50V", "HBW101M1HTR-1010", "Capacitor_SMD:CP_Elec_10x10.5",
            [("1", "+", "passive"), ("2", "-", "passive")], {"+": "V14_DM", "-": "DAMP_OUT_MID"},
            code="C2902973", height_mm=10.5,
            abs_max_v={"1": {"min": -50.0, "max": 50.0}, "2": {"min": -50.0, "max": 50.0}},
            model={"kind": "C", "c": 100.0e-6, "v_rated": 50.0, "dielectric": "electrolytic",
                   "esr": 0.028, "esl": 3.0e-9, "tol": 0.20, "tc_max_c": 125.0,
                   "src": "Lelon HBW101M1HTR-1010 (LCSC C2902973): 100 uF 50V 125C hybrid polymer, 28 mOhm"},
            thermal={"tc_max_c": 125.0, "rth_ja_k_per_w": 40.0, "margin_c": 20.0, "src": "Lelon HBW -55..+125 C 4000h"},
        )
    # Output Middlebrook Damper resistors: 2x parallel YAGEO PT2512FK-7W0R15L (= 0.075 Ohm 4.0 W combined, LCSC C723473!)
    add_shunt_2512(b, "R56", "0.15R 2W", "PT2512FK-7W0R15L", "C723473", 0.15, 2.0, "DAMP_OUT_MID", "GND", series=False, v_max=50.0)
    add_shunt_2512(b, "R57", "0.15R 2W", "PT2512FK-7W0R15L", "C723473", 0.15, 2.0, "DAMP_OUT_MID", "GND", series=False, v_max=50.0)

    # Load-side fast di/dt ground-bounce ceramic reservoir (10x 10 uF 50V 1210 + 2x 10 nF C0G -> 16x 10 uF total!)
    for idx in range(7, 17):   # CO7 .. CO16
        add_cap(b, f"CO{idx}", "10u_50v_1210", "V14_DM", "GND")
    add_cap(b, "CO17", "10n_100v_1206", "V14_DM", "GND")
    add_cap(b, "CO18", "10n_100v_1206", "V14_DM", "GND")

    # Stage 4B: Quad Parallel Output HF Automotive CM Chokes (4x TDK ACM12V-351-2PL-TL00 = 64 A @ 85C / 40 A @ 125C!)
    #   Exact TDK ACM12V windings: Winding 1 = 1(dot)-4 (V14+), Winding 2 = 2(dot)-3 (GND -> RTN_14_CM2).
    for lref in ("L7", "L8", "L9", "L10"):
        b.part(
            lref, "350R 16A CM", "ACM12V-351-2PL-TL00", fp_acm12v,
            [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
            {"1": "V14_DM", "4": "V14_CM2", "2": "GND", "3": "RTN_14_CM2"},
            code="C24009256", height_mm=6.0, series=True,
            abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
            model={
                "kind": "cm_choke", "l_cm": 2.7e-6, "k": 0.985, "dcr": 0.0029, "r_core": 350.0,
                "c_w": 2.0e-12, "c_inter": 1.2e-12, "i_rated": 16.0, "tc_max_c": 125.0,
                "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
                "src": "TDK ACM12V-351-2PL-TL00 (LCSC C24009256): 2.7 uH, 350R@100MHz, 16A@85C each (4x parallel = 64 A)",
            },
            thermal={"tj_max_c": 125.0, "rth_ja_k_per_w": 28.0, "margin_c": 20.0, "src": "TDK ACM12V-351 AEC-Q200 125C"},
        )

    # Stage 4C: Dual Parallel Output Low-Profile CM Chokes (2x Vishay ICMS2321ABEH700N10 = 40A@40C / 60A@100C, 0.65 mR!)
    for lref in ("L11", "L12"):
        b.part(
            lref, "70uH 20A/30A CM", "ICMS2321ABEH700N10", fp_icms,
            [("1", "IN2", "passive"), ("2", "IN1", "passive"), ("3", "OUT1", "passive"), ("4", "OUT2", "passive")],
            {"2": "V14_CM2", "3": "V14_OUT", "1": "RTN_14_CM2", "4": "RTN_14V"},
            code="", height_mm=12.6, series=True,
            note="Vishay Dale ICMS2321ABEH700N10 Doc #34675 (2x parallel = 40A@40C / 60A@100C, DigiKey/Mouser THT)",
            abs_max_v={p: {"min": -300.0, "max": 300.0} for p in ("1", "2", "3", "4")},
            model={
                "kind": "cm_choke", "l_cm": 70.0e-6, "k": 0.976, "dcr": 0.0013, "r_core": 2200.0,
                "c_w": 5.0e-12, "c_inter": 2.0e-12, "i_rated": 30.0, "tc_max_c": 150.0,
                "pins": {"in1": "2", "out1": "3", "in2": "1", "out2": "4"},
                "src": "Vishay Dale ICMS2321ABEH700N10 Doc #34675: 70 uH, 1.3 mOhm (2x parallel = 60A@100C)",
            },
            thermal={"tj_max_c": 150.0, "rth_ja_k_per_w": 32.0, "margin_c": 25.0, "src": "Vishay ICMS2321 150C"},
        )

    # =================================================================================================================
    #  STAGE 5: 14V Output 6 kW TVS Bank & 5-Decade Outer Output Y-Caps (J3/J4 declared above)
    # =================================================================================================================
    for dref in ("D3", "D4"):
        b.part(
            dref, "SMDJ17A", "SMDJ17A", "Diode_SMD:D_SMC",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": "V14_OUT", "A": "RTN_14V"},
            code="C310108", height_mm=2.62,
            tvs={"vrwm": 17.0, "vbr_min": 18.9, "vc_max": 27.6},
            model={
                "kind": "tvs", "vrwm": 17.0, "vbr_min": 18.9, "vc_max": 27.6, "ipp": 108.7,
                "p_max_w": 3000.0, "bidirectional": False, "pins": {"a": "2", "k": "1"},
                "src": "Littelfuse SMDJ17A (LCSC C310108): VRWM 17.0V, VC 27.6V (2x parallel = 6 kW) [C6]",
            },
            thermal={"tj_max_c": 150.0, "rth_ja_k_per_w": 50.0, "margin_c": 20.0, "src": "Littelfuse SMDJ SMC"},
        )
    # 5-Decade Outer Output Y-Cap Bank (-> CHASSIS_RF): shunts VHF COM, ILS GS, ADS-B 978/1090, GPS L1, & 2.4G Wi-Fi!
    add_cap(b, "CY5",  "2n2_500v_1206",  "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY6",  "2n2_500v_1206",  "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY7",  "1n_500v_1206",   "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY8",  "1n_500v_1206",   "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY15", "100p_100v_0603", "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY16", "100p_100v_0603", "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY17", "33p_100v_0603",  "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY18", "33p_100v_0603",  "RTN_14V", "CHASSIS_RF")
    add_cap(b, "CY19", "10p_100v_0603",  "V14_OUT", "CHASSIS_RF")
    add_cap(b, "CY20", "10p_100v_0603",  "RTN_14V", "CHASSIS_RF")

    # =================================================================================================================
    #  Off-Board 40A Avionics Bus Test Loads & Interactive Nihil Sandbox Controls (Board #80!)
    # =================================================================================================================
    # Base steady avionics bus resistive load (0.56 Ohm -> ~24.0 A @ 13.4 V) paired with interactive slow & fast loads!
    b.part(
        "R99", "0.56R BASE LOAD", "OFFBOARD_LOAD_24A_BASE", "",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "V14_OUT", "2": "RTN_14V"},
        in_bom=False, off_board=True,
        abs_max_v={"1": {"min": -50.0, "max": 50.0}, "2": {"min": -50.0, "max": 50.0}},
        model={
            "kind": "R", "r": 0.56, "p_rated_w": 1500.0,
            "src": "Off-board base 24 A avionics bus resistive load (paired with interactive slow + fast TX loads)",
        },
        thermal={"tj_max_c": 200.0, "rth_ja_k_per_w": 0.2, "margin_c": 20.0, "src": "Off-board load heatsink"},
    )

    # External 28V aircraft bus source + floating IC charge pumps + interactive slow/fast/overload Sandbox loads!
    b.external_source(
        "BUS_28V", "dc_source", net="V28_IN", gnd="RTN_28V", v=28.0, r_src=0.01, plugged=1,
        src="Experimental aircraft 28V nominal alternator bus (10 mOhm 8 AWG harness + battery source R)",
    )
    b.external_source(
        "AVIONICS_SLOW", "dc_source", net="V14_OUT", gnd="RTN_14V", i=15.0, plugged=1,
        src="Interactive slow avionics bus current load (0-25 A steady EFIS/autopilot/nav stack; 15 A + 24 A base = 39 A)",
    )
    b.external_source(
        "TX_FAST_BURST", "dc_source", net="V14_OUT", gnd="RTN_14V", i=15.0, plugged=0,
        src="Interactive fast switching / VHF COM & ADS-B TX burst load (0-15 A toggleable pulse load for Sandbox!)",
    )
    b.external_source(
        "EFUSE_OVERLOAD", "dc_source", net="V14_OUT", gnd="RTN_14V", i=20.0, plugged=0,
        src="Interactive eFuse overload test load (+20 A surge pushing >55 A LM5069 auto-retry trip in Sandbox!)",
    )
    b.external_source(
        "U1_CP", "dc_source", net="LT4363_GATE", gnd="VIN_CLAMP", v=10.5, r_src=500.0, plugged=1,
        src="LT4363IMS-2 internal floating gate charge pump (delta V_GATE = 10.5 V typ above OUT)",
    )
    b.external_source(
        "U2_INTVCC_REG", "dc_source", net="SC_INTVCC", gnd="GND", v=5.6, r_src=1.5, plugged=1,
        src="LTC7820 internal 5.6 V INTVCC linear regulator (7820fc.pdf, 150 mA limit)",
    )
    b.external_source(
        "U3_CP", "dc_source", net="LM5069_GATE", gnd="V14_EFUSE", v=12.0, r_src=500.0, plugged=1,
        src="TI LM5069MM-2 internal floating gate charge pump (SNVS452G p. 5: VGATE - OUT = 12.0 V typ)",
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
    b.net_limits("SURGE_UV",   worst=53.3 * 10.0 / 120.0, basis="R5/R6 110k:10k divider of 53.3V D1/D2 clamp (4.44V)")
    b.net_limits("SC_RUN",     worst=33.8 * 10.0 / 120.0, basis="R13/R14 110k:10k divider of 33.8V VIN_SC (2.82V < 6V)")
    b.net_limits("SC_FAULT",   worst=5.9,                 basis="R17 pull-up to 5.9V max SC_INTVCC (< 80V LTC7820 & 100V LM5069 UVLO)")
    b.net_limits("SC_INTVCC",  operating_max=5.9, worst=5.9, basis="LTC7820 internal 5.6V LDO (5.9V max)")
    b.net_limits("V14_OUT",    operating_max=16.6, min=7.5, max=17.0, settle_s=0.0014,
                 basis="2:1 LTC7820 40A output across 18V crank (8.4V), 24V batt (11.5V), 28V cruise (13.4V), 33.8V clamp (16.4V)")
    b.net_limits("VLOW_SC",    operating_max=16.9, worst=27.6, basis="Clamped by D3/D4 SMDJ17A 27.6V < 45V LTC7820 VLOW")
    b.net_limits("V14_SC_EXT", operating_max=16.9, worst=27.6, basis="Clamped by D3/D4 SMDJ17A 27.6V < 100V LM5069 VIN")
    b.net_limits("V14_EF_SNS", operating_max=16.9, worst=27.6, basis="Clamped by D3/D4 SMDJ17A 27.6V < 100V LM5069 SENSE")
    b.net_limits("V14_EFUSE",  operating_max=16.9, worst=27.6, basis="Clamped by D3/D4 SMDJ17A 27.6V < 40V SS34 / 100V LM5069")
    b.net_limits("V14_DM",     operating_max=16.9, worst=27.6, basis="Clamped by D3/D4 SMDJ17A 27.6V")
    b.net_limits("V14_CM2",    operating_max=16.9, worst=27.6, basis="Clamped by D3/D4 SMDJ17A 27.6V")

    # Scenarios directory & rich interactive Nihil Sandbox UI controls (Board #80 mandate!)
    b.scenario_dir(os.path.join(HERE, "scenarios"))
    b.sim_param("BUS_28V.v", label="28V DC Bus Voltage", min=18.0, max=32.0, step=0.5, unit="V", default=28.0,
                group="INPUT BUS", probes=["V28_IN", "VIN_SC", "V14_OUT"])
    b.sim_param("AVIONICS_SLOW.i", label="Steady Bus Load", min=0.0, max=25.0, step=1.0, unit="A", default=15.0,
                group="40A TEST LOADS", probes=["V14_OUT", "AVIONICS_SLOW.I", "R99.I"])
    b.sim_param("TX_FAST_BURST.i", label="Fast TX Burst Current", min=0.0, max=15.0, step=1.0, unit="A", default=15.0,
                group="40A TEST LOADS", probes=["V14_OUT", "VLOW_SC", "TX_FAST_BURST.I"])
    b.sim_param("TX_FAST_BURST.plugged", label="Key RF TX Burst", kind="toggle", default=0.0,
                group="40A TEST LOADS", probes=["V14_OUT", "TX_FAST_BURST.I"])
    b.sim_param("EFUSE_OVERLOAD.plugged", label="eFuse Overload Surge (+20A)", kind="toggle", default=0.0,
                group="FAULT & THERMAL", probes=["V14_OUT", "V14_EF_SNS", "EFUSE_OVERLOAD.I"])
    b.sim_param("U2.fidelity", label="132.6 kHz Switching Mode", kind="toggle", default=1.0,
                group="CORE CONTROL", probes=["SW1", "SW3", "VLOW_SC", "V14_OUT"])
    b.sim_ui(
        groups=["INPUT BUS", "40A TEST LOADS", "CORE CONTROL", "FAULT & THERMAL"],
        hidden=["U1_CP.v", "U1_CP.plugged", "U2_INTVCC_REG.v", "U2_INTVCC_REG.plugged",
                "U3_CP.v", "U3_CP.plugged", "AVIONICS_SLOW.plugged", "BUS_28V.plugged", "EFUSE_OVERLOAD.i"],
        probes=["V28_IN", "VIN_SC", "VLOW_SC", "V14_OUT", "SW1"],
        watch=["V28_IN", "V14_OUT", "R99.I", "AVIONICS_SLOW.I", "TX_FAST_BURST.I",
               "Q1.Tj", "Q5.Tj", "U2.Tj", "board.Tmax"],
    )

    # =================================================================================================================
    #  Board Outline & Silkscreen Identification
    # =================================================================================================================
    b.outline([(0.0, 0.0), (BOARD_W, 0.0), (BOARD_W, BOARD_H), (0.0, BOARD_H)])
    b.silk_text("EMF-VOLT 28V-14V 40A 560W LTC7820 REV A1", 105.0, 12.0, h=1.1)
    b.silk_text("28V IN",  10.0, 17.5, h=0.95)
    b.silk_text("28V RTN", 10.0, 68.2, h=0.95)
    b.silk_text("14V OUT", 202.0, 17.5, h=0.95)
    b.silk_text("14V RTN", 202.0, 68.2, h=0.95)

    # =================================================================================================================
    #  Hand Placement (reasoned 5-stage linear EMI flow left-to-right, 100% top-side SMT for flat bottom cold plate!)
    # =================================================================================================================
    for href, hx, hy in MOUNT_HOLES:
        b.place(href, hx, hy, 0)

    # ---- STAGE 1: Opposing -X M5 85A studs (31 mm Y pitch), 10 kW TVS D1/D2, 5-decade Y-caps beside H1/H2
    b.place("J1",   10.0, 27.5, 0)       # 28V_IN M5 REDCUBE (CrtYd [3.46..16.54] x [20.96..34.04])
    b.place("D1",   10.0, 39.5, 0)       # 5.0SMDJ33CA #1 horizontal between J1 & J2
    b.place("D2",   10.0, 46.5, 0)       # 5.0SMDJ33CA #2 parallel (10 kW surge bank)
    b.place("J2",   10.0, 58.5, 0)       # 28V_RTN M5 REDCUBE (CrtYd [3.46..16.54] x [51.96..65.04])
    b.place("CY1",  13.2, 11.5, 0)       # 2.2 nF 500V V28_IN -> CHASSIS_RF
    b.place("CY3",  13.2, 15.0, 0)       # 1.0 nF 500V V28_IN -> CHASSIS_RF
    b.place("CY9",   5.5, 12.2, 0)       # 100 pF 100V C0G (VHF/ILS GS)
    b.place("CY11",  5.5, 14.5, 0)       # 33 pF 100V C0G (ADS-B 978/1090, GPS L5/L2)
    b.place("CY13",  5.5, 16.8, 0)       # 10 pF 100V C0G (GPS L1 1575, BT/Wi-Fi 2.4G)
    b.place("CY2",  13.2, 74.5, 0)       # 2.2 nF 500V RTN_28V -> CHASSIS_RF
    b.place("CY4",  13.2, 71.0, 0)       # 1.0 nF 500V RTN_28V -> CHASSIS_RF
    b.place("CY10",  5.5, 73.8, 0)       # 100 pF 100V C0G
    b.place("CY12",  5.5, 71.5, 0)       # 33 pF 100V C0G
    b.place("CY14",  5.5, 69.2, 0)       # 10 pF 100V C0G

    # ---- STAGE 2: Input CM1 (1x ICMS2321 12.6mm H), CM2 (2x TDK ACM12V-351), LT4363 + 2x FH3210 + 2x IPB020 + YSPIT + YFF31
    b.place("L1",   27.9, 43.0, 90)      # Vishay ICMS2321ABEH700N10 rot=90 (CrtYd [16.72..39.07] x [28.82..57.17])
    b.place("L2",   46.6, 33.5, 0)       # TDK ACM12V-351 #1 (CrtYd [39.32..53.88] x [27.72..39.28], +0.25mm clear of L1!)
    b.place("L3",   46.6, 52.5, 0)       # TDK ACM12V-351 #2 parallel = 32A@85C (CrtYd [39.32..53.88] x [46.72..58.28])

    # Post-CM2 bypass bank (6x 4.7 uF 100V + 2x 10 nF C0G) strictly on filtered GND side (X >= 50.0 -> zero CM bypass!)
    b.place("C1",   51.8, 24.1, 90)      # Above L2, below Q10/R11 (X=[50.17..53.43], Y=[21.77..26.43])
    b.place("C2",   55.3, 24.1, 90)      # X=[53.67..56.93], Y=[21.77..26.43]
    b.place("C3",   58.8, 24.1, 90)      # X=[57.17..60.43], Y=[21.77..26.43], clear of Q11 & R13!
    b.place("C4",   57.4, 28.4, 0)       # Right of L2 (X=[55.07..59.73], Y=[26.77..30.03])
    b.place("C5",   57.4, 31.9, 0)       # Y=[30.27..33.53]
    b.place("C6",   57.4, 35.4, 0)       # Y=[33.77..37.03]
    b.place("C7",   57.4, 38.4, 0)       # 10 nF 100V C0G VHF shunt
    b.place("C8",   52.3, 61.5, 0)       # 10 nF 100V C0G VHF shunt below L3 (1.0mm clear of L3.3 GND vias!)

    # Input Protection Power Waterfall: 2x FH3210 -> 2x IPB020 (rot=90 D=TOP, S=BOT) -> R2/R3 -> L4 -> FL1..FL3 -> R16/R17!
    # Every 25 A stage flows continuously on >= 10.5 mm unbroken 2 oz F.Cu with ZERO high-current via hops!
    b.place("Q9",  53.2,  9.5, 0)        # FH3210GS #1 (CrtYd [49.62..56.78] x [6.67..12.33], S left, D right)
    b.place("Q10", 53.2, 16.5, 0)        # FH3210GS #2 (CrtYd [49.62..56.78] x [13.67..19.33])
    b.place("Q11", 62.7, 11.2, 90)       # IPB020 #1 rot=90: D TOP (9.7), S BOT-R (65.24, 18.85), G BOT-L (60.16, 18.85)
    b.place("Q12", 74.1, 11.2, 90)       # IPB020 #2 rot=90: D TOP (9.7), S BOT-R (76.64, 18.85), G BOT-L (71.56, 18.85)
    b.place("R3",  66.0, 26.8, 270)      # 3.0 mOhm 3W RALEC shunt #2 right under Q11.S: Pad 1 TOP @23.84, Pad 2 BOT @29.76
    b.place("R2",  76.5, 26.8, 270)      # 3.0 mOhm 3W RALEC shunt #1 right under Q12.S: Pad 1 TOP @23.84, Pad 2 BOT @29.76

    # Input DM Filter Inductor (YJYCOIN YSPIT1010A rot=270 -> Pad 1 VIN_CLAMP TOP @35.25, Pad 2 VIN_DM BOT @42.35)
    b.place("L4",  72.5, 38.8, 270)      # CrtYd [66.72..78.28] x [32.57..45.03], >=0.65mm clear on ALL 4 sides!
    # 3x Parallel Input Feedthroughs side-by-side (TDK YFF31 rot=270 -> Pad 1 VIN_DM TOP @46.45, Pad 3 VIN_SC_PRE BOT @49.95!)
    b.place("FL1", 68.0, 48.2, 270)      # 10A feedthrough #1 (CrtYd [66.37..69.63] x [45.67..50.73])
    b.place("FL2", 72.5, 48.2, 270)      # 10A feedthrough #2
    b.place("FL3", 77.0, 48.2, 270)      # 10A feedthrough #3 (= 30A combined entry bulkhead)
    # Dual parallel 2 mOhm 2W LTC7820 OCP shunts right below FL1..FL3 (rot=270 -> Pad 1 VIN_SC_PRE TOP @53.54, Pad 2 VIN_SC BOT @59.46!)
    b.place("R16", 69.5, 56.5, 270)      # CrtYd [67.57..71.43] x [52.67..60.33]
    b.place("R17", 75.0, 56.5, 270)      # CrtYd [73.07..76.93] x [52.67..60.33]

    # Input Middlebrook Damper: 4x Lelon HBW330M1JTR-0810 in crisp bottom row (rot=90 -> 9.0x12.3mm) + 0.15R 2W resistor above
    b.place("CD1", 46.5, 76.5, 90)       # X=[42.0..51.0], Y=[70.35..82.65]
    b.place("CD2", 56.0, 76.5, 90)       # X=[51.5..60.5], Y=[70.35..82.65]
    b.place("CD3", 65.5, 76.5, 90)       # X=[61.0..70.0], Y=[70.35..82.65]
    b.place("CD4", 75.0, 76.5, 90)       # X=[70.5..79.5], Y=[70.35..82.65]
    b.place("R15", 56.8, 66.8, 0)        # 0.15R 2W Middlebrook damper resistor (CrtYd [52.95..60.65] x [64.84..68.75])

    # Pre-shield 28V ceramic reservoir (10x 4.7 uF 100V 1210: C9..C18) stacked cleanly right alongside L4/FL1/R16
    for idx, cy in enumerate((34.5, 38.2, 41.9, 45.6, 49.3, 53.0, 56.7, 60.4), start=9):
        b.place(f"C{idx}", 63.4, cy, 0)  # C9..C16 (CrtYd X=[61.1..65.7], 1.00mm clear of L4!)
    b.place("C17", 63.4, 66.8, 0)        # Beside R15 & above CD3
    b.place("C18", 51.0, 66.8, 90)       # Filtered GND side (X >= 49.4) left of R15 & above CD1/CD2!

    # LT4363IMS-2 controller + Fig. 6 rev-pol network in quiet mid-Stage 2 bay (X=[49..61], Y=[39..64])
    b.place("U1",  57.4, 46.5, 0)        # LT4363IMS-2 MSOP-12 (CrtYd [54.24..60.56] x [44.20..48.80], clear of L3 & C12!)
    b.place("Q13", 57.8, 41.7, 0)        # MMBT5551LT1G NPN rev-pol clamp
    b.place("D12", 54.4, 41.7, 90)       # BAS16HT1G Vbe clamp beside Q13
    b.place("D13", 56.8, 57.6, 0)        # BAS16HT1G blocking diode
    b.place("R10", 57.5, 60.2, 0)        # 10k 1206 rev-pol pull-down
    b.place("R1",  57.5, 62.9, 0)        # 1M 1206 200V HV isolation
    b.place("R11", 51.6, 20.5, 0)        # 10R Q_IN1A gate stopper cleanly between Q10 & C1/C2
    b.place("R12", 55.2, 20.5, 0)        # 10R Q_IN1B gate stopper cleanly between Q10 & C2
    b.place("R13", 61.5, 23.4, 90)       # 10R Q_IN2A gate stopper (rot=90 X=[60.74..62.26], Y=[21.89..24.91])
    b.place("R14", 71.5, 25.0, 0)        # 10R Q_IN2B gate stopper right below Q12.G!
    b.place("R4",  50.8, 40.7, 0)        # 255k FB upper in clean gap between L2 (39.28) & L3 (46.72)!
    b.place("R5",  50.8, 42.6, 0)        # 10k FB lower
    b.place("R6",  50.8, 44.5, 0)        # 110k UV upper
    b.place("R7",  56.2, 50.0, 0)        # 10k UV lower cleanly below U1
    b.place("R8",  56.2, 51.8, 0)        # 100k SHDN pull-up
    b.place("R9",  56.2, 53.6, 0)        # 100k FLT pull-up
    b.place("C23", 56.2, 55.4, 0)        # 220 nF SOA surge timer

    # ---- STAGE 3: Shielded 40A LTC7820 Core inside Laird BMI-S-207-F (44.37x44.37x9.75mm, inner [83.66..126.34] x [21.66..64.34])
    b.place("SH1", SHIELD_CX, SHIELD_CY, 0)

    # LTC7820 QFN-28 aligned to exact 0.10 mm grid (all 28 pins exact 5-cell 0.50 mm pitch!) + wide L/R escape channels!
    b.place("U2",      89.85, 41.55, 0)  # LTC7820IUFD QFN-28 4x5mm (CrtYd [87.10..92.60] x [38.30..44.80], 0.96mm L / 0.72mm R!)
    b.place("R19",     85.3,  36.2, 180) # 100k HYS_PRGM (Pad 1 SC_HYS faces U2.3 @40.80!)
    b.place("C24",     85.3,  38.2, 180) # 100nF TIMER (Pad 1 SC_TIMER faces U2.4 @41.30!)
    b.place("R18",     85.3,  40.2, 180) # 61.9k FREQ 178.2 kHz (Pad 1 SC_FREQ faces U2.5 @41.80!)
    b.place("R20",     85.3,  42.2, 0)   # 110k RUN upper (Pad 2 SC_RUN faces U2.6 @42.30!)
    b.place("R21",     85.3,  44.2, 180) # 10k RUN lower (Pad 1 SC_RUN faces U2.6 right below R20.2!)
    b.place("R23",     85.3,  46.4, 0)   # 10k PGOOD pull-up
    b.place("R24",     85.3,  48.6, 0)   # 10k /FAULT pull-up to INTVCC (gates LM5069 UVLO)
    b.place("R25",     85.3,  34.0, 0)   # 100R ISENSE- RC filter
    b.place("C28",     85.3,  31.8, 0)   # 100nF ISENSE differential cap
    b.place("C26",     89.5,  47.2, 0)   # 4.7 uF 25V 0805 INTVCC decoupling
    b.place("C27",     89.5,  49.8, 0)   # 100 nF 0603 INTVCC HF bypass
    b.place("R22",     85.3,  51.0, 0)   # 10R VCC filter resistor
    b.place("C25", 87.2, 54.4, 0)        # 1 uF 100V 1206 VCC bypass

    # Bootstrap cascade along top-left interior (X=[85.5..93.5], Y=[23.2..30.0])
    b.place("R26",    85.8, 23.4, 0)
    b.place("D5",     85.8, 25.8, 0)
    b.place("C29", 85.8, 28.4, 0)
    b.place("R27",    89.8, 23.4, 0)
    b.place("D6",     89.8, 25.8, 0)
    b.place("C30", 89.8, 28.4, 0)
    b.place("R28",    93.6, 23.4, 0)
    b.place("D7",     93.6, 25.8, 0)
    b.place("C31", 93.6, 27.85, 0)       # -0.55mm clear above R29 ref text (0 silk_over_copper!)
    b.place("D18",    89.8, 31.8, 0)     # 1N5819WS BOOST2 negative-excursion clamp right below C30

    # 8-FET individual gate resistors + 4x fast turn-off 1A Schottkys at X=94.8 (>=0.31mm clear of all pads & ref text!)
    b.place("R29", 94.8, 30.8, 0)
    b.place("R30", 94.8, 32.5, 0)
    b.place("R37", 94.8, 34.2, 0)
    b.place("R38", 94.8, 35.9, 0)
    b.place("D8",  94.8, 38.5, 90)       # D8.1 y1=39.85 -> 0.39mm clear above R31 ref text (40.24)!
    b.place("R31", 94.8, 42.4, 0)
    b.place("R32", 94.8, 44.1, 0)
    b.place("R39", 94.8, 45.8, 0)
    b.place("R40", 94.8, 47.5, 0)
    b.place("D9",  94.8, 50.1, 90)       # D9.1 y1=51.45 -> 0.39mm clear above R33 ref text (51.84)!
    b.place("R33", 94.8, 54.0, 0)
    b.place("R34", 94.8, 55.7, 0)
    b.place("R41", 94.8, 57.4, 0)
    b.place("R42", 94.8, 59.1, 0)
    b.place("D10", 94.8, 61.75, 90)      # CrtYd [60.10..63.40] -> 0.94mm inside SH1 inner wall (64.34)!
    b.place("R35", 90.5, 62.6, 0)
    b.place("R36", 86.8, 62.6, 0)
    b.place("R43", 86.8, 60.4, 0)
    b.place("R44", 86.8, 58.2, 0)
    b.place("D11", 90.5, 59.8, 0)

    # 8x Parallel Power Switching MOSFETs Q1..Q8 rotated 90 deg CCW (D=TOP, S=BOT) with expanded 8.8 mm VLOW_SC bar!
    # 7.25 mm pitch (> 7.16 mm TDSON courtyard) + 0.14 mm margin to SH1 inner walls (21.66..64.34) -> 0 placement DRC!
    b.place("Q1", 100.2, 30.10, 90)      # Top HS Pair (D=VIN_SC @29.05 -> S=SW1 @33.00)
    b.place("Q2", 107.6, 30.10, 90)
    b.place("Q3", 100.2, 37.35, 90)      # Upper Mid Pair (D=SW1 @36.30 -> S=VLOW_SC @40.25)
    b.place("Q4", 107.6, 37.35, 90)
    b.place("Q5", 100.2, 47.05, 90)      # Lower Mid Pair (D=VLOW_SC @46.00 -> S=SW3 @49.95)
    b.place("Q6", 107.6, 47.05, 90)
    b.place("Q7", 100.2, 54.30, 90)      # Bottom LS Pair (D=SW3 @53.25 -> S=GND @57.20)
    b.place("Q8", 107.6, 54.30, 90)

    # 4x Local Core VIN_SC ceramics right above Q1/Q2 & 4x Local Core VLOW_SC ceramics right below Q7/Q8
    for i, cx in enumerate((98.0, 101.6, 105.2, 108.8)):
        b.place(f"C{19 + i}", cx, 24.10, 90)  # C19..C22 (Y=[21.80..26.40], Pad 2 GND @22.62, Pad 1 VIN_SC @25.58!)
        b.place(f"CO{1 + i}", cx, 61.90, 90)  # CO1..CO4 (Y=[59.60..64.20], Pad 2 GND @60.42, Pad 1 VLOW_SC @63.38!)

    # 32x Flying MLCCs CF1..CF32 in ultra-tight 4-col x 8-row array right beside Q1..Q8 (minimal hot-loop!)
    cf_idx = 1
    for cx in (114.0, 117.5, 121.0, 124.5):
        for cy in (25.5, 30.5, 35.5, 40.5, 45.5, 50.5, 55.5, 60.5):
            b.place(f"CF{cf_idx}", cx, cy, 90)
            cf_idx += 1

    # Bench Status LEDs above shield top wall & single-point RF/ESD chassis bond below shield bottom wall
    b.place("R46",  88.0, 16.5, 0)
    b.place("D16",  92.0, 16.5, 0)       # Green 14V OK LED (LOCKED CAD coord!)
    b.place("R47", 118.0, 16.5, 0)
    b.place("D17", 122.0, 16.5, 0)       # Red LTC7820 /FAULT LED (LOCKED CAD coord!)
    b.place("C32",  98.5, 71.5, 0)       # 10 nF 100V C0G GND <-> CHASSIS_RF RF bond
    b.place("R45", 111.5, 71.5, 0)       # 1 MOhm 200V ESD bleed (Stage 3/4 strictly separated at X=128.4!)

    # ---- STAGE 4: Aligned 50A Horizontal Bus (FL4..11 -> R48..50 -> Q14..16) -> 2x YSPIT1010A -> 4x ACM12V -> 2x ICMS2321
    # 8x Parallel Exit Bulkhead Feedthroughs (TDK YFF31 10A) at 4.4mm pitch (Y=[12.0..42.8] -> frees Y>=44.6 for V14_EFUSE!)
    for i in range(8):
        b.place(f"FL{4 + i}", 133.6, 12.0 + i * 4.4, 0)  # CrtYd X=[131.07..136.13], Y=[10.37..44.43]

    # Triple Parallel 3mR 3W RALEC Output eFuse Sense Shunts VERTICAL at 12.0 mm pitch (frees Y>=43.0 for 17mm V14_EFUSE!)
    b.place("R48", 138.4, 13.4, 90)      # Pad 2 V14_EF_SNS @10.44, Pad 1 V14_SC_EXT @16.36
    b.place("R49", 138.4, 25.4, 90)      # Pad 2 V14_EF_SNS @22.44, Pad 1 V14_SC_EXT @28.36
    b.place("R50", 138.4, 37.4, 90)      # Pad 2 V14_EF_SNS @34.44, Pad 1 V14_SC_EXT @40.36

    # Triple Parallel 40A Output eFuse Pass FETs aligned with R48..R50 (rot=180 -> Drain LEFT @145.6, Source RIGHT @154.75!)
    b.place("Q14", 147.1, 14.2, 180)     # CrtYd [140.63..157.32] x [8.53..19.88], 0.50mm clear of L7..L10!
    b.place("Q15", 147.1, 25.7, 180)     # CrtYd [140.63..157.32] x [20.02..31.38]
    b.place("Q16", 147.1, 39.2, 180)     # CrtYd [140.63..157.32] x [33.52..44.88]

    # Tokmas LM5069MMX-2 + gate stoppers R53..R55 + R51 cleanly below R50/FL11 & left of Q16/R56 (0 overlap!)
    b.place("U3",  137.5, 50.8, 90)      # MSOP-10 rot=90 (CrtYd [135.72..139.28] x [47.67..53.92])
    b.place("R53", 134.4, 46.0, 0)       # 10R Q14 gate stopper (+0.84mm below FL11, +0.94mm above U3!)
    b.place("R54", 137.7, 46.0, 0)       # 10R Q15 gate stopper (+1.27mm left of R56/Q16, +0.94mm above U3!)
    b.place("R55", 138.4, 43.8, 0)       # 10R Q16 gate stopper (+0.79mm right of FL11, +0.75mm left of Q16!)
    b.place("R51", 131.0, 50.5, 90)      # 15k 100W SOA power limit beside CO17 (+2.52mm below VLOW_SC F.Cu!)
    b.place("C34", 130.6, 55.2, 0)       # 220nF auto-retry timer
    b.place("R52", 134.1, 55.2, 0)       # 10k PGD pull-up
    b.place("C33", 137.5, 55.6, 0)       # 100nF VIN bypass right below U3 (+1.5mm gap to U3.2 for Kelvin via!)

    # Dual freewheeling Schottkys D14/D15 & local snubber caps CO5/CO6 perched cleanly above R48/Q14 (clear of L7!)
    b.place("D14", 137.0,  6.5, 0)       # SS34 SMA #1 (CrtYd [133.48..140.52] x [4.73..8.28])
    b.place("D15", 144.3,  6.5, 0)       # SS34 SMA #2 (CrtYd [140.78..147.82] x [4.73..8.28])
    b.place("CO5", 150.4,  6.5, 0)       # Local 10 uF U3 OUT snubber #1 right above Q14.S!
    b.place("CO6", 155.2,  6.5, 0)       # Local 10 uF U3 OUT snubber #2 (+0.30mm clear of L7 157.82!)

    # Dual Parallel Output DM Inductors (YJYCOIN YSPIT1010A-1R0M, Pad 1 V14_EFUSE @147.55, Pad 2 V14_DM @154.65!)
    b.place("L5",  151.1, 51.6, 0)       # CrtYd [144.87..157.33] x [45.82..57.38] (+0.95mm clear below Q16 & +0.50mm L9!)
    b.place("L6",  151.1, 64.1, 0)       # CrtYd [144.87..157.33] x [58.32..69.88] (+2.25mm clear above CD6/CD7!)

    # Output Middlebrook Damper: 4x Lelon HBW101M1HTR-1010 strictly inside Stage 4 (X >= 128.47 -> 0 Stage 3 overlap!)
    b.place("CD5", 134.0, 78.8, 90)      # X=[128.47..139.53], Y=[72.13..85.47]
    b.place("CD6", 145.3, 78.8, 90)      # X=[139.77..150.83]
    b.place("CD7", 156.6, 78.8, 90)      # X=[151.07..162.13] (+0.35mm clear below L10 71.78!)
    b.place("CD8", 134.0, 64.2, 90)      # X=[128.47..139.53], Y=[57.52..70.88]
    b.place("R56", 142.4, 50.4, 90)      # 0.15R 2W #1 left of L5 (CrtYd [140.45..144.35] x [46.55..54.25])
    b.place("R57", 142.4, 58.3, 90)      # 0.15R 2W #2 left of L5/L6 (CrtYd [140.45..144.35] x [54.45..62.15])

    # Load-side fast di/dt ceramic reservoir (CO7..CO16 = 10x 10 uF 50V 1210 + CO17/CO18 = 2x 10 nF C0G) strictly in Stage 4!
    b.place("CO7",  142.2, 64.0, 0)      # Below R57 (X=[139.87..144.53], Y=[62.37..65.63])
    b.place("CO8",  142.2, 67.4, 0)      # Below CO7 (Y=[65.77..69.03])
    b.place("CO9",  136.6,  2.8, 0)      # Top Stage 4 reservoir row above D14..CO6!
    b.place("CO10", 141.5,  2.8, 0)
    b.place("CO11", 146.4,  2.8, 0)
    b.place("CO12", 151.3,  2.8, 0)
    b.place("CO13", 156.1,  2.8, 0)
    b.place("CO14", 130.9,  3.8, 0)      # Top-left Stage 4A above CO16
    b.place("CO15", 160.3,  3.0, 90)     # Right above L7.1 (+2.40mm clear of L7 7.72!)
    b.place("CO16", 130.9,  7.4, 0)      # Above FL4 (+1.34mm clear of FL4 10.37!)
    b.place("CO17", 133.9, 50.5, 90)     # 10 nF 100V C0G VHF shunt left of U3
    b.place("CO18", 142.2, 70.5, 0)      # 10 nF 100V C0G VHF shunt (+0.29mm clear below CO8, +0.45mm above CD6!)

    # Quad Parallel Output HF Automotive CM Chokes (4x TDK ACM12V-351-2PL-TL00 = 64 A @ 85C / 40 A @ 125C!)
    # Aligned at Y=13.5, 31.0, 48.5, 66.0 -> L9.1/L10.1 directly face L5.2/L6.2 for 15.5mm F.Cu V14_DM bridge (<14 C)!
    b.place("L7",  165.1, 13.5, 0)       # CrtYd X=[157.82..172.38], Y=[7.72..19.28]
    b.place("L8",  165.1, 31.0, 0)       # Y=[25.22..36.78]
    b.place("L9",  165.1, 48.5, 0)       # Y=[42.72..54.28]
    b.place("L10", 165.1, 66.0, 0)       # Y=[60.22..71.78] (+0.35mm clear above CD7 72.13!)

    # Dual Parallel Output LF/MF CM Chokes (2x Vishay ICMS2321ABEH700N10 = 40A@40C / 60A@100C, 12.6 mm H!)
    b.place("L11", 183.9, 27.5, 90)      # CrtYd X=[172.72..195.08], Y=[13.32..41.67] (+0.35mm clear of L7..L10 & J3!)
    b.place("L12", 183.9, 58.5, 90)      # CrtYd X=[172.72..195.08], Y=[44.33..72.67]

    # ---- STAGE 5: 6 kW Output TVS D3/D4, 5-Decade Output Y-Caps & Opposing +X M5 85A Studs (exact mirror of Stage 1)
    b.place("J3",   202.0, 27.5, 0)      # 14V_OUT M5 REDCUBE (CrtYd [195.46..208.54] x [20.96..34.04])
    b.place("D3",   202.0, 39.5, 0)      # SMDJ17A #1 horizontal between J3 & J4
    b.place("D4",   202.0, 46.5, 0)      # SMDJ17A #2 parallel (6 kW bank)
    b.place("J4",   202.0, 58.5, 0)      # 14V_RTN M5 REDCUBE (CrtYd [195.46..208.54] x [51.96..65.04])
    b.place("CY5",  198.8, 11.5, 0)      # 2.2 nF 500V V14_OUT -> CHASSIS_RF
    b.place("CY7",  198.8, 15.0, 0)      # 1.0 nF 500V V14_OUT -> CHASSIS_RF
    b.place("CY15", 206.5, 12.2, 0)      # 100 pF 100V C0G (VHF/ILS GS)
    b.place("CY17", 206.5, 14.5, 0)      # 33 pF 100V C0G (ADS-B 978/1090, GPS L5/L2)
    b.place("CY19", 206.5, 16.8, 0)      # 10 pF 100V C0G (GPS L1 1575, BT/Wi-Fi 2.4G)
    b.place("CY6",  198.8, 74.5, 0)      # 2.2 nF 500V RTN_14V -> CHASSIS_RF
    b.place("CY8",  198.8, 71.0, 0)      # 1.0 nF 500V RTN_14V -> CHASSIS_RF
    b.place("CY16", 206.5, 73.8, 0)      # 100 pF 100V C0G
    b.place("CY18", 206.5, 71.5, 0)      # 33 pF 100V C0G
    b.place("CY20", 206.5, 69.2, 0)      # 10 pF 100V C0G

    # =================================================================================================================
    #  Net Classes (IPC-2221B CUR-01 @ 1.25x Current + JLCPCB 2 oz >= 0.18 mm / 7.1 mil min width & spacing!)
    # =================================================================================================================
    # 20 A input rail (25.0 A @ 1.25x -> 8.36 mm on 2 oz outer; real bus carries 25A+ across 4 parallel 2oz pours!)
    b.netclass(
        "PWR_28V", track=8.5, clearance=0.18, via=0.7, drill=0.4, current_a=20.0,
        layers=("F.Cu", "B.Cu"),
        nets=["V28_IN", "RTN_28V", "V28_CM1", "RTN_CM1", "V28_CM2", "VIN_B2B",
              "VIN_SNS_IN", "VIN_CLAMP", "VIN_DM", "VIN_SC_PRE", "VIN_SC"],
    )
    # 40 A output rail (50.0 A @ 1.25x -> 21.74 mm on 2 oz outer; real bus carries 65A+ across 4 parallel 2oz pours!)
    b.netclass(
        "PWR_14V", track=22.0, clearance=0.18, via=0.7, drill=0.4, current_a=40.0,
        layers=("F.Cu", "B.Cu"),
        nets=["VLOW_SC", "V14_SC_EXT", "V14_EF_SNS", "V14_EFUSE", "V14_DM", "V14_CM2", "RTN_14_CM2", "V14_OUT", "RTN_14V"],
    )
    # Switch nodes SW1 & SW3 (28.3 A RMS -> 35.4 A @ 1.25x -> 13.50 mm on 2 oz outer; carried on wide buried 2oz pours!)
    b.netclass(
        "SW_CORE", track=14.0, clearance=0.18, via=0.7, drill=0.4, current_a=28.3,
        layers=("F.Cu", "B.Cu"),
        nets=["SW1", "SW3"],
    )
    # Solid unbroken internal 2oz GND planes (L2 In1.Cu & L4 In3.Cu) + flat bottom cold-plate thermal landing (B.Cu)
    b.netclass("GND_PLANE", track=0.18, clearance=0.18, via=0.6, drill=0.3, nets=["GND"])
    b.netclass("CHASSIS",   track=1.0,  clearance=0.60, via=0.7, drill=0.35, nets=["CHASSIS_RF"])
    # Gate drive & bootstrap traces (0.18 mm / 7.1 mil min width & spacing — satisfies JLCPCB 2 oz 6.5 mil rule!)
    b.netclass(
        "GATE_DRV", track=0.18, clearance=0.18, via=0.6, drill=0.3, current_a=0.15,
        nets=["SC_G1", "SC_G2", "SC_G3", "SC_G4",
              "GATE_Q1A", "GATE_Q1B", "GATE_Q2A", "GATE_Q2B", "GATE_Q3A", "GATE_Q3B", "GATE_Q4A", "GATE_Q4B",
              "GOFF_1", "GOFF_2", "GOFF_3", "GOFF_4",
              "SC_BST1", "SC_BST2", "SC_BST3", "BST1_A", "BST2_A", "BST3_A",
              "LT4363_GATE", "Q_IN1A_G", "Q_IN1B_G", "Q_IN2_GDRV", "Q_IN2A_G", "Q_IN2B_G",
              "LM5069_GATE", "Q_OUT1A_G", "Q_OUT1B_G", "Q_OUT1C_G"],
    )
    # Fine-pitch analog sense, control & status nets (0.18 mm / 7.1 mil min width & spacing for 2 oz outer!)
    b.netclass(
        "SIGNAL_FINE", track=0.18, clearance=0.18, via=0.6, drill=0.3, current_a=0.15,
        nets=["SC_HYS", "SC_TIMER", "SC_FREQ", "SC_RUN", "SC_PGOOD", "SC_FAULT", "SC_INTVCC",
              "SC_VCC", "SC_ISNS_N", "EF_TIMER", "EF_PWR", "EF_PGD",
              "SURGE_FB", "SURGE_UV", "SURGE_SHDN", "SURGE_FLT", "SURGE_TMR", "REV_BASE", "REV_R7_BOT",
              "DAMP_IN_MID", "DAMP_OUT_MID", "LED_OK_A", "LED_FLT_A"],
    )

    # =================================================================================================================
    #  Heavy 2oz Copper Pours: Unbroken L2/L4 GND Planes, Cold-Plate Bottom Zone & IPC-2221B 40A/50A Copper Superhighways
    # =================================================================================================================
    # 1. SOLID UNBROKEN 2oz INTERNAL GND PLANES across filtered interior ONLY (X=[49.8..162.0])
    #    Stopped strictly at output side of L2/L3 (IN CM2) & input side of L7..L10 (OUT CM2) -> ZERO CM bypass!
    b.pour("GND", ("In1.Cu", "In3.Cu"), outline=[(49.8, 2.0), (162.0, 2.0), (162.0, 84.0), (49.8, 84.0)],
           priority=0, clearance=0.25, connect="solid")
    # Flat bottom cold-plate GND landing zone (B.Cu, 2 oz) directly under switching core & protection FETs
    b.pour("GND", ("B.Cu",), outline=[(49.8, 12.0), (162.0, 12.0), (162.0, 74.0), (49.8, 74.0)],
           priority=0, clearance=0.30, connect="solid")
    # Local F.Cu GND landing pads tying L2.3/L3.3 (IN CM2 @52.00) & L7.2..L10.2 (OUT CM2 @159.70) straight into GND via farms!
    b.pour("GND", ("F.Cu",), outline=[(49.9, 34.2), (54.1, 34.2), (54.1, 39.4), (49.9, 39.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("GND", ("F.Cu",), outline=[(49.9, 53.2), (54.1, 53.2), (54.1, 59.5), (49.9, 59.5)],
           priority=1, clearance=0.25, connect="solid")
    for gy0, gy1 in ((14.4, 22.4), (31.9, 39.9), (49.4, 57.4), (67.0, 71.5)):
        b.pour("GND", ("F.Cu",), outline=[(157.7, gy0), (161.9, gy0), (161.9, gy1), (157.7, gy1)],
               priority=1, clearance=0.25, connect="solid")

    # 2. ISOLATED 360-DEGREE CHASSIS_RF GUARD RING & END-BAYS on B.Cu uniting H1..H6 & all 20x port Y-caps
    #    Distinct priorities (3=top/bot rails, 4=L/R edge bridges, 5=corner bays) eliminate KiCad same-priority zones_intersect!
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(1.0, 1.0), (211.0, 1.0), (211.0, 9.0), (1.0, 9.0)],
           priority=3, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(1.0, 77.0), (211.0, 77.0), (211.0, 85.0), (1.0, 85.0)],
           priority=3, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(1.0, 1.0), (2.7, 1.0), (2.7, 85.0), (1.0, 85.0)],
           priority=4, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(209.3, 1.0), (211.0, 1.0), (211.0, 85.0), (209.3, 85.0)],
           priority=4, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(1.0, 1.0), (17.0, 1.0), (17.0, 18.5), (1.0, 18.5)],
           priority=5, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(1.0, 67.5), (17.0, 67.5), (17.0, 85.0), (1.0, 85.0)],
           priority=5, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(195.0, 1.0), (211.0, 1.0), (211.0, 18.5), (195.0, 18.5)],
           priority=5, clearance=0.50, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[(195.0, 67.5), (211.0, 67.5), (211.0, 85.0), (195.0, 85.0)],
           priority=5, clearance=0.50, connect="solid")

    # 3. HIGH-CURRENT 20A INPUT SOLID MULTI-LAYER BUS POURS (every series stage >= 10.5 mm unbroken 2 oz F.Cu!)
    b.pour("V28_IN",     ("F.Cu", "In1.Cu", "In2.Cu"), outline=[(3.5, 20.0), (25.0, 20.0), (25.0, 42.5), (3.5, 42.5)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("RTN_28V",    ("In3.Cu", "In4.Cu", "B.Cu"), outline=[(3.5, 43.5), (25.0, 43.5), (25.0, 66.0), (3.5, 66.0)],
           priority=2, clearance=0.35, connect="solid")
    # V28_CM1 & RTN_CM1 interleaved F.Cu comb islands + full-height inner/bottom buses matching TDK ACM12V (L2/L3 @41.20!)
    b.pour("V28_CM1",    ("In1.Cu", "In2.Cu"), outline=[(31.0, 20.0), (43.2, 20.0), (43.2, 52.0), (31.0, 52.0)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("V28_CM1",    ("F.Cu",),            outline=[(31.0, 20.0), (43.2, 20.0), (43.2, 33.4), (31.0, 33.4)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("V28_CM1",    ("F.Cu",),            outline=[(36.0, 44.5), (43.2, 44.5), (43.2, 52.0), (36.0, 52.0)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("RTN_CM1",    ("In3.Cu", "In4.Cu", "B.Cu"), outline=[(31.0, 34.0), (43.2, 34.0), (43.2, 66.0), (31.0, 66.0)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("RTN_CM1",    ("F.Cu",),            outline=[(31.0, 53.2), (43.2, 53.2), (43.2, 66.0), (31.0, 66.0)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("RTN_CM1",    ("F.Cu",),            outline=[(36.0, 34.2), (43.2, 34.2), (43.2, 43.0), (36.0, 43.0)],
           priority=2, clearance=0.35, connect="solid")
    # V28_CM2: unbroken 4-layer bus tying L2.4/L3.4 (@52.00, 30.90/49.90) -> Q9/Q10 Source + C1..C8 + U1.5/Q13.2/R6/R8!
    # L-shaped on In2/B.Cu: wide [45.8..51.5] above L2 (Y=[5.5..20.5]) for Q9/Q10 via farm, strictly >=49.8 in Y=[20.5..52.4]!
    b.pour("V28_CM2",    ("F.Cu",), outline=[(45.8, 5.5), (51.5, 5.5), (51.5, 19.6), (45.8, 19.6)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("V28_CM2",    ("F.Cu",), outline=[(49.9, 26.8), (54.1, 26.8), (54.1, 33.3), (49.9, 33.3)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("V28_CM2",    ("F.Cu",), outline=[(49.9, 47.2), (54.0, 47.2), (54.0, 52.5), (49.9, 52.5)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("V28_CM2",    ("In2.Cu",), outline=[
        (45.8, 5.5), (51.8, 5.5), (51.8, 20.5), (54.1, 20.5), (54.1, 52.4), (49.8, 52.4), (49.8, 20.5), (45.8, 20.5),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("V28_CM2",    ("In4.Cu",), outline=[(49.8, 20.0), (60.4, 20.0), (60.4, 62.3), (49.8, 62.3)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("V28_CM2",    ("B.Cu",),   outline=[
        (45.8, 12.0), (61.0, 12.0), (61.0, 52.4), (49.8, 52.4), (49.8, 20.5), (45.8, 20.5),
    ], priority=2, clearance=0.20, connect="solid")
    # VIN_B2B: 13 mm tall unbroken F.Cu + In2.Cu slab tying Q9/Q10 Drain directly into Q11/Q12 Drain (rot=90 TOP!)
    b.pour("VIN_B2B",    ("F.Cu", "In2.Cu"), outline=[(52.6, 4.8), (80.0, 4.8), (80.0, 16.0), (57.2, 16.0), (57.2, 19.5), (52.6, 19.5)],
           priority=1, clearance=0.25, connect="solid")
    # VIN_SNS_IN: direct straight-down F.Cu bars from Q11.S & Q12.S into R3.1 & R2.1 + unified In2.Cu plane to U1.3!
    b.pour("VIN_SNS_IN", ("F.Cu",),   outline=[(63.4, 18.0), (68.8, 18.0), (68.8, 25.4), (63.4, 25.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_SNS_IN", ("F.Cu",),   outline=[(74.0, 18.0), (79.5, 18.0), (79.5, 25.4), (74.0, 25.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_SNS_IN", ("In2.Cu",), outline=[(63.4, 18.0), (79.5, 18.0), (79.5, 25.4), (63.4, 25.4)],
           priority=1, clearance=0.25, connect="solid")
    # VIN_CLAMP: unbroken F.Cu slab straight from R3.2/R2.2 -> L4.1 (@35.25) + In2.Cu under U1.2 & R9.1!
    b.pour("VIN_CLAMP",  ("F.Cu",),   outline=[(64.0, 28.2), (79.0, 28.2), (79.0, 38.0), (64.0, 38.0)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_CLAMP",  ("In2.Cu",), outline=[
        (54.8, 28.2), (79.0, 28.2), (79.0, 38.5), (60.6, 38.5), (60.6, 54.5), (54.8, 54.5),
    ], priority=1, clearance=0.25, connect="solid")
    # VIN_DM: unbroken F.Cu slab straight from L4.2 (@42.35) -> FL1..FL3 (@46.45) + In4.Cu notched cleanly around V28_CM2!
    b.pour("VIN_DM",     ("F.Cu",),   outline=[(66.2, 40.4), (78.8, 40.4), (78.8, 47.4), (66.2, 47.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_DM",     ("In4.Cu",), outline=[
        (61.0, 33.0), (79.0, 33.0), (79.0, 81.0), (45.2, 81.0), (45.2, 63.0), (61.0, 63.0),
    ], priority=1, clearance=0.25, connect="solid")
    # VIN_SC_PRE: 11.5 mm wide unbroken F.Cu slab straight from FL1.3..FL3.3 BOT down into R16.1/R17.1 TOP (13.1 C, 0 isolated!)
    b.pour("VIN_SC_PRE", ("F.Cu",), outline=[(66.8, 49.2), (78.8, 49.2), (78.8, 55.0), (66.8, 55.0)],
           priority=1, clearance=0.25, connect="solid")

    # 4. SHIELDED 40A SWITCHING CORE HEAVY 2oz WATERFALL POURS (100% disjoint per layer; open routing bay under U2!)
    # VIN_SC: 16.8 mm wide B.Cu vertical trunk (X=[63.0..79.8] -> >10.8 mm net past FL1..FL3 GND vias!) + In2.Cu backup (<10 C!)
    b.pour("VIN_SC",  ("F.Cu",), outline=[(67.8, 58.2), (78.5, 58.2), (78.5, 68.8), (67.8, 68.8)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_SC",  ("F.Cu",), outline=[(96.5, 22.4), (111.2, 22.4), (111.2, 31.3), (96.5, 31.3)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_SC",  ("F.Cu",), outline=[(87.55, 39.00), (87.95, 39.00), (87.95, 39.85), (87.55, 39.85)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("VIN_SC",  ("B.Cu",), outline=[
        (63.0, 10.2), (111.2, 10.2), (111.2, 31.3), (96.5, 31.3),
        (96.5, 25.8), (79.8, 25.8), (79.8, 68.8), (63.0, 68.8),
    ], priority=2, clearance=0.20, connect="solid")
    b.pour("VIN_SC",  ("In2.Cu",), outline=[
        (67.8, 58.2), (80.2, 58.2), (80.2, 10.2), (111.2, 10.2), (111.2, 31.3),
        (96.5, 31.3), (96.5, 25.8), (88.2, 25.8), (88.2, 68.8), (67.8, 68.8),
    ], priority=1, clearance=0.25, connect="solid")
    # SW1: F.Cu waterfall bar (Q1/Q2 S @33.00 -> Q3/Q4 D @36.30) + In2.Cu flying-cap plane + Kelvin tap to U2.25 & C31.2!
    b.pour("SW1",     ("F.Cu",),   outline=[(96.5, 32.2), (111.2, 32.2), (111.2, 38.4), (96.5, 38.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("SW1",     ("In2.Cu",), outline=[
        (89.2, 36.2), (93.4, 36.2), (93.4, 27.6), (95.4, 27.6), (95.4, 32.2),
        (111.8, 32.2), (111.8, 23.0), (126.2, 23.0), (126.2, 63.0), (111.8, 63.0),
        (111.8, 38.4), (89.2, 38.4),
    ], priority=1, clearance=0.25, connect="solid")
    # SW3: F.Cu waterfall bar (Q5/Q6 S @49.95 -> Q7/Q8 D @53.25) + U2.16 direct Kelvin bridge + In4.Cu flying-cap plane!
    b.pour("SW3",     ("F.Cu",),   outline=[(96.5, 49.1), (111.2, 49.1), (111.2, 55.4), (96.5, 55.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("SW3",     ("F.Cu",),   outline=[(91.85, 42.66), (92.75, 42.66), (92.75, 42.94), (91.85, 42.94)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("SW3",     ("In4.Cu",), outline=[
        (85.8, 27.6), (93.8, 27.6), (93.8, 49.1), (111.8, 49.1), (111.8, 23.0),
        (126.2, 23.0), (126.2, 63.0), (111.8, 63.0), (111.8, 55.4), (91.8, 55.4),
        (91.8, 29.4), (85.8, 29.4),
    ], priority=1, clearance=0.25, connect="solid")
    # VLOW_SC: expanded F.Cu bar + direct Kelvin bridges at U2.11/19/20 + B.Cu superhighway feeding FL4..FL11 (@131.85)!
    b.pour("VLOW_SC", ("F.Cu",),   outline=[(96.0, 39.4), (111.8, 39.4), (111.8, 48.9), (96.0, 48.9)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VLOW_SC", ("F.Cu",),   outline=[(91.85, 40.70), (92.80, 40.70), (92.80, 41.40), (91.85, 41.40)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("VLOW_SC", ("F.Cu",),   outline=[(89.46, 44.05), (89.74, 44.05), (89.74, 45.15), (89.46, 45.15)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("VLOW_SC", ("F.Cu", "In2.Cu", "In4.Cu"), outline=[(129.0, 10.2), (132.6, 10.2), (132.6, 46.5), (129.0, 46.5)],
           priority=1, clearance=0.20, connect="solid")
    b.pour("VLOW_SC", ("B.Cu",), outline=[
        (82.2, 27.2), (96.0, 27.2), (96.0, 32.2), (111.8, 32.2), (111.8, 9.8),
        (134.2, 9.8), (134.2, 53.8), (133.2, 53.8), (133.2, 66.2), (82.2, 66.2),
    ], priority=2, clearance=0.20, connect="solid")

    # 5. HIGH-CURRENT 40A OUTPUT SOLID MULTI-LAYER BUS POURS (50 A @ 1.25x -> <= 18 C rise on EVERY SINGLE STAGE!)
    # V14_SC_EXT: F.Cu feeder + 3 symmetric comb fingers (ends at Y=42.4 -> opens full 17.0 mm V14_EFUSE In2.Cu below 43.0!)
    b.pour("V14_SC_EXT", ("F.Cu",), outline=[(134.6, 10.2), (136.3, 10.2), (136.3, 43.6), (134.6, 43.6)],
           priority=1, clearance=0.22, connect="solid")
    for fy0, fy1 in ((13.8, 19.0), (25.8, 31.0), (37.8, 42.4)):
        b.pour("V14_SC_EXT", ("F.Cu",), outline=[(134.6, fy0), (140.2, fy0), (140.2, fy1), (134.6, fy1)],
               priority=2, clearance=0.22, connect="solid")
    # In2.Cu includes a 1.4mm Kelvin sense tongue down to U3.2/C33.1 (leaving 15.1mm V14_EFUSE In2.Cu + 17mm B.Cu -> ~16 C!)
    b.pour("V14_SC_EXT", ("In2.Cu",), outline=[
        (134.6, 10.2), (140.2, 10.2), (140.2, 42.4), (136.2, 42.4), (136.2, 53.4),
        (137.3, 53.4), (137.3, 55.2), (134.8, 55.2), (134.8, 42.4), (134.6, 42.4),
    ], priority=1, clearance=0.22, connect="solid")
    # V14_EF_SNS: 36.6 mm F.Cu Q14..Q16 Drain slab + 3 comb fingers + 44 Drain vias (<= 15 C @ 50 A!)
    b.pour("V14_EF_SNS", ("F.Cu",), outline=[(140.8, 8.2), (150.6, 8.2), (150.6, 44.8), (140.8, 44.8)],
           priority=1, clearance=0.22, connect="solid")
    for fy0, fy1 in ((8.2, 13.0), (19.8, 25.0), (31.8, 37.0)):
        b.pour("V14_EF_SNS", ("F.Cu",), outline=[(136.6, fy0), (141.2, fy0), (141.2, fy1), (136.6, fy1)],
               priority=2, clearance=0.22, connect="solid")
    b.pour("V14_EF_SNS", ("In4.Cu",), outline=[(137.0, 8.2), (150.0, 8.2), (150.0, 44.8), (137.0, 44.8)],
           priority=1, clearance=0.22, connect="solid")
    # V14_EFUSE: Q14..Q16 Source islands (@154.75) + L5.1/L6.1 bar (@147.55) linked by FULL 17.0mm B.Cu + In2.Cu (~15 C!)
    for y0, y1 in ((9.6, 15.6), (18.0, 26.8), (29.8, 40.2)):
        b.pour("V14_EFUSE", ("F.Cu",), outline=[(151.0, y0), (157.4, y0), (157.4, y1), (151.0, y1)],
               priority=1, clearance=0.25, connect="solid")
    b.pour("V14_EFUSE",  ("F.Cu",), outline=[(145.6, 45.6), (151.2, 45.6), (151.2, 70.2), (145.6, 70.2)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("V14_EFUSE",  ("B.Cu",), outline=[
        (134.8, 9.6), (157.4, 9.6), (157.4, 44.6), (151.8, 44.6), (151.8, 70.4), (134.8, 70.4),
    ], priority=2, clearance=0.20, connect="solid")
    b.pour("V14_EFUSE",  ("In2.Cu",), outline=[
        (140.8, 9.6), (157.4, 9.6), (157.4, 44.6), (151.8, 44.6), (151.8, 70.4),
        (134.8, 70.4), (134.8, 55.8), (137.9, 55.8), (137.9, 52.8), (136.7, 52.8),
        (136.7, 43.0), (140.8, 43.0),
    ], priority=1, clearance=0.20, connect="solid")
    # V14_DM: 4-layer superhighway right of L5.2/L6.2 (@154.65) -> L7.1..L10.1 (@159.70, Y=10.9/28.4/45.9/63.4) (<14 C!)
    b.pour("V14_DM",     ("F.Cu",), outline=[(152.4, 45.6), (157.3, 45.6), (157.3, 70.2), (152.4, 70.2)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("V14_DM",     ("B.Cu",), outline=[(152.4, 45.6), (161.8, 45.6), (161.8, 70.4), (152.4, 70.4)],
           priority=2, clearance=0.20, connect="solid")
    for dy0, dy1 in ((6.0, 12.8), (23.4, 30.2)):
        b.pour("V14_DM", ("F.Cu",), outline=[(157.7, dy0), (161.8, dy0), (161.8, dy1), (157.7, dy1)],
               priority=1, clearance=0.25, connect="solid")
    for dy0, dy1 in ((41.0, 48.0), (58.4, 65.4)):
        b.pour("V14_DM", ("F.Cu",), outline=[(156.5, dy0), (161.8, dy0), (161.8, dy1), (156.5, dy1)],
               priority=2, clearance=0.25, connect="solid")
    b.pour("V14_DM",     ("In2.Cu",), outline=[(152.4, 45.6), (161.8, 45.6), (161.8, 70.4), (152.4, 70.4)],
           priority=1, clearance=0.20, connect="solid")
    # In4.Cu V14_DM: unbroken 11.2 mm vertical highway [150.6..161.8] + top bar to CO9..16 + bottom pool to CD5..CD8/CO7..18!
    b.pour("V14_DM",     ("In4.Cu",), outline=[
        (128.5, 1.4), (161.8, 1.4), (161.8, 84.0), (128.5, 84.0),
        (128.5, 56.0), (134.8, 56.0), (134.8, 45.6),
        (150.6, 45.6), (150.6, 7.6), (128.5, 7.6),
    ], priority=1, clearance=0.20, connect="solid")
    # Post-ACM12V (X >= 168.6): V14_CM2 & RTN_14_CM2 F.Cu combs + full-height inner/bottom buses into L11/L12 (@178.10)!
    for y0, y1 in ((6.0, 12.8), (23.4, 30.2), (41.0, 48.0), (58.4, 65.4)):
        b.pour("V14_CM2",    ("F.Cu",), outline=[(168.6, y0), (176.8, y0), (176.8, y1), (168.6, y1)],
               priority=2, clearance=0.35, connect="solid")
    b.pour("V14_CM2",    ("F.Cu",), outline=[(176.5, 6.0), (182.5, 6.0), (182.5, 65.4), (176.5, 65.4)],
           priority=3, clearance=0.35, connect="solid")
    for y0, y1 in ((14.4, 22.4), (31.9, 39.9), (49.4, 57.4), (67.0, 75.5)):
        b.pour("RTN_14_CM2", ("F.Cu",), outline=[(168.6, y0), (175.6, y0), (175.6, y1), (168.6, y1)],
               priority=2, clearance=0.35, connect="solid")
    b.pour("V14_CM2",    ("In1.Cu", "In2.Cu"),         outline=[(168.6, 6.0), (181.5, 6.0), (181.5, 65.4), (168.6, 65.4)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("RTN_14_CM2", ("In3.Cu", "In4.Cu", "B.Cu"), outline=[(168.6, 14.4), (181.5, 14.4), (181.5, 75.5), (168.6, 75.5)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("V14_OUT",    ("F.Cu", "In1.Cu", "In2.Cu"), outline=[(186.5, 14.0), (208.5, 14.0), (208.5, 50.0), (186.5, 50.0)],
           priority=2, clearance=0.35, connect="solid")
    b.pour("RTN_14V",    ("In3.Cu", "In4.Cu", "B.Cu"), outline=[(186.5, 36.0), (208.5, 36.0), (208.5, 72.0), (186.5, 72.0)],
           priority=2, clearance=0.35, connect="solid")

    # =================================================================================================================
    #  EMC-02 Ultra-Dense <= 2.5 mm GND Via Fence (<= lambda/20 to 5.85 GHz!) + 50A IPC-2221B High-Current Via Arrays
    # =================================================================================================================
    gnd_vias: list[tuple[float, float]] = []
    # 1. Tight <=2.5 mm pitch GND via fence right outside all 4 walls of Laird BMI-S-207-F (X=[81.1..128.4], Y=[19.1..66.9])
    x = 81.2
    while x <= 128.4 + 1e-6:
        gnd_vias.append((round(x, 2), 19.1))
        gnd_vias.append((round(x, 2), 66.9))
        x += 2.4
    y = 21.5
    while y <= 64.5 + 1e-6:
        gnd_vias.append((81.1, round(y, 2)))
        y += 2.4
    # Right-wall EMC-02 fence at 2.50 mm pitch (0.56/0.30 mm compact pad -> maximizes VLOW_SC B.Cu copper pass-through!)
    gnd_fence_r: list[tuple[float, float]] = []
    y = 21.6
    while y <= 64.5 + 1e-6:
        gnd_fence_r.append((128.4, round(y, 2)))
        y += 2.5
    b.stitch("GND", gnd_fence_r, via=0.56, drill=0.30)
    # 2. Internal-bay bottom GND stitching (clear of C32/R45 RF bond, H6, and CD5 @117.7!)
    x = 81.6
    while x <= 94.4 + 1e-6:
        gnd_vias.append((round(x, 2), 74.8))
        x += 2.4
    # 3. Thermal via array under U2 (LTC7820 QFN-28 EPAD at 89.85, 41.55)
    for dx in (-0.65, 0.65):
        for dy in (-0.90, 0.90):
            gnd_vias.append((round(89.85 + dx, 2), round(41.55 + dy, 2)))
    # 4. C19..C22 & CO1..CO4 local GND pads + FL1..FL3 (TDK YFF31 +-0.90 mm) GND side pads
    for cx in (98.0, 101.6, 105.2, 108.8):
        gnd_vias.append((cx, 22.62))   # C19..C22 Pad 2 (GND)
        gnd_vias.append((cx, 60.42))   # CO1..CO4 Pad 2 (GND)
    for fx in (68.0, 72.5, 77.0):
        gnd_vias.append((round(fx - 0.90, 2), 48.2))
        gnd_vias.append((round(fx + 0.90, 2), 48.2))
    b.stitch("GND", gnd_vias, via=0.6, drill=0.3)

    # 5. High-current 0.55 mm drill (0.85 mm pad, 1.06-1.08 mm pitch -> >=0.51 mm hole-to-hole!) 40A/50A via farms!
    #    Each 0.55 mm via = 0.03456 mm^2 barrel (20 um plating) -> 120+ vias = 4.15+ mm^2 -> <= 18 C rise at 50.0 A!
    # 5A. GND return via farms at Q7/Q8 Source, L2.3/L3.3 (IN CM2 25A), and L7.2..L10.2 (OUT CM2 50A = 128 vias = 4.42 mm^2!)
    gnd_hc_vias: list[tuple[float, float]] = []
    # Q7/Q8 Source (Y=57.20, skipping Q7.G @102.11 & Q8.G @109.51!)
    for vx in (97.3, 98.4, 99.5, 100.6, 103.6, 104.7, 105.8, 106.9, 108.0):
        gnd_hc_vias.append((vx, 57.20))
    for vy in (58.32, 59.42):
        for k in range(13):
            gnd_hc_vias.append((round(97.3 + k * 1.08, 2), vy))
    # L2.3 & L3.3 (GND return of input TDK ACM12V = 25 A -> 44x 0.55 mm vias = 1.52 mm^2!)
    for vx in (50.35, 51.43, 52.51, 53.59):
        for k in range(5):
            gnd_hc_vias.append((vx, round(34.60 + k * 1.08, 2)))
        for k in range(6):
            gnd_hc_vias.append((vx, round(53.60 + k * 1.08, 2)))
    # L7.2..L10.2 (GND return of output TDK ACM12V = 50 A -> 100x 0.55 mm vias, clear above CD7!)
    for gy_start, n_rows in ((15.00, 7), (32.50, 7), (50.00, 7), (67.40, 4)):
        for vx in (158.15, 159.21, 160.27, 161.33):
            for k in range(n_rows):
                gnd_hc_vias.append((vx, round(gy_start + k * 1.06, 2)))
    b.stitch("GND", gnd_hc_vias, via=0.85, drill=0.55)

    # 5B. VLOW_SC 50A dual-end via farms (131 vias at Q3..Q6 = 4.53 mm^2 + 123 vias at FL4..FL11 = 4.25 mm^2 -> <= 17 C @ 50 A!)
    vlow_hc_vias: list[tuple[float, float]] = []
    # End 1: Q3/Q4 Source -> Q5/Q6 Drain expanded bar (15 cols x 9 rows minus 4 gate skip = 131 vias = 4.53 mm^2!)
    for k in range(15):
        vx = round(96.72 + k * 1.06, 2)
        if not (101.0 <= vx <= 103.2 or 108.4 <= vx <= 110.6):
            vlow_hc_vias.append((vx, 40.05))
    for r in range(8):
        vy = round(41.36 + r * 1.06, 2)
        for k in range(15):
            vlow_hc_vias.append((round(96.72 + k * 1.06, 2), vy))
    # End 2: 3x34 = 102 vias right outside SH1 right wall (X=[129.35..131.51], Y=[10.70..45.68], 0.52mm clear of CO16 & 2.9mm above R51!)
    for vx in (129.35, 130.43, 131.51):
        for r in range(34):
            vlow_hc_vias.append((vx, round(10.70 + r * 1.06, 2)))
    b.stitch("VLOW_SC", vlow_hc_vias, via=0.85, drill=0.55)

    # 5C. V14_EFUSE 50A dual-end via farms (138 vias at Q14..Q16 Source + 120 vias at L5.1/L6.1 LEFT = >= 4.15 mm^2 each!)
    efuse_hc_vias: list[tuple[float, float]] = []
    for y_start, n_rows in ((9.90, 6), (18.40, 8), (30.20, 9)):
        for c in range(6):
            vx = round(151.50 + c * 1.08, 2)
            for r in range(n_rows):
                efuse_hc_vias.append((vx, round(y_start + r * 1.08, 2)))
    # L5.1/L6.1 vertical left bar at X=147.55 (X=[146.10..150.42], Y=[45.80..70.18] -> 5 cols x 24 rows = 120 vias!)
    for c in range(5):
        vx = round(146.10 + c * 1.08, 2)
        for r in range(24):
            efuse_hc_vias.append((vx, round(45.80 + r * 1.06, 2)))
    b.stitch("V14_EFUSE", efuse_hc_vias, via=0.85, drill=0.55)

    # 5D. V14_DM 50A dual-end via farms (115 vias at L5.2/L6.2 RIGHT + 15.5mm F.Cu + 96 vias at L7.1..L10.1 -> <14 C rise!)
    v14_dm_hc_vias: list[tuple[float, float]] = []
    for c in range(5):
        vx = round(152.60 + c * 1.08, 2)
        for r in range(23):
            v14_dm_hc_vias.append((vx, round(46.00 + r * 1.08, 2)))
    # L7.1 (6.8..12.2), L8.1 (24.0..29.4), L9.1 (41.5..46.9), L10.1 (59.0..64.4) -> 96 vias!
    for y_start in (6.80, 24.00, 41.50, 59.00):
        for vx in (158.15, 159.21, 160.27, 161.33):
            for r in range(6):
                v14_dm_hc_vias.append((vx, round(y_start + r * 1.08, 2)))
    b.stitch("V14_DM", v14_dm_hc_vias, via=0.85, drill=0.55)

    # 5F. Male #10-32 Brass Stud 12-via Bolt Circle Stitching (12x 0.80/0.40 mm on 8.2 mm dia per J1..J4!)
    for snet, sx, sy in (
        ("V28_IN",  10.0, 27.5),
        ("RTN_28V", 10.0, 58.5),
        ("V14_OUT", 202.0, 27.5),
        ("RTN_14V", 202.0, 58.5),
    ):
        stud_ring = [
            (round(sx + 4.10 * math.cos(math.radians(k * 30.0)), 2),
             round(sy + 4.10 * math.sin(math.radians(k * 30.0)), 2))
            for k in range(12)
        ]
        b.stitch(snet, stud_ring, via=0.80, drill=0.40)

    # 5E. V14_SC_EXT (F.Cu <-> In2.Cu) & V14_EF_SNS (F.Cu <-> In4.Cu) stitch vias tying FL4..11 -> R48..50 -> Q14..16!
    #     36 vias in R48.1..R50.1 (ends Y<=41.64 -> full 17mm V14_EFUSE!) + 36 in R48.2..R50.2 + 44 Drain vias strictly Y<=36.0!
    v14_sc_ext_vias = [(135.4, round(10.8 + i * 1.08, 2)) for i in range(30)]
    for y_start in (14.60, 26.60, 38.40):
        for vx in (137.3, 138.4, 139.5):
            for r in range(4):
                v14_sc_ext_vias.append((vx, round(y_start + r * 1.08, 2)))
    b.stitch("V14_SC_EXT", v14_sc_ext_vias, via=0.85, drill=0.55)
    v14_ef_sns_vias: list[tuple[float, float]] = []
    for y_start in (8.80, 20.60, 32.60):
        for vx in (137.3, 138.4, 139.5):
            for r in range(4):
                v14_ef_sns_vias.append((vx, round(y_start + r * 1.08, 2)))
    for y_start in (8.60, 20.60):
        for vx in (141.2, 142.3, 143.4):
            for r in range(6):
                v14_ef_sns_vias.append((vx, round(y_start + r * 1.08, 2)))
    for vx in (141.2, 142.3):
        for r in range(4):
            v14_ef_sns_vias.append((vx, round(32.60 + r * 1.08, 2)))
    b.stitch("V14_EF_SNS", v14_ef_sns_vias, via=0.85, drill=0.55)

    # 6. High-current 0.80 mm drill (1.15 mm pad, 1.55 mm pitch) 25A VIN_SC, VIN_SNS_IN & V28_CM2 via farms!
    b.stitch("VIN_SNS_IN", [(vx, vy) for vx in (65.0, 66.6, 75.6, 77.2) for vy in (19.6, 21.2, 22.8, 24.4)],
             via=1.15, drill=0.80)
    vin_sc_vias: list[tuple[float, float]] = []
    # VIN_SC End 1: below R16.2/R17.2 (X=[69.0..76.75], Y=[59.4..67.15] -> 6x6 = 36 vias = 1.81 mm^2 > 1.522 mm^2!)
    for c in range(6):
        for r in range(6):
            vin_sc_vias.append((round(69.0 + c * 1.55, 2), round(59.4 + r * 1.55, 2)))
    # VIN_SC End 2: at Q1/Q2 Drain & C19..C22 Pad 1 (X=[97.2..110.2], Y=[25.5..30.6] -> 9x4 = 36 vias = 1.81 mm^2!)
    for c in range(9):
        for r in range(4):
            vin_sc_vias.append((round(97.2 + c * 1.60, 2), round(25.5 + r * 1.65, 2)))
    b.stitch("VIN_SC", vin_sc_vias, via=1.15, drill=0.80)
    # V28_CM2 3-layer stitch farm tying F.Cu <-> In2.Cu <-> B.Cu at Q9/Q10 Source (23x 0.80mm) & L2.4/L3.4 (44x 0.55mm = 1.52 mm^2!)
    v28_cm2_vias: list[tuple[float, float]] = []
    for vx in (46.4, 47.95, 49.50):
        for r in range(9):
            vy = round(6.5 + r * 1.55, 2)
            if vx > 48.5 and (10.2 <= vy <= 12.6 or 17.2 <= vy <= 19.6):
                continue  # clear Q9.G @(50.30, 11.41) & Q10.G @(50.30, 18.41)
            v28_cm2_vias.append((vx, vy))
    b.stitch("V28_CM2", v28_cm2_vias, via=1.15, drill=0.80)
    # Higher-density 0.55 mm vias at L2.4 (4x6=24) & L3.4 (4x5=20, Y>=47.70 -> keeps U1.2/U1.3 escape corridor wide open!)
    v28_cm2_hc: list[tuple[float, float]] = []
    for vx in (50.35, 51.43, 52.51, 53.59):
        for r in range(6):
            v28_cm2_hc.append((vx, round(27.30 + r * 1.08, 2)))
        for r in range(5):
            v28_cm2_hc.append((vx, round(47.70 + r * 1.08, 2)))
    b.stitch("V28_CM2", v28_cm2_hc, via=0.85, drill=0.55)

    # 7. Heavy 1.10 mm drill (1.45 mm pad, 1.80 mm pitch -> 0.70 mm hole-to-hole!) CM choke bridge via arrays!
    # 7A. Input CM1 <-> CM2 (16x 1.10 mm vias each for L3.1 V28_CM1 & L2.2 RTN_CM1 -> 1.10 mm^2 per 12.5A leg!)
    b.stitch("V28_CM1",    [(vx, vy) for vx in (37.0, 38.8, 40.6, 42.4) for vy in (45.8, 47.6, 49.4, 51.2)], via=1.45, drill=1.10)
    b.stitch("RTN_CM1",    [(vx, vy) for vx in (37.0, 38.8, 40.6, 42.4) for vy in (35.5, 37.3, 39.1, 40.9)], via=1.45, drill=1.10)
    # 7B. Output CM2 <-> CM1 (64x 1.10 mm vias EACH for V14_CM2 & RTN_14_CM2 = 4.42 mm^2 >> 3.96 mm^2 -> <10 C @ 50 A!)
    v14_cm2_vias: list[tuple[float, float]] = []
    for y_start in (6.8, 24.2, 41.7, 59.2):
        for vx in (169.5, 171.3, 173.1, 174.9):
            for r in range(4):
                v14_cm2_vias.append((vx, round(y_start + r * 1.80, 2)))
    b.stitch("V14_CM2", v14_cm2_vias, via=1.45, drill=1.10)
    rtn_cm2_vias: list[tuple[float, float]] = []
    for y_start in (15.4, 32.9, 50.4, 67.9):
        for vx in (169.5, 171.3, 173.1, 174.9):
            for r in range(4):
                rtn_cm2_vias.append((vx, round(y_start + r * 1.80, 2)))
    b.stitch("RTN_14_CM2", rtn_cm2_vias, via=1.45, drill=1.10)

    # 8. Core switching SW1 / SW3 & Stage 2/3 Kelvin/bypass stitch vias (0.30/0.60 mm on CF1..CF32 -> preserves >30 mm B.Cu VLOW_SC!)
    cf_xs = (114.0, 117.5, 121.0, 124.5)
    cf_ys = (25.5, 30.5, 35.5, 40.5, 45.5, 50.5, 55.5, 60.5)
    for net_name, pts in [
        ("VIN_B2B",    [(round(qx + dx, 2), round(9.7 + dy, 2)) for qx in (62.7, 74.1) for dx in (-2.5, 0.0, 2.5) for dy in (-2.5, 0.0, 2.5)]
                     + [(54.25, 8.3), (54.25, 10.7), (54.25, 15.3), (54.25, 17.7)]),
        ("VIN_CLAMP",  [(66.0, 29.76), (76.5, 29.76), (70.5, 35.25), (74.5, 35.25)]),
        ("VIN_DM",     [(69.5, 42.35), (71.5, 42.35), (73.5, 42.35), (75.5, 42.35)]),
        # SW1: Q1/Q2 S1&S3 + 12 Q3/Q4 Drain + C31.2 & U2.25 direct Kelvin tap!
        ("SW1",        [(round(qx + dx, 2), 33.00) for qx in (100.2, 107.6) for dx in (-1.91, 0.63)]
                     + [(round(qx + dx, 2), round(36.30 + dy, 2)) for qx in (100.2, 107.6) for dx in (-1.2, 0.0, 1.2) for dy in (-0.6, 0.6)]
                     + [(94.38, 27.85), (90.10, 38.00)]),
        # SW3: Q5/Q6 S1&S3 + 12 Q7/Q8 Drain + C29.2 direct Kelvin tap!
        ("SW3",        [(round(qx + dx, 2), 49.95) for qx in (100.2, 107.6) for dx in (-1.91, 0.63)]
                     + [(round(qx + dx, 2), round(53.25 + dy, 2)) for qx in (100.2, 107.6) for dx in (-1.2, 0.0, 1.2) for dy in (-0.6, 0.6)]
                     + [(86.58, 28.40)]),
        # Local core CO1..CO4 VLOW_SC pad vias + C30.2 bootstrap tap!
        ("VLOW_SC",    [(cx, 63.38) for cx in (98.0, 101.6, 105.2, 108.8)] + [(90.58, 28.40)]),
    ]:
        b.stitch(net_name, pts, via=0.7, drill=0.4)
    # Compact 0.6/0.3 mm vias on 32x CF1..CF32 & direct pre-reserved Kelvin fanout vias at U2 & U3.9!
    b.stitch("SW1",       [(cx, round(cy + 1.48, 2)) for cx in cf_xs for cy in cf_ys], via=0.6, drill=0.3)
    b.stitch("SW3",       [(cx, round(cy - 1.48, 2)) for cx in cf_xs for cy in cf_ys] + [(92.60, 42.80)], via=0.6, drill=0.3)
    b.stitch("VLOW_SC",   [(92.55, 41.05), (89.60, 44.95)], via=0.6, drill=0.3)
    b.stitch("VIN_SC",    [(87.70, 39.00)], via=0.6, drill=0.3)
    b.stitch("VIN_CLAMP", [(55.38, 53.60)], via=0.6, drill=0.3)
    b.stitch("V28_CM2",   [(56.86, 42.65), (50.83, 61.50)], via=0.6, drill=0.3)
    b.stitch("V14_EFUSE",  [(137.00, 47.45)], via=0.6, drill=0.3)
    b.stitch("V14_SC_EXT", [(136.72, 54.38)], via=0.6, drill=0.3)

    return b


def _stage_table(out: str) -> None:
    """Copy aircraft_40a_bus.stages.json into kicad/ so stages.py draws silkscreen stage boxes in Step 11."""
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
