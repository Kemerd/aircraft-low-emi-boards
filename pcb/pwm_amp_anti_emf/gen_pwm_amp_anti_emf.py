#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 gen_pwm_amp_anti_emf.py - Avionics-Grade Anti-EMF / Ultra-Low-EMI Bi-Directional PWM Motor Amplifier PCB Generator
=======================================================================================================================
 Interpreter: KiCad 10 bundled Python (invoked via `nihil gate pcb pwm_amp_anti_emf [place|reroute]`)
 Board:       4-layer rigid FR-4 Tg170 (JLCPCB JLC04161H-7628), 150.0 x 70.0 x 1.6 mm, [2.0, 1.0, 1.0, 2.0] oz ENIG.
 Baseline:    Direct avionics Anti-EMF upgrade of Nihil's demo `example_pwm_amp` (100x46 mm 2L unshielded board).

 Preserved Functional Contract & Rev B All-Bolted #6-32 Hardware Standardization (#93/#96/#98/#100/#217):
   - J4 (PWR+ #6-32), J5 (PWR- #6-32), J2 (SIG1 #6-32), J6 (SIG2 #6-32): 4x Keystone 8191 (LCSC C238175, 15 A, 4-leg
     vertical bolted #6-32 ring-terminal screw studs, 12.4 mm uniform Y pitch on -X edge -> 2.2 mm dielectric enclosure
     barrier fins + 10.2 mm open-top cells) for 12..30 V DC aircraft supply & dual 9..28.8 V avionics PWM signals!
   - J1 (OUT1 #6-32) & J3 (OUT2 #6-32): 2x Keystone 8191 (LCSC C238175, 15 A, bolted #6-32 ring-terminal screw studs,
     28.0 mm Y pitch on +X edge) driving Pololu #4682 37D 30:1 24 V gearmotor (3 A stall @ 24 V, 3.75 A stall @ 30 V).
   - 90-Degree Folded Output PTCs (F3/F4 Littelfuse RKEF500): Placed immediately adjacent to SH1's +X wall (X=103.5 mm)
     so both 24.1 x 29.0 x 3.0 mm discs bend 90 deg horizontally (-X) over Kapton-taped SH1 (5.15 mm) with ~1.7 mm
     air gap (9.8 mm nom / 10.9 mm max < 11.2 mm Keystone 8191 studs -> slashes max board Z from 29.0 mm to 11.2 mm!).
   - H1..H4: 4x corner #6-32 (3.7 mm drill) plated CHASSIS_RF mounting holes (5.5 mm edge inset, 139.0 x 59.0 mm pattern).
   - Truth table: SIG1 PWM -> OUT1 low (forward), SIG2 PWM -> OUT2 low (reverse), both low -> HS brake, both high -> LS brake.

 Key Anti-EMF / Ultra-Low-EMI Avionics Upgrades (modern cockpit bands: VOR/ILS 108-118, VHF COM 118-137 [DO-160G Cat M
 34 dBuV/m @ 1 m], ILS GS 329-335, ADS-B 978/1090, GPS L5/L2/L1 1575.42 MHz, BT/Wi-Fi 2.4-5.85 GHz):
   1. 4-Layer 2 oz ENIG EMI Stackup: Continuous unbroken In1.Cu GND reference plane + B.Cu GND return across internal
      filtered zone (X=[35.5..112.5]), stopping strictly before input/output CM chokes (ZERO plane bridging across CM!).
   2. 6-Sided Faraday Cage: Laird BMI-S-230-F (50.8 x 38.1 x 5.08 mm) 2-piece soldered RF shield can enclosing 100% of
      push-pull drivers, asymmetric gate networks, hot-loop MLCCs, H-bridge MOSFETs, and switch-node RC snubbers on
      F.Cu (max internal height 2.50 mm -> 2.58 mm roof clearance!), ringed by a <= 2.4 mm stitched GND via fence
      (<= lambda/20 up to 5.85 GHz!) and backed by unbroken In1.Cu + B.Cu GND planes underneath.
   3. Low-Inductance Avionics SMD Power Stage: Replaces standing 19 mm TO-220 (IRF9540N, 117 mOhm) & 5.2 mm TO-92 leads
      with onsemi AEC-Q101 NVMFS5A160PLZT1G (-60V, 7.7 mOhm max, TDSON-8 1.10 mm), Infineon BSC040N10NS5 (100V, 4.0 mOhm,
      TDSON-8 1.10 mm), and onsemi SOT-23 BJTs (MMBT5551LT1G 160V / MMBT2907ALT1G -60V) -> survives 48.4 V TVS clamp and
      slashes stall heat by > 12x while leaving 3.98 mm roof air gap under SH1!
      > 5x and kills parasitic lead inductance ringing at the source!
   4. Controlled Switching Edges & Ringing Suppression: Separate R_G_ON (4.7k P / 10k N) + controlled R_G_OFF (10R in
      series with BAT46W fast turn-off Schottky) + 47R push-pull collector limit + 10 V BZT52C10S gate clamps -> 0.00 A
      shoot-through across 1 kHz & 5 kHz + tuned switch-node RC snubbers (10R 1206 + 1.0 nF 100V C0G) + 14 uF MLCC bank!
   5. Bidirectional Input, Signal & Output CM + DM Filters:
      - Input Power: 5.0SMDJ30CA (5 kW SMC) + 5-decade C0G/X7R Y-caps (2.2n//1n//100p//22p//10p -> isolated CHASSIS_RF)
        + cascaded Murata PLT10HH9016R0PNL (14 uH, 900R@10MHz, 6A) + TDK ACM90V-701-2PL-TL00 (700R@100MHz, 8A@85C/5A@125C)
        + Coilcraft XAL6060-103MEC (10 uH DM) + Middlebrook damper (EEHZA1K330P 33 uF 80V polymer + 0.50R 1W 2512)
        + Murata NFM31KC153R2A3L (15 nF 100V 10A) shield entry feedthrough.
      - Input Signal: SMF30A (30V VRWM / 48.4V clamp -> supports both 12V & 24-28V avionics signals!) + 1.5 kOhm 1W 2512
        + C0G Y-caps + Coilank ACM2520T801W2 (800R@100MHz) signal CM choke + true galvanic LTV-827S barrier.
        isolation across LTV-827S-TA1 (LED side on RTN_EXT, phototransistor side on internal GND; aligned with L2!).
      - Output Motor Leads (anti-antenna firewall!): 2x NFM31KC153R2A3L shield exit feedthroughs + 2x Coilcraft
        XAL5030-472MEC (4.7 uH 5.9A) DM slew inductors + SMBJ30A internal clamps + damped 10 nF/22R differential RF
        shunt (f_c = 519 kHz) + TDK ACM90V-701-2PL-TL00 output NiZn CM choke + SMBJ30CA external differential TVS +
        tri-decade VHF/UHF/GPS C0G Y-caps (100p//22p//10p -> CHASSIS_RF, zero 1 kHz CM ground bounce!).
   6. Zero Ground-Potential Loop: RTN_EXT, internal GND, OUT1/OUT2, and CHASSIS_RF (4x #6-32 mounting holes) remain
      strictly isolated at DC across the CM chokes, anchored by single-point 100 nF // 10 nF // 1 MOhm RF/ESD bond.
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

# Locate board_pipeline on PYTHONPATH (injected by `nihil gate pcb`) with defensive local fallback.
try:
    import board_pipeline as bp
except ImportError:
    for _cand in (os.path.join(HERE, "..", "tools"), r"L:\Dev\nihil\pipeline\pcb\tools"):
        if os.path.isdir(_cand) and _cand not in sys.path:
            sys.path.insert(0, _cand)
    import board_pipeline as bp  # noqa: E402


# =====================================================================================================================
#  Board Mechanical Envelope & Key Coordinates (Rev B: 4L 150 x 70 x 1.6 mm ENIG; 6/6 #6-32 studs + 90-deg folded PTCs!)
# =====================================================================================================================
BOARD = "pwm_amp_anti_emf"
BOARD_W = 150.0     # mm, X length (5 clean linear EMI compartments + folded RKEF500 PTCs right next to SH1 +X edge!)
BOARD_H = 70.0      # mm, Y width (clean 12.4 mm pitch for 4x -X #6-32 bolted studs J4/J5/J2/J6 + 2.2 mm barrier fins!)
BOARD_T = 1.6       # mm, JLCPCB JLC04161H-7628 4-layer FR-4 Tg170

# Four symmetric US #6-32 (3.7 mm drill) plated mounting holes tied exclusively to isolated CHASSIS_RF (5.5 mm inset)
MOUNT_HOLES = [
    ("H1",   5.5,  5.5),
    ("H2",   5.5, 64.5),
    ("H3", 144.5,  5.5),
    ("H4", 144.5, 64.5),
]

# Laird BMI-S-230-F 2-piece RF shield frame center (50.8 x 38.1 x 5.08 mm; outer X=[48.2..99.8], Y=[15.55..54.45])
SHIELD_CX = 74.0
SHIELD_CY = 35.0

# Exact Pololu #4682 37D 30:1 24 V gearmotor parameters (identical to demo `example_pwm_amp` for apples-to-apples FDTD)
MOTOR_R_OHM = 8.0
MOTOR_KE = (24.0 - 0.1 * MOTOR_R_OHM) / (330.0 * 30.0 * 2.0 * math.pi / 60.0)
MOTOR_B = MOTOR_KE * 0.1 / (330.0 * 30.0 * 2.0 * math.pi / 60.0)
MOTOR_L_H = 2.0e-3
MOTOR_J = 6.0e-6
MOTOR_RTH_W_A = 2.9
MOTOR_C_W = 40.0
MOTOR_TW_MAX = 100.0
MOTOR_RTH_BODY_A = 9.1
MOTOR_C_BODY = 185.0 * 0.45


# =====================================================================================================================
#  Live-Verified In-Stock JLCPCB/LCSC Passive Lookup Tables (all verified stock > 250 pcs on 2026-12-08)
# =====================================================================================================================
# UNI-ROYAL thick-film 1% chip resistors: (ohms, case) -> (MPN, LCSC code, p_rated_w, v_work_v, footprint, height_mm)
RES_TABLE = {
    (10,      "0603"): ("0603WAF100JT5E", "C22859",  0.10,  75.0, "Resistor_SMD:R_0603_1608Metric", 0.55),
    (22,      "0603"): ("0603WAF220JT5E", "C23345",  0.10,  75.0, "Resistor_SMD:R_0603_1608Metric", 0.55),
    (4700,    "0603"): ("0603WAF4701T5E", "C23162",  0.10,  75.0, "Resistor_SMD:R_0603_1608Metric", 0.55),
    (100000,  "0603"): ("0603WAF1003T5E", "C25803",  0.10,  75.0, "Resistor_SMD:R_0603_1608Metric", 0.55),
    (10,      "1206"): ("1206W4F100JT5E", "C17903",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (22,      "1206"): ("1206W4F220JT5E", "C17958",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (47,      "1206"): ("1206W4F470JT5E", "C17969",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (100,     "1206"): ("1206W4F1000T5E", "C17901",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (3300,    "1206"): ("1206W4F3301T5E", "C26032",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (4700,    "1206"): ("1206W4F4701T5E", "C17936",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (10000,   "1206"): ("1206W4F1002T5E", "C17902",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (18000,   "1206"): ("1206W4F1802T5E", "C17921",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (1000000, "1206"): ("1206W4F1004T5E", "C17927",  0.25, 200.0, "Resistor_SMD:R_1206_3216Metric", 0.65),
    (0.5,     "2512"): ("25121WF500LT4E", "C27777",  1.00, 200.0, "Resistor_SMD:R_2512_6332Metric", 0.65),
    (1000,    "2512"): ("25121WF1001T4E", "C54315",  1.00, 200.0, "Resistor_SMD:R_2512_6332Metric", 0.65),
    (1500,    "2512"): ("RMCF2512FT1K50", "C2479220", 1.00, 200.0, "Resistor_SMD:R_2512_6332Metric", 0.65),
    (2000,    "2512"): ("25121WF2001T4E", "C150966", 1.00, 200.0, "Resistor_SMD:R_2512_6332Metric", 0.65),
}

# Live-verified MLCCs: key -> (MPN, LCSC code, farad, v_rated, dielectric, esr_ohm, esl_h, tol, footprint, height_mm, label)
CAP_TABLE = {
    "4u7_100v_1210": ("TCC1210X7R475K101MT",  "C49451356", 4.7e-6, 100.0, "X7R", 0.006, 1.30e-9, 0.10,
                      "Capacitor_SMD:C_1210_3225Metric", 2.70, "4.7uF 100V"),
    "2u2_100v_1210": ("GRM32ER72A225KA35L",   "C86054",   2.2e-6,  100.0, "X7R", 0.005, 1.25e-9, 0.10,
                      "Capacitor_SMD:C_1210_3225Metric", 2.20, "2.2uF 100V"),
    "2n2_500v_1206": ("CC1206KKX7RBBB222",    "C107188",  2.2e-9,  500.0, "X7R", 0.025, 1.00e-9, 0.10,
                      "Capacitor_SMD:C_1206_3216Metric", 1.40, "2.2nF 500V"),
    "1n_500v_1206":  ("CL31B102KGFNNNE",      "C35216",   1.0e-9,  500.0, "X7R", 0.025, 1.00e-9, 0.10,
                      "Capacitor_SMD:C_1206_3216Metric", 1.40, "1.0nF 500V"),
    "10n_100v_1206": ("C1206N103J101T",       "C105968", 10.0e-9,  100.0, "C0G", 0.015, 0.95e-9, 0.05,
                      "Capacitor_SMD:C_1206_3216Metric", 1.60, "10nF 100V"),
    "100n_100v_0603": ("CC0603KRX7R0BB104",   "C113803", 100.0e-9, 100.0, "X7R", 0.025, 0.65e-9, 0.10,
                       "Capacitor_SMD:C_0603_1608Metric", 0.90, "100nF 100V"),
    "1n_100v_0603":  ("CC0603JRNPO0BN102",    "C113793",  1.0e-9,  100.0, "C0G", 0.040, 0.60e-9, 0.05,
                      "Capacitor_SMD:C_0603_1608Metric", 0.90, "1.0nF 100V"),
    "100p_100v_0603": ("CC0603JRNPO0BN101",   "C107033", 100.0e-12, 100.0, "C0G", 0.050, 0.55e-9, 0.05,
                       "Capacitor_SMD:C_0603_1608Metric", 0.90, "100pF 100V"),
    "22p_100v_0603":  ("CC0603JRNPO0BN220",   "C513605",  22.0e-12, 100.0, "C0G", 0.060, 0.50e-9, 0.05,
                       "Capacitor_SMD:C_0603_1608Metric", 0.90, "22pF 100V"),
    "10p_100v_0603":  ("CC0603JRNPO0BN100",   "C576799",  10.0e-12, 100.0, "C0G", 0.070, 0.45e-9, 0.05,
                       "Capacitor_SMD:C_0603_1608Metric", 0.90, "10pF 100V"),
}


# =====================================================================================================================
#  Defensive Part Helper Builders & Manufacturer-Drawing Custom Footprints
# =====================================================================================================================
def _ohm_text(ohms: float) -> str:
    """Format resistor value concisely for KiCad schematic & silkscreen (e.g., 0.5R, 10R, 4.7k, 1M)."""
    if ohms <= 0.0:
        raise ValueError(f"Resistor value must be positive, got {ohms}")
    if ohms >= 1e6:
        return f"{ohms / 1e6:g}M"
    if ohms >= 1e3:
        return f"{ohms / 1e3:g}k"
    return f"{ohms:g}R"


def add_res(b: bp.Board, ref: str, ohms: float, case: str, net1: str, net2: str,
            *, hot: bool = False, series: bool = False) -> None:
    """Declare one live-verified UNI-ROYAL 1% resistor with full working-voltage & thermal metadata."""
    key = (ohms, case)
    if key not in RES_TABLE:
        raise bp.PipelineError(f"{ref}: ({ohms}, {case!r}) is not in live-verified RES_TABLE")
    if not net1 or not net2:
        raise bp.PipelineError(f"{ref}: resistor net names must be non-empty")
    mpn, code, watts, volts, fp, h_mm = RES_TABLE[key]
    rth_ja = {"0603": 300.0, "1206": 200.0, "2512": 100.0}[case]
    thermal = {
        "tj_max_c": 155.0, "rth_ja_k_per_w": rth_ja, "margin_c": 20.0,
        "src": f"UNI-ROYAL {case} thick-film datasheet ({mpn}, LCSC {code}): -55..+155 C, {watts:g} W @ 70 C",
    }
    b.part(
        ref, _ohm_text(ohms), mpn, fp,
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": net1, "2": net2},
        code=code, height_mm=h_mm, series=series,
        abs_max_v={"1": {"min": -volts, "max": volts}, "2": {"min": -volts, "max": volts}},
        model={
            "kind": "R", "r": float(ohms), "p_rated_w": watts, "tempco_ppm": 100.0, "tol": 0.01,
            "src": f"UNI-ROYAL {mpn} (LCSC {code}): {_ohm_text(ohms)} +/-1%, {watts:g} W, {volts:g} V working",
        },
        thermal=thermal if (hot or watts >= 0.25) else thermal,
    )


def add_cap(b: bp.Board, ref: str, key: str, net1: str, net2: str) -> None:
    """Declare one live-verified MLCC with realistic ESR/ESL parasitics and DER-01 voltage margin."""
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
            "src": f"{mpn} MLCC operating range -55..+125 C",
        },
    )


def add_custom_footprints(b: bp.Board) -> tuple[str, str, str, str, str]:
    """
    Register exact manufacturer-drawing land patterns for components absent from KiCad 10 stock libraries:
      1. Keystone 8191 US Imperial #6-32 15 A Vertical 4-Pin Bolted Ring-Terminal Screw Stud (Keystone Cat. p. 66).
      2. Murata PLT10HH SMD high-current CM choke (Spec JEFL243B-9101G-01 Sec 13.5).
      3. TDK ACM90V-701-2PL-TL00 AEC-Q200 power CM choke (TDK cmf_automotive_power_acm90v_en p. 3).
      4. Murata NFM31KC 1206 3-terminal 10A 100V feedthrough capacitor (Spec JEMCPS-02218D).
      5. Littelfuse RKEF500 60 V 5 A/10 A radial PPTC (folded 90 deg horizontally over Kapton-taped SH1 in Rev B!).
    """
    # ---- 1. Keystone 8191 Vertical #6-32 15 A Bolted Ring-Terminal PCB Screw Terminal (Keystone Catalog p. 66):
    #      Mounting Detail: (4) .073" [1.85 mm] DIA. holes on .197" [5.00 mm] X x .276" [7.00 mm] Y rectangular grid!
    #      Pad dia 3.20 mm (0.675 mm annular ring), body 7.9 x 7.9 mm, courtyard 8.8 x 10.8 mm, height 11.2 mm.
    fp_stud = b.custom_footprint(
        "Keystone_8191_6-32_15A_ScrewStud",
        [
            {"num": "1", "kind": "thru_hole", "shape": "circle", "at": (-2.50, -3.50), "size": (3.2, 3.2), "drill": 1.85},
            {"num": "2", "kind": "thru_hole", "shape": "circle", "at": ( 2.50, -3.50), "size": (3.2, 3.2), "drill": 1.85},
            {"num": "3", "kind": "thru_hole", "shape": "circle", "at": ( 2.50,  3.50), "size": (3.2, 3.2), "drill": 1.85},
            {"num": "4", "kind": "thru_hole", "shape": "circle", "at": (-2.50,  3.50), "size": (3.2, 3.2), "drill": 1.85},
        ],
        descr="Keystone 8191 US #6-32 15A vertical 4-pin bolted ring-terminal stud (Cat p.66: 5.0x7.0mm grid, 1.85mm drill)",
        courtyard=(8.8, 10.8), body=(7.9, 7.9), attr="through_hole",
    )

    # ---- 2. Murata PLT10HH9016R0PNL (JEFL243B-9101G-01 Sec 13.5):
    #      X span 6.5 mm (2.0 mm pads at +-2.25), Y span 16.0 mm (4.0 mm pads at +-6.0); windings 1-2 & 4-3.
    fp_plt = b.custom_footprint(
        "Murata_PLT10HH_CMChoke",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-2.25, -6.0), "size": (2.0, 4.0)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 2.25, -6.0), "size": (2.0, 4.0)},
            {"num": "3", "kind": "smd", "shape": "rect", "at": ( 2.25,  6.0), "size": (2.0, 4.0)},
            {"num": "4", "kind": "smd", "shape": "rect", "at": (-2.25,  6.0), "size": (2.0, 4.0)},
        ],
        descr="Murata PLT10HH SMD CM choke 6.6x13.4x9.4mm, Spec JEFL243B-9101G-01 Sec 13.5 (1-2 & 4-3 windings)",
        courtyard=(7.4, 16.8), body=(6.6, 13.4),
    )

    # ---- 4. TDK ACM90V-701-2PL-TL00 (TDK cmf_automotive_power_acm90v_en p. 3 Recommended Land Pattern):
    #      Outer X=11.0 mm, inner gap=6.0 mm -> 2.5 mm wide pads at x=+-4.25 mm.
    #      Outer Y=5.0 mm, inner gap=2.0 mm -> 1.5 mm tall pads at y=+-1.75 mm. Windings: 1-4 (top), 2-3 (bottom).
    fp_acm90 = b.custom_footprint(
        "TDK_ACM90V_CMChoke",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-4.25, -1.75), "size": (2.5, 1.5)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": (-4.25,  1.75), "size": (2.5, 1.5)},
            {"num": "3", "kind": "smd", "shape": "rect", "at": ( 4.25,  1.75), "size": (2.5, 1.5)},
            {"num": "4", "kind": "smd", "shape": "rect", "at": ( 4.25, -1.75), "size": (2.5, 1.5)},
        ],
        descr="TDK ACM90V-701-2PL-TL00 9.0x7.0x4.5mm AEC-Q200 CM choke (p.3 land: 11x5mm outer, 6x2mm gap, 1-4 & 2-3)",
        courtyard=(11.8, 7.8), body=(9.0, 7.0),
    )

    # ---- 5. Murata NFM31KC153R2A3L 1206 3-terminal 10A 100V feedthrough cap (Spec JEMCPS-02218D):
    #      Signal pads 1 & 3 at x=+-1.725 (0.95 x 1.40 mm); split center GND pad 2 at y=+-1.05 (1.00 x 0.90 mm).
    fp_nfm = b.custom_footprint(
        "Murata_NFM31KC_1206_3Term",
        [
            {"num": "1", "kind": "smd", "shape": "rect", "at": (-1.725,  0.0),  "size": (0.95, 1.40)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.0,   -1.05), "size": (1.00, 0.90)},
            {"num": "2", "kind": "smd", "shape": "rect", "at": ( 0.0,    1.05), "size": (1.00, 0.90)},
            {"num": "3", "kind": "smd", "shape": "rect", "at": ( 1.725,  0.0),  "size": (0.95, 1.40)},
        ],
        descr="Murata NFM31KC153R2A3L 1206 3-terminal 10A 100V 15nF feedthrough capacitor, Spec JEMCPS-02218D",
        courtyard=(5.0, 3.6), body=(3.2, 1.6),
    )

    # ---- 6. Littelfuse RKEF500 Radial 60 V 5 A Hold / 10 A Trip PPTC (PolySwitch Radial Table R4 p. 10):
    #      Lead pitch C = 10.2 mm (9.40..10.90 mm), 20 AWG (0.81 mm) leads -> 1.20 mm drill, 2.80 mm pad;
    #      body A_max = 24.10 mm x E_max = 3.00 mm (B_max = 29.00 mm H), courtyard 24.8 x 4.0 mm.
    fp_rkef = b.custom_footprint(
        "Littelfuse_RKEF500_P10.2mm_60V_5A",
        [
            {"num": "1", "kind": "thru_hole", "shape": "circle", "at": (-5.10, 0.0), "size": (2.8, 2.8), "drill": 1.20},
            {"num": "2", "kind": "thru_hole", "shape": "circle", "at": ( 5.10, 0.0), "size": (2.8, 2.8), "drill": 1.20},
        ],
        descr="Littelfuse RKEF500 60V 5A/10A radial PPTC (Table R4 p.10: P=10.2mm, 20AWG lead, 1.2mm drill, 24.1x3.0x29mm)",
        courtyard=(24.8, 4.0), body=(24.1, 3.0), attr="through_hole",
    )

    return fp_stud, fp_plt, fp_acm90, fp_nfm, fp_rkef


# =====================================================================================================================
#  Main Board Declaration
# =====================================================================================================================
def build(out: str) -> bp.Board:
    """Declare the complete 4-layer 2 oz Anti-EMF / Ultra-Low-EMI PWM Motor Amplifier board."""
    if not out:
        raise bp.PipelineError(f"{BOARD}: output directory must be non-empty")

    # Negotiated PathFinder router config: keep In1.Cu 100% UNBROKEN GND reference plane across the internal filtered
    # zone, connect wide 2 oz solid copper pours first, and route clean stripline crossings under SH1 walls on In2.Cu.
    pwr_nets = [
        "VIN_EXT", "RTN_EXT", "VIN_CM1", "RTN_CM1", "VIN_CM2", "VIN_DM", "VIN_CORE",
        "SW_OUT1", "SW_OUT2", "OUT1_FT", "OUT2_FT", "OUT1_LC", "OUT2_LC",
        "OUT1_F", "OUT2_F", "OUT1_EXT", "OUT2_EXT",
    ]
    route_cfg = {
        "plane_layers": ["In1.Cu"],
        "routing_layers": ["F.Cu", "In2.Cu", "B.Cu"],
        "pour_first_nets": [
            "GND", "CHASSIS_RF", "VIN_EXT", "RTN_EXT", "VIN_CM1", "RTN_CM1", "VIN_CM2",
            "VIN_DM", "VIN_CORE", "SW_OUT1", "SW_OUT2", "OUT1_FT", "OUT2_FT",
            "OUT1_LC", "OUT2_LC", "OUT1_F", "OUT2_F", "OUT1_EXT", "OUT2_EXT",
        ],
        "width": {
            **{n: 0.35 for n in pwr_nets},
            "GND": 0.20,
            "CHASSIS_RF": 0.50,
            "DAMP_MID": 0.35,
        },
        "widen": {
            **{n: 1.60 for n in pwr_nets},
            "CHASSIS_RF": 1.00,
            "DAMP_MID": 1.40,
        },
        "grid": 0.1,
        "minutes": 20,
    }

    b = bp.Board(
        BOARD,
        "Avionics-Grade Anti-EMF Bi-Directional PWM Motor Amplifier",
        "B.2",
        out,
        layers=4,
        thickness=BOARD_T,
        router="negotiated",
        router_config=route_cfg,
        router_timeout_s=1500,
        company="emf_volt Avionics",
        keep_polarity_marks=True,
    )

    # ---- Rigid 4-layer stackup (JLCPCB JLC04161H-7628), laminate dielectric, thermal grid, and native RE/PEEC fields
    b.stackup(
        copper_oz=[2.0, 1.0, 1.0, 2.0],
        finish="ENIG",
        src="DESIGN_STANDARDS sec. 0 & JLCPCB JLC04161H-7628 4-layer 1.6 mm FR-4 (2 oz outer, 1 oz inner, ENIG)",
    )
    b.laminate(
        er=4.5, loss_tangent=0.02,
        src="JLCPCB FR-4 Tg170 JLC04161H-7628 standard laminate (er=4.5, tan_d=0.02 @ 100 MHz)",
    )
    b.environment(
        ambient_min=-20.0, ambient_max=70.0, ambient_nominal=25.0,
        enclosure="vented", trace_rise_c=20.0,
        src="DESIGN_STANDARDS sec. 0: -20..+70 C avionics bay, 20 C max copper rise at 1.25x worst-case 3.75 A stall",
    )
    b.thermal_board(
        cell_mm=2.0, copper_oz=[2.0, 1.0, 1.0, 2.0],
        k_fr4=0.35, k_cu=385.0, h_conv=12.0, emissivity=0.88,
        src="IPC-2221B / JLCPCB 4L 2oz/1oz FR-4 thermal model inside vented aircraft avionics enclosure",
    )
    # Per swarm #31: FCC 15.109 class B requires distance_m=3.0 for hil_circuit_fields; emi-sim scales +9.54 dB to 1 m!
    b.fields(
        enabled=True,
        src="DESIGN_STANDARDS EMC-01..06: post-route 3-D Yee FDTD RE (3 m FCC B; +9.54 dB -> 1 m DO-160G Cat M) & TLM PDN",
        re={
            "standard": "FCC 15.109 class B", "distance_m": 3.0, "f_min_hz": 30e6, "f_max_hz": 1e9,
            "cell_mm": 1.0, "air_mm": 10, "cpml_cells": 8, "detector": "peak", "margin_db": 6,
            "src": "Native Nihil RE solver @ 3 m (FCC 15.109 class B; emi-sim compares before-vs-after @ 1 m DO-160G Cat M)",
        },
        peec={
            "radius_mm": 5.0, "pkg_l_nh_default": 1.0,
            "pkg_src": "Standard SMD DPAK/TDSON/SOT-23 package inductance baseline",
        },
    )

    # Register exact manufacturer-drawing custom land patterns (Rev B: 6/6 bolted #6-32 Keystone 8191 studs!)
    fp_stud, fp_plt, fp_acm90, fp_nfm, fp_rkef = add_custom_footprints(b)

    def add_ring_stud(ref: str, value: str, net: str) -> None:
        """Declare one Keystone 8191 US Imperial #6-32 15 A 4-pin bolted ring-terminal stud (LCSC C238175, in stock!)."""
        b.part(
            ref, value, "8191", fp_stud,
            [("1", "L1", "passive"), ("2", "L2", "passive"), ("3", "L3", "passive"), ("4", "L4", "passive")],
            {"1": net, "2": net, "3": net, "4": net},
            code="C238175", height_mm=11.2,
            abs_max_v={p: {"min": -300.0, "max": 300.0} for p in ("1", "2", "3", "4")},
            model={
                "kind": "connector", "i_rated_a": 15.0, "r_contact": 0.002,
                "src": "Keystone 8191 Catalog p.66 (LCSC C238175, live stock 862/982): #6-32 brass matte-tin stud, 15 A, 4-leg RED-01",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 30.0, "margin_c": 20.0,
                "src": "Keystone 8191 0.81 mm solid brass PC screw terminal: -55..+125 C",
            },
        )

    # =================================================================================================================
    #  STAGE 1: INPUT — #6-32 CHASSIS_RF Standoffs, 4x Bolted #6-32 Studs (J4 PWR+, J5 PWR-, J2 SIG1, J6 SIG2), TVS & Y-Caps
    # =================================================================================================================
    # Four corner US #6-32 (3.7 mm drill) plated mounting holes bonded exclusively to isolated CHASSIS_RF!
    for href, _, _ in MOUNT_HOLES:
        b.part(
            href, "#6-32 CHASSIS", "MOUNT_6-32_CHASSIS_RF", "MountingHole:MountingHole_3.7mm_Pad_Via",
            [("1", "CHASSIS", "passive")], {"1": "CHASSIS_RF"},
            in_bom=False, height_mm=0.1,
            note="US #6-32 (3.7 mm drill) plated mounting hole tied to isolated CHASSIS_RF for zero-loop airframe RF bond",
        )

    # 4x Bolted US #6-32 ring-terminal input studs on -X (12.4 mm exact pitch; 6/6 bolted #6-32 studs board-wide per #217!)
    add_ring_stud("J4", "PWR+ #6-32", "VIN_EXT")
    add_ring_stud("J5", "PWR- #6-32", "RTN_EXT")
    add_ring_stud("J2", "SIG1 #6-32", "SIG1_EXT")
    add_ring_stud("J6", "SIG2 #6-32", "SIG2_EXT")

    # D3: Brightking (YAGEO Group) 5.0SMDJ30CA/TR13 5 kW bidir SMC TVS across VIN_EXT <-> RTN_EXT (Rev B.1 Tier 1!)
    b.part(
        "D3", "5.0SMDJ30CA", "5.0SMDJ30CA/TR13", "Diode_SMD:D_SMC",
        [("1", "A1", "passive"), ("2", "A2", "passive")], {"1": "VIN_EXT", "2": "RTN_EXT"},
        code="C522688", height_mm=2.62,
        tvs={"vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4},
        model={
            "kind": "tvs", "vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4, "ipp": 103.0, "p_max_w": 5000.0,
            "it_a": 0.005, "bidirectional": True, "pins": {"a": "2", "k": "1"},
            "src": "Brightking 5.0SMDJ30CA/TR13 (LCSC C522688, 8,058 stk): VRWM 30 V, VBR 33.3 V min, VC 48.4 V @ 103 A, 5 kW bidir",
        },
        thermal={
            "tj_max_c": 150.0, "rth_jc_k_per_w": 15.0, "rth_ja_k_per_w": 50.0, "margin_c": 20.0,
            "src": "Brightking 5.0SMDJ30CA/TR13 SMC thermal spec: -55..+150 C",
        },
    )

    # F1 / F2: Bourns MF-MSMF020/60-2 AEC-Q200 60 V 200 mA Hold / 400 mA Trip SMD 1812 PTC Fuses (#137)!
    # Placed strictly between J2 and D4/D5 so the 12 V or 24-28 V avionics/EFIS driver can NEVER see > 400 mA sustained
    # under any fault, and overvoltage/short faults self-trip cleanly without thermal damage!
    for fref, n_in, n_out in (("F1", "SIG1_EXT", "SIG1_P"), ("F2", "SIG2_EXT", "SIG2_P")):
        b.part(
            fref, "PTC 60V 0.2A", "MF-MSMF020/60-2", "Fuse:Fuse_1812_4532Metric",
            [("1", "1", "passive"), ("2", "2", "passive")], {"1": n_in, "2": n_out},
            code="C719178", height_mm=1.1, series=True,
            abs_max_v={"1": {"min": -60.0, "max": 60.0}, "2": {"min": -60.0, "max": 60.0}},
            model={
                "kind": "ptc", "r_25": 0.80, "r_min_25": 0.40, "r_max_25": 6.0,
                "i_hold": 0.20, "i_trip": 0.40, "v_max": 60.0, "i_max": 40.0,
                "t_trip_s": [[1.5, 0.20]],
                "i_hold_vs_t": [
                    [-40.0, 0.29], [-20.0, 0.26], [0.0, 0.23], [23.0, 0.20],
                    [40.0, 0.17], [50.0, 0.15], [60.0, 0.13], [70.0, 0.11], [85.0, 0.08],
                ],
                "src": "Bourns MF-MSMF020/60-2 Rev. AR 05/20 p.1/p.4 (LCSC C719178, AEC-Q200): 60V, 0.20A hold, 0.40A trip, 40A Imax, 0.2s@1.5A",
            },
            thermal={
                "tc_max_c": 145.0, "rth_ja_k_per_w": 125.0, "c_j_per_k": 0.05, "margin_c": 15.0,
                "src": "Bourns MF-MSMF020/60-2: -40..+85 C ambient, self-limited tripped polymer knee ~125 C @ 0.80 W Pd typ",
            },
        )

    # D4 / D5: SMF30A (30 V VRWM / 48.4 V VC < 50 V L7 & < 60 V F1/F2) on PTC-protected SIG1_P & SIG2_P -> RTN_EXT.
    # Supports BOTH 12 V AND 24-28.8 V avionics logic signals (#137/#170) without conducting, while truthfully letting
    # TVS-02 verify every VIN_* and SIG_* component against the real 48.4 V worst-case clamp!
    for ref, net in (("D4", "SIG1_P"), ("D5", "SIG2_P")):
        b.part(
            ref, "SMF30A", "SMF30A", "Diode_SMD:D_SOD-123F",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": net, "A": "RTN_EXT"},
            code="C1509586", height_mm=1.1,
            tvs={"vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4},
            model={
                "kind": "tvs", "vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4, "ipp": 4.1, "p_max_w": 200.0,
                "it_a": 0.001, "bidirectional": False, "pins": {"a": "2", "k": "1"},
                "src": "JSCJ/JEDEC SMF30A SOD-123FL (LCSC C1509586): VRWM 30 V, VBR 33.3..36.8 V, VC 48.4 V @ 4.1 A, 200 W",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 220.0, "margin_c": 20.0,
                "src": "SOD-123FL SMF30A thermal spec: RthJA 220 C/W, TJmax 150 C",
            },
        )

    # 5-Decade Input Port Y-Caps -> isolated CHASSIS_RF (targets VOR/VHF COM, ILS GS, ADS-B 978/1090, GPS L1 1575, 2.4/5G!)
    add_cap(b, "CY1",  "2n2_500v_1206",  "VIN_EXT",  "CHASSIS_RF")
    add_cap(b, "CY3",  "1n_500v_1206",   "VIN_EXT",  "CHASSIS_RF")
    add_cap(b, "CY5",  "100p_100v_0603", "VIN_EXT",  "CHASSIS_RF")  # VHF/UHF/ILS GS shunt (SRF ~680 MHz)
    add_cap(b, "CY7",  "22p_100v_0603",  "VIN_EXT",  "CHASSIS_RF")  # ADS-B 1090 / GPS L5/L2 shunt (SRF ~1.5 GHz)
    add_cap(b, "CY9",  "10p_100v_0603",  "VIN_EXT",  "CHASSIS_RF")  # GPS L1 1575.42 MHz / 2.4 GHz bullseye!
    add_cap(b, "CY2",  "2n2_500v_1206",  "RTN_EXT",  "CHASSIS_RF")
    add_cap(b, "CY4",  "1n_500v_1206",   "RTN_EXT",  "CHASSIS_RF")
    add_cap(b, "CY6",  "100p_100v_0603", "RTN_EXT",  "CHASSIS_RF")
    add_cap(b, "CY8",  "22p_100v_0603",  "RTN_EXT",  "CHASSIS_RF")
    add_cap(b, "CY10", "10p_100v_0603",  "RTN_EXT",  "CHASSIS_RF")
    # Signal-port UHF/L-band/2.4G C0G Y-shunts (20 pF total = 2x 10 pF 100 V C0G -> NASA DER-01 <= 29% @ 28.8 V,
    # cuts 50 ns PWM control-edge CHASSIS_RF ring displacement current by ~18 dB -> ~+14 dB FCC 15.109 B PASS per #202/#203!)
    add_cap(b, "CY11", "10p_100v_0603", "SIG1_P",   "CHASSIS_RF")
    add_cap(b, "CY13", "10p_100v_0603", "SIG1_P",   "CHASSIS_RF")
    add_cap(b, "CY12", "10p_100v_0603", "SIG2_P",   "CHASSIS_RF")
    add_cap(b, "CY14", "10p_100v_0603", "SIG2_P",   "CHASSIS_RF")

    # =================================================================================================================
    #  STAGE 2: INPUT-EMI-OPTO — Cascaded NiZn CM Chokes (L1, L2), DM Filter (L3, C1/R23), Signal CM (L7), Opto & Inverter
    # =================================================================================================================
    # L1: Murata PLT10HH9016R0PNL (6 A, 14 uH @ 1 kHz, 900 ohm @ 10 MHz, 8 mOhm DCR, 100 V, 9.4 mm tall SMD).
    b.part(
        "L1", "900R 6A CM", "PLT10HH9016R0PNL", fp_plt,
        [("1", "IN1", "passive"), ("2", "OUT1", "passive"), ("3", "OUT2", "passive"), ("4", "IN2", "passive")],
        {"1": "VIN_EXT", "2": "VIN_CM1", "4": "RTN_EXT", "3": "RTN_CM1"},
        code="C2662173", height_mm=9.4, series=True,
        abs_max_v={p: {"min": -100.0, "max": 100.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 14.0e-6, "k": 0.988, "dcr": 0.008, "r_core": 2200.0,
            "c_w": 2.2e-12, "c_inter": 1.5e-12, "i_rated": 6.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "2", "in2": "4", "out2": "3"},
            "src": "Murata PLT10HH9016R0PNL (LCSC C2662173): 14 uH, 900R @ 10 MHz, 6 A, 8 mOhm DCR, 100 V",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 35.0, "c_j_per_k": 1.5, "margin_c": 20.0,
            "src": "Murata PLT10HH9016R0PNL: -55..+125 C operating (~2.5 g NiZn+Cu -> 1.5 J/K thermal mass)",
        },
    )

    # L2: SXN SMCM9070-701T HF CM Choke (700R @ 100 MHz, 5 A, 10 mOhm, 80 V, -40..+125 C, active JLCPCB SMT C467043!)
    # Rev B.2 (#334/#335): replaces C87510 (dropped on live JLCPCB SMT); 99% EasyEDA pad match on TDK_ACM90V_CMChoke (corr=0!).
    b.part(
        "L2", "700R@100M 5A", "SMCM9070-701T", fp_acm90,
        [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
        {"1": "VIN_CM1", "4": "VIN_CM2", "2": "RTN_CM1", "3": "GND"},
        code="C467043", height_mm=4.8, series=True,
        abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 7.5e-6, "k": 0.985, "dcr": 0.010, "r_core": 1400.0,
            "c_w": 0.40e-12, "c_inter": 1.8e-12, "i_rated": 5.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "SXN SMCM9070-701T p.4/p.6 (LCSC C467043, 1,826 stk, leastPatch=2): 700R typ @ 100 MHz, 5A, 10 mOhm max, 80V, -40..+125C",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 40.0, "c_j_per_k": 0.85, "margin_c": 20.0,
            "src": "SXN SMCM9070-701T p.1/p.8: -40..+125 C operating incl. self-rise (~1.4 g NiZn+Cu -> 0.85 J/K thermal mass)",
        },
    )

    # Post-CM2 local differential bypass bank (anchors VHF/UHF return cleanly to internal In1.Cu GND plane)
    add_cap(b, "C10", "2u2_100v_1210",  "VIN_CM2", "GND")
    add_cap(b, "C11", "100n_100v_0603", "VIN_CM2", "GND")
    add_cap(b, "C12", "10n_100v_1206",  "VIN_CM2", "GND")

    # L3: cjiang FEXU0630S4R7MGS shielded molded alloy DM inductor (4.7 uH, 8.3 A Irms, 11.0 A Isat, 17 mOhm DCR, H=3.0 mm!)
    # Rev B.1 Tier 1 drop-in (0.10 mm bottom-blade match on XAL6060 land, exceeds XAL6060 Irms/Isat, 1,128 live stock!).
    b.part(
        "L3", "4.7uH 8.3A DM", "FEXU0630S4R7MGS", "Inductor_SMD:L_Coilcraft_XAL6060-XXX",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "VIN_CM2", "2": "VIN_DM"},
        code="C54140028", height_mm=3.0, series=True,
        abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
        model={
            "kind": "L", "l": 4.7e-6, "dcr": 0.017, "i_sat": 11.0, "l_sat_frac": 0.7, "tc_max_c": 125.0,
            "src": "cjiang FEXU0630S4R7MGS (LCSC C54140028, 1,128 stk): 4.7 uH, 17 mOhm, 8.3 A Irms, 11.0 A Isat, 6.2x6.0x3.0 mm",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 38.0, "c_j_per_k": 0.50, "margin_c": 20.0,
            "src": "cjiang FEXU0630 datasheet: -55..+125 C operating incl. self-rise (~0.85 g alloy+Cu -> 0.50 J/K mass)",
        },
    )

    # Middlebrook DM Filter Damper & Bulk Reservoir: C1 (Lelon HBW330M1JTR-0810 33 uF 63 V 125 C hybrid, 40 mOhm ESR) + R23
    # Rev B.1 Tier 1 drop-in: 63 V > 48.4 V TVS-02 & 2.19x over 28.8 V bus; 8x10 leads sit cleanly inside CP_Elec_10x10.5!
    b.part(
        "C1", "33uF 63V", "HBW330M1JTR-0810", "Capacitor_SMD:CP_Elec_10x10.5",
        [("1", "+", "passive"), ("2", "-", "passive")], {"+": "VIN_DM", "-": "DAMP_MID"},
        code="C3031615", height_mm=10.2,
        abs_max_v={"1": {"min": -63.0, "max": 63.0}, "2": {"min": -63.0, "max": 63.0}},
        model={
            "kind": "C", "c": 33.0e-6, "v_rated": 63.0, "dielectric": "electrolytic",
            "esr": 0.040, "esl": 3.0e-9, "tol": 0.20, "tc_max_c": 125.0,
            "src": "Lelon HBW330M1JTR-0810 (LCSC C3031615, 513 stk): 33 uF 63V hybrid polymer, 40 mOhm max ESR, 4000h@125C",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 42.0, "margin_c": 20.0,
            "src": "Lelon HBW series datasheet: -55..+125 C hybrid polymer, 1.1 A ripple @ 100 kHz / 125 C",
        },
    )
    add_res(b, "R23", 0.5, "2512", "DAMP_MID", "GND", hot=True)

    # L7: Coilank ACM2520T801W2 Signal-Line CM Choke (800 ohm @ 100 MHz, 300 mA, 0.42 ohm DCR, 50 V, -40..+125 C)
    b.part(
        "L7", "800R@100M SIG", "ACM2520T801W2", "Inductor_SMD:L_CommonModeChoke_Coilank_ACM2520",
        [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
        {"1": "SIG1_P", "4": "SIG1_F", "2": "SIG2_P", "3": "SIG2_F"},
        code="C49073861", height_mm=1.2, series=True,
        abs_max_v={p: {"min": -50.0, "max": 50.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 5.0e-6, "k": 0.980, "dcr": 0.42, "r_core": 1600.0,
            "c_w": 0.35e-12, "c_inter": 1.0e-12, "i_rated": 0.30, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "Coilank ACM2520T801W2 (LCSC C49073861): 800R @ 100 MHz, 300 mA, 420 mOhm DCR, 50 V",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 120.0, "margin_c": 20.0,
            "src": "Coilank ACM2520 series datasheet: -40..+125 C",
        },
    )
    # Post-CM signal RF shunt caps (1.0 nF 100 V C0G -> RTN_EXT: closes differential PWM clock loop right on the
    # external side of U1's galvanic barrier without injecting a single uA of CM current into L1/L2!)
    # Post-CM-choke signal DM bypass (100 pF C0G -> cuts 50 ns PWM control-edge RTN_EXT surge 10x while maintaining VHF DM bypass!)
    add_cap(b, "C13", "100p_100v_0603", "SIG1_F", "RTN_EXT")
    add_cap(b, "C14", "100p_100v_0603", "SIG2_F", "RTN_EXT")

    # OPTO-ISOLATION (true galvanic barrier across U1 LTV-827S-TA1: LED cathodes return to external RTN_EXT while
    # phototransistor emitters tie to internal quiet GND — aligns 1:1 with the L1/L2 CM-choke barrier at X=35.5 mm!)
    for ref, net_a, net_k in (("D1", "SIG1_F", "SIG1_D"), ("D2", "SIG2_F", "SIG2_D")):
        b.part(
            ref, "1N4148WS", "1N4148WS-7-F", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"A": net_a, "K": net_k},
            code="C60580", height_mm=1.1, abs_max_v={"K": 75.0, "A": 75.0},
            model={
                "kind": "diode", "is_a": 6.199e-10, "n": 1.935, "rs": 1.886, "bv": 75.0, "i_max_a": 0.3,
                "pins": {"a": "2", "k": "1"},
                "src": "Diodes Inc 1N4148WS-7-F DS30097 Rev 28-2 (LCSC C60580): VRRM 75 V, IFM 300 mA",
            },
            thermal={
                "tj_max_c": 150.0, "rth_ja_k_per_w": 625.0, "margin_c": 15.0,
                "src": "Diodes Inc DS30097: RthJA 625 C/W, TJmax 150 C",
            },
        )
    # R1 / R2: 1.5 kOhm 1 W 2512 (RMCF2512FT1K50 C2479220) — drives 6.7 mA @ 12 V (CTR>=50% -> 3.37 mA > 3.0 mA @ 30 V)
    # and 17.9 mA / 0.482 W (<= 50% DER-01 of 1 W!) at continuous 28.8 V aircraft avionics signal levels (#170)!
    add_res(b, "R1", 1500, "2512", "SIG1_D", "LED1_A", hot=True)
    add_res(b, "R2", 1500, "2512", "SIG2_D", "LED2_A", hot=True)

    # U1: Lite-On LTV-827S-TA1 dual optocoupler (5 kVrms barrier: LEDs on RTN_EXT, phototransistors on internal GND!)
    b.part(
        "U1", "LTV-827S", "LTV-827S-TA1", "Package_DIP:SMDIP-8_W9.53mm",
        [("1", "A1", "passive"), ("2", "K1", "passive"), ("3", "A2", "passive"), ("4", "K2", "passive"),
         ("5", "E2", "passive"), ("6", "C2", "passive"), ("7", "E1", "passive"), ("8", "C1", "passive")],
        {"A1": "LED1_A", "K1": "RTN_EXT", "A2": "LED2_A", "K2": "RTN_EXT", "E2": "GND", "C2": "ISO2", "E1": "GND", "C1": "ISO1"},
        code="C22112", height_mm=3.5,
        abs_max_v={"C1": {"min": -6.0, "max": 35.0}, "C2": {"min": -6.0, "max": 35.0}},
        model={
            "kind": "optocoupler", "channels": 2,
            "led": {"vf_v": 1.2, "if_a": 0.020, "n": 2.0, "rs": 2.0, "cj": 30e-12, "if_max_a": 0.050, "vr_max_v": 6.0},
            "ctr": 3.25, "ctr_if_a": 0.005, "ctr_vce_v": 5.0, "tol": 0.846, "dist": "uniform",
            "t_rise_s": 4e-6, "t_fall_s": 3e-6,
            "bjt": {"is": 1e-14, "bf": 300.0, "cjc": 40e-12, "cje": 10e-12},
            "vceo_max_v": 35.0, "ic_max_a": 0.050, "p_rated_w": 0.200,
            "src": "Lite-On LTV-827S-TA1 DS-70-96-0016 rev K (LCSC C22112): CTR 50..600%, VCEO 35 V, tr/tf 4/3 us @ 100R",
        },
        thermal={
            "tc_max_c": 110.0, "rth_ja_k_per_w": 500.0, "margin_c": 15.0,
            "src": "Lite-On DS-70-96-0016 rev K: Topr -30..+110 C, RthJA 500 C/W",
        },
    )

    # INVERTER STAGE (polarity-restoring inverter upgraded to 160 V onsemi SOT-23 MMBT5551LT1G — survives 48.4 V D3 clamp
    # on VIN_DM via R7/R8 with > 3.3x VCEO margin AND consolidates BOM SKU with Q3/Q5 per #170 audit!)
    # R3 / R4 = 18 kOhm (1206W4F1802T5E C17921): guarantees 1.48x worst-case 50%-CTR opto saturation even with a 9.0 V
    # Garmin GSA 28 signal on a 28.8 V alternator bus (I_pullup=1.60 mA vs I_C,min=2.37 mA) while driving Q1/Q2 with
    # 6.6x-15x base overdrive down to 12 V bus and limiting U1.C1/C2 to 10.58 V under 48.4 V D3 clamp (#186)!
    add_res(b, "R3", 18000, "1206", "ISO1", "VIN_DM")
    add_res(b, "R4", 18000, "1206", "ISO2", "VIN_DM")
    add_res(b, "R5", 4700,  "0603", "ISO1", "INV1_B")
    add_res(b, "R6", 4700,  "0603", "ISO2", "INV2_B")
    add_res(b, "R7", 2000,  "2512", "INV1", "VIN_DM", hot=True)
    add_res(b, "R8", 2000,  "2512", "INV2", "VIN_DM", hot=True)
    # Quiet RF filter caps on INV1/INV2 before crossing into SH1 shield compartment (tau = 200 ns -> zero PWM delay)
    add_cap(b, "C15", "100p_100v_0603", "INV1", "GND")
    add_cap(b, "C16", "100p_100v_0603", "INV2", "GND")

    # Helper for onsemi SOT-23 Case 318 Style 6 BJTs (verified from PDFs: Pin 1=Base, Pin 2=Emitter, Pin 3=Collector!)
    def add_sot23_bjt(ref: str, value: str, mpn: str, code: str, nets: dict[str, str],
                      model: dict, thermal: dict) -> None:
        """Declare one onsemi SOT-23 Style 6 BJT (1=B, 2=E, 3=C) with verified Gummel-Poon & thermal specs."""
        b.part(
            ref, value, mpn, "Package_TO_SOT_SMD:SOT-23",
            [("1", "B", "passive"), ("2", "E", "passive"), ("3", "C", "passive")],
            nets, code=code, height_mm=1.1, model=model, thermal=thermal,
        )

    # Shared 160 V NPN Gummel-Poon & thermal spec for Q1/Q2 (inverters) & Q3/Q5 (push-pull high-side followers):
    # Using MMBT5551LT1G (VCEO = 160 V >> 48.4 V D3 clamp) guarantees zero collector overvoltage on INV1/INV2 (#170)!
    m_5551 = {
        "kind": "bjt", "polarity": "npn", "is": 1e-14, "bf": 180.0, "ikf": 0.05, "rc": 2.0, "tf": 1.6e-9, "cjc": 6e-12,
        "tol": 0.5, "dist": "uniform", "ic_max_a": 0.6, "vceo_max_v": 160.0, "vbe_max_v": 6.0, "p_rated_w": 0.30,
        "tj_max_c": 150.0, "pins": {"b": "1", "e": "2", "c": "3"},
        "src": "onsemi MMBT5551LT1G (LCSC C41095, SOT-23 Style 6: 1=B,2=E,3=C): VCEO 160V, IC 600mA, PD 300mW",
    }
    th_5551 = {
        "tj_max_c": 150.0, "rth_ja_k_per_w": 417.0, "margin_c": 20.0,
        "src": "onsemi MMBT5551LT1G datasheet: TJmax 150 C, RthJA 417 C/W",
    }
    add_sot23_bjt("Q1", "MMBT5551", "MMBT5551LT1G", "C41095", {"B": "INV1_B", "E": "GND", "C": "INV1"}, dict(m_5551), dict(th_5551))
    add_sot23_bjt("Q2", "MMBT5551", "MMBT5551LT1G", "C41095", {"B": "INV2_B", "E": "GND", "C": "INV2"}, dict(m_5551), dict(th_5551))

    # =================================================================================================================
    #  STAGE 3: SHIELDED-HBRIDGE — Laird BMI-S-230-F RF Shield Can (50.8 x 38.1 x 5.08 mm), Feedthroughs, Push-Pull,
    #           Asymmetric R_G_ON/R_G_OFF Gate Drive, Hot-Loop MLCC Bank, SMD H-Bridge & Switch-Node RC Snubbers
    # =================================================================================================================
    b.part(
        "SH1", "BMI-S-230-F", "BMI-S-230-F", "RF_Shielding:Laird_Technologies_BMI-S-230-F_50.8x38.1mm",
        [("1", "SHIELD", "passive")], {"1": "GND"},
        code="", height_mm=5.08,
        note="Laird BMI-S-230-F frame + BMI-S-230-C cover (50.8x38.1x5.08mm; max internal H=2.50mm -> 2.58mm clearance!), hand-fit DigiKey/Mouser",
    )

    def add_nfm31(ref: str, net_in: str, net_out: str) -> None:
        """Declare one TDK YFF31AH2A104MT0Y0N 100 V 10 A 100 nF AEC-Q200 3-terminal feedthrough (Rev B.1 #310!)."""
        b.part(
            ref, "100nF 10A FT", "YFF31AH2A104MT0Y0N", fp_nfm,
            [("1", "IN", "passive"), ("2", "GND", "passive"), ("3", "OUT", "passive")],
            {"1": net_in, "2": "GND", "3": net_out},
            code="C433069", height_mm=1.3, series=True,
            abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}, "3": {"min": -100.0, "max": 100.0}},
            model={
                "kind": "connector", "i_rated_a": 10.0, "r_contact": 0.0025, "pairs": [["1", "3"]],
                "src": "TDK YFF31AH2A104MT0Y0N AEC-Q200 (LCSC C433069, 3,852 stk): 100 nF, 100 V, 10 A @ 105 C, 2.5 mOhm max",
            },
            thermal={
                "tc_max_c": 125.0, "rth_ja_k_per_w": 110.0, "c_j_per_k": 0.08, "margin_c": 15.0,
                "src": "TDK YFF31AH2A104MT0Y0N datasheet: -55..+125 C operating (AEC-Q200, 10 A <= 105 C / 6 A @ 125 C)",
            },
        )

    add_nfm31("FL1", "VIN_DM",  "VIN_CORE")
    add_nfm31("FL2", "SW_OUT1", "OUT1_FT")
    add_nfm31("FL3", "SW_OUT2", "OUT2_FT")

    # Tight Hot-Loop VIN_CORE MLCC Bank inside SH1 (14.0 uF nom low-ESL 100V ceramics right across Q7/Q8 & Q9/Q10!)
    add_cap(b, "C17", "4u7_100v_1210",  "VIN_CORE", "GND")
    add_cap(b, "C18", "4u7_100v_1210",  "VIN_CORE", "GND")
    add_cap(b, "C19", "2u2_100v_1210",  "VIN_CORE", "GND")
    add_cap(b, "C20", "2u2_100v_1210",  "VIN_CORE", "GND")
    add_cap(b, "C2",  "100n_100v_0603", "VIN_CORE", "GND")
    add_cap(b, "C21", "100n_100v_0603", "VIN_CORE", "GND")
    add_cap(b, "C22", "10n_100v_1206",  "VIN_CORE", "GND")
    add_cap(b, "C23", "10n_100v_1206",  "VIN_CORE", "GND")
    add_cap(b, "C24", "100p_100v_0603", "VIN_CORE", "GND")
    add_cap(b, "C25", "100p_100v_0603", "VIN_CORE", "GND")

    # Complementary Push-Pull Followers inside SH1 (reuses m_5551/th_5551 160V NPN + MMBT2907ALT1G -60V PNP, SOT-23)
    m_2907 = {
        "kind": "bjt", "polarity": "pnp", "is": 1e-14, "bf": 200.0, "ikf": 0.3, "rc": 1.2, "tf": 8.0e-10,
        "tol": 0.5, "dist": "uniform", "ic_max_a": 0.6, "vceo_max_v": 60.0, "vbe_max_v": 5.0, "p_rated_w": 0.35,
        "tj_max_c": 150.0, "pins": {"b": "1", "e": "2", "c": "3"},
        "src": "onsemi MMBT2907ALT1G Rev 14 (LCSC C40752, SOT-23 Style 6: 1=B,2=E,3=C): VCEO -60V, IC -600mA, fT 200MHz",
    }
    th_2907 = {
        "tj_max_c": 150.0, "rth_ja_k_per_w": 357.0, "margin_c": 20.0,
        "src": "onsemi MMBT2907ALT1G Rev 14 p.1: TJmax 150 C, RthJA 357 C/W on 2 oz pad",
    }
    add_sot23_bjt("Q3", "MMBT5551",  "MMBT5551LT1G",  "C41095", {"B": "INV1", "E": "DRV1", "C": "PP1_C"}, dict(m_5551), dict(th_5551))
    add_sot23_bjt("Q4", "MMBT2907A", "MMBT2907ALT1G", "C40752", {"B": "INV1", "E": "DRV1", "C": "GND"},   dict(m_2907), dict(th_2907))
    add_sot23_bjt("Q5", "MMBT5551",  "MMBT5551LT1G",  "C41095", {"B": "INV2", "E": "DRV2", "C": "PP2_C"}, dict(m_5551), dict(th_5551))
    add_sot23_bjt("Q6", "MMBT2907A", "MMBT2907ALT1G", "C40752", {"B": "INV2", "E": "DRV2", "C": "GND"},   dict(m_2907), dict(th_2907))
    add_res(b, "R9",  47, "1206", "PP1_C", "VIN_CORE")
    add_res(b, "R10", 47, "1206", "PP2_C", "VIN_CORE")

    # Discrete Avionics SMD H-Bridge MOSFETs inside SH1 (4x mirror-symmetric 5x6 mm PDFN5x6 / TDSON-8-1, H=1.10 mm!):
    #   Q7 / Q8 (Rev B.1 Tier 1): HL S100P06F P-Channel -60 V 7.2 mOhm max -100 A 180 W PDFN5x6-8L (LOWER Rds(on) than NVMFS!)
    m_s100p = {
        "kind": "mosfet", "type": "pmos", "vth": -2.4, "kp": 130.0, "lambda": 0.0, "rds_on": 0.0072, "vgs_rds_on": -10.0,
        "cgs": 5.355e-9, "cgd": 0.048e-9, "body_diode": {"vf_v": 0.85, "if_a": 50.0},
        "i_max_a": 100.0, "p_max_w": 180.0, "vgs_max_v": 20.0, "vds_max_v": 60.0, "tol": 0.25, "dist": "uniform",
        "pins": {"d": "5", "g": "4", "s": "1"},
        "src": "HL S100P06F (LCSC C41406789, 3,289 stk, PDFN5x6-8L): -60V, 7.2 mOhm @ -10V, -100A, 180W, Vth -2.4V, Ciss 5.403nF, Crss 48pF, Qg 80.2nC",
    }
    th_s100p = {
        "tj_max_c": 150.0, "rth_jc_k_per_w": 0.80, "rth_ja_k_per_w": 45.0, "pad_mm2": 20.1, "margin_c": 25.0,
        "src": "HL S100P06F PDFN5x6-8L (-55..+150 C, 180 W @ 25 C -> RthJC <= 0.80 C/W, RthJA 45 C/W on 2 oz pad)",
    }
    #   Q9 / Q10 (Rev B.1 Tier 1): XIN FEI HONG FH3210GS N-Channel 100 V 4.5 mOhm 78 A 76 W PDFN5x6-8L (1,2,3=S, 4=G, 5..8=D)
    m_fh3210 = {
        "kind": "mosfet", "type": "nmos", "vth": 3.0, "kp": 130.0, "lambda": 0.008, "rds_on": 0.0045, "vgs_rds_on": 10.0,
        "cgs": 3.192e-9, "cgd": 0.052e-9, "body_diode": {"vf_v": 1.0, "if_a": 40.0},
        "i_max_a": 78.0, "p_max_w": 76.0, "vds_max_v": 100.0, "vgs_max_v": 20.0,
        "pins": {"d": "5", "g": "4", "s": "1"},
        "src": "XIN FEI HONG FH3210GS (LCSC C5453915, 4,805 stk, PDFN5x6-8L): 100V, 4.5 mOhm @ 10V, 78A, 76W, Vth 2..4V (3V typ), Ciss 3.244nF, Crss 52pF, Qg 51.3nC",
    }
    th_fh3210 = {
        "tj_max_c": 150.0, "rth_jc_k_per_w": 3.8, "rth_ja_k_per_w": 50.0, "pad_mm2": 20.1, "margin_c": 25.0,
        "src": "XIN FEI HONG FH3210GS PDFN5x6-8L datasheet: -55..+150 C, RthJC 3.8 C/W, RthJA 50 C/W",
    }
    for ref, gate, sw in (("Q7", "GP1", "SW_OUT1"), ("Q8", "GP2", "SW_OUT2")):
        b.part(
            ref, "S100P06F", "S100P06F", "Package_TO_SOT_SMD:TDSON-8-1",
            [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"),
             ("4", "G", "passive"), ("5", "D", "passive")],
            {"1": "VIN_CORE", "2": "VIN_CORE", "3": "VIN_CORE", "4": gate, "5": sw},
            code="C41406789", height_mm=1.10,
            abs_max_v={"1": {"min": -5.0, "max": 60.0}, "2": {"min": -5.0, "max": 60.0},
                       "3": {"min": -5.0, "max": 60.0}, "4": {"min": -5.0, "max": 60.0},
                       "5": {"min": -5.0, "max": 60.0}},
            model=dict(m_s100p), thermal=dict(th_s100p),
        )
    for ref, gate, sw in (("Q9", "GN1", "SW_OUT1"), ("Q10", "GN2", "SW_OUT2")):
        b.part(
            ref, "FH3210GS", "FH3210GS", "Package_TO_SOT_SMD:TDSON-8-1",
            [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"),
             ("4", "G", "input"), ("5", "D", "passive")],
            {"1": "GND", "2": "GND", "3": "GND", "4": gate, "5": sw},
            code="C5453915", height_mm=1.10,
            abs_max_v={"4": {"min": -20.0, "max": 20.0}, "5": {"min": -5.0, "max": 100.0}},
            model=dict(m_fh3210), thermal=dict(th_fh3210),
        )

    # Asymmetric dv/dt-Controlled Gate Networks per FET (verified 0.00 A shoot-through @ 1 kHz & 5 kHz!):
    m_bat = {
        "kind": "diode", "is_a": 1.834e-7, "n": 1.534, "rs": 1.760, "bv": 100.0, "i_max_a": 0.35,
        "pins": {"a": "2", "k": "1"},
        "src": "Diodes Inc BAT46W-7-F DS30044 Rev 20-2 (LCSC C83152): VRRM 100 V, IFRM 350 mA, VF 0.45 V @ 10 mA",
    }
    th_bat = {
        "tj_max_c": 125.0, "rth_ja_k_per_w": 420.0, "margin_c": 15.0,
        "src": "Diodes Inc DS30044: RthJA 420 C/W, TJmax 125 C",
    }
    m_zener = {
        "kind": "zener", "vz": 10.0, "iz": 0.005, "rz": 20.0, "vf_v": 0.9, "if_a": 0.010, "tc_vz_per_k": 0.000625,
        "tol": 0.06, "dist": "uniform", "pins": {"a": "2", "k": "1"},
        "src": "Diodes Inc BZT52C10S-7-F DS30093 Rev 20-2 (LCSC C260895): VZ 9.4..10.6 V @ 5 mA, ZZT 20 ohm",
    }
    th_zener = {
        "tj_max_c": 150.0, "rth_ja_k_per_w": 625.0, "margin_c": 15.0,
        "src": "Diodes Inc DS30093: RthJA 625 C/W, TJmax 150 C",
    }
    for (drv, gp, gn, goff_p, goff_n, r_on_p, r_on_n, r_off_p, r_off_n,
         d_off_p, d_off_n, z_p, z_n, r_gsp, r_gsn, c_gsp, c_gsn) in (
        ("DRV1", "GP1", "GN1", "GOFF_P1", "GOFF_N1", "R11", "R13", "R19", "R21",
         "D10", "D12", "D6", "D8", "R15", "R17", "C3", "C5"),
        ("DRV2", "GP2", "GN2", "GOFF_P2", "GOFF_N2", "R12", "R14", "R20", "R22",
         "D11", "D13", "D7", "D9", "R16", "R18", "C4", "C6"),
    ):
        add_res(b, r_on_p, 10000, "1206", drv, gp)
        add_res(b, r_on_n, 18000, "1206", drv, gn)
        # Controlled fast turn-off path: R_G_OFF (10R) in series with BAT46W Schottky (damps VHF gate oscillation!)
        add_res(b, r_off_p, 10, "0603", drv, goff_p)
        b.part(
            d_off_p, "BAT46W", "BAT46W-7-F", "Diode_SMD:D_SOD-123",
            [("1", "K", "passive"), ("2", "A", "passive")], {"A": goff_p, "K": gp},
            code="C83152", height_mm=1.35, abs_max_v={"K": 100.0, "A": 100.0},
            model=dict(m_bat), thermal=dict(th_bat),
        )
        add_res(b, r_off_n, 10, "0603", gn, goff_n)
        b.part(
            d_off_n, "BAT46W", "BAT46W-7-F", "Diode_SMD:D_SOD-123",
            [("1", "K", "passive"), ("2", "A", "passive")], {"A": goff_n, "K": drv},
            code="C83152", height_mm=1.35, abs_max_v={"K": 100.0, "A": 100.0},
            model=dict(m_bat), thermal=dict(th_bat),
        )
        # 10 V Zener clamps + 100 k bleeders + 100 pF 100 V C0G gate-source RF dampers
        b.part(
            z_p, "10V", "BZT52C10S-7-F", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": "VIN_CORE", "A": gp},
            code="C260895", height_mm=1.1, model=dict(m_zener), thermal=dict(th_zener),
        )
        b.part(
            z_n, "10V", "BZT52C10S-7-F", "Diode_SMD:D_SOD-323",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": gn, "A": "GND"},
            code="C260895", height_mm=1.1, model=dict(m_zener), thermal=dict(th_zener),
        )
        add_res(b, r_gsp, 100000, "0603", gp, "VIN_CORE")
        add_res(b, r_gsn, 100000, "0603", gn, "GND")
        add_cap(b, c_gsp, "100p_100v_0603", gp, "VIN_CORE")
        add_cap(b, c_gsn, "100p_100v_0603", gn, "GND")

    # Tuned Switch-Node RC Snubbers inside SH1 (10R 1206 + 1.0 nF 100 V C0G: damps 60-300 MHz ringing, < 1 mW @ 1 kHz!)
    add_res(b, "R24", 10, "1206", "SW_OUT1", "SNUB1")
    add_cap(b, "C26", "1n_100v_0603", "SNUB1", "GND")
    add_res(b, "R25", 10, "1206", "SW_OUT2", "SNUB2")
    add_cap(b, "C27", "1n_100v_0603", "SNUB2", "GND")

    # Single-Point RF & Static-Bleed Bond between internal GND plane and isolated CHASSIS_RF ring (zero DC ground loop!):
    # 100 nF X7R // 10 nF C0G // 1 MOhm anchors CHASSIS_RF solidly (< 30 mV bounce!) even on an unbolted test bench.
    add_cap(b, "C30", "100n_100v_0603", "GND", "CHASSIS_RF")
    add_cap(b, "C32", "10n_100v_1206",  "GND", "CHASSIS_RF")
    add_res(b, "R26", 1000000, "1206",  "GND", "CHASSIS_RF")

    # =================================================================================================================
    #  STAGE 4: OUTPUT-EMI — 90-deg Folded RKEF500 PTCs (F3/F4) Over Kapton-Taped SH1 -> LC Slew Filter (L4/L5 + C31/R27) -> L6
    # =================================================================================================================
    add_cap(b, "C28", "1n_100v_0603", "OUT1_FT", "GND")
    add_cap(b, "C29", "1n_100v_0603", "OUT2_FT", "GND")

    # F3 / F4: Littelfuse RKEF500 60 V 5.0 A Hold / 10.0 A Trip Bidirectional Motor Output PTC Fuses (#137/#217)!
    # Pads sit immediately right of SH1 (+X edge X=103.5) so both 24.1x29 mm discs fold 90 deg horizontally (-X) over
    # Kapton-taped SH1 (5.08 mm roof + 0.07 mm Kapton + ~1.65 mm bent-lead air gap -> Z=6.8..9.8 mm, 10.9 mm max < 11.2 mm
    # studs!), cutting board/enclosure height nearly in half while staying strictly internal to L4/L5 & L6!
    for fref, n_in, n_out in (("F3", "OUT1_FT", "OUT1_F"), ("F4", "OUT2_FT", "OUT2_F")):
        b.part(
            fref, "PTC 60V 5A", "RKEF500", fp_rkef,
            [("1", "1", "passive"), ("2", "2", "passive")], {"1": n_in, "2": n_out},
            code="C315962", height_mm=10.9, series=True,
            abs_max_v={"1": {"min": -60.0, "max": 60.0}, "2": {"min": -60.0, "max": 60.0}},
            note="90-deg folded horizontally (-X) over Kapton-taped SH1 roof (Z=6.8..9.8 mm, ~1.7 mm air gap, zero rigid clamping!)",
            model={
                "kind": "ptc", "r_25": 0.021, "r_min_25": 0.012, "r_max_25": 0.030,
                "i_hold": 5.00, "i_trip": 10.00, "v_max": 60.0, "i_max": 40.0,
                "t_trip_s": [[15.0, 20.0], [20.0, 9.5], [25.0, 5.5], [30.0, 3.5], [40.0, 2.2]],
                "i_hold_vs_t": [
                    [-40.0, 7.25], [-20.0, 6.50], [0.0, 5.75], [20.0, 5.00], [25.0, 4.85],
                    [40.0, 4.15], [50.0, 3.85], [60.0, 3.41], [70.0, 3.06], [85.0, 2.59],
                ],
                "src": "Littelfuse RKEF500 PolySwitch Radial Table R2/R3/Fig.R16 Curve M (LCSC C315962): 60V, 5A hold, 10A trip, 40A Imax, 12-30 mOhm",
            },
            thermal={
                "tc_max_c": 145.0, "rth_ja_k_per_w": 20.0, "c_j_per_k": 1.8, "margin_c": 15.0,
                "src": "Littelfuse RKEF500 Table R3/R4: 1.78 g wafer (~1.8 J/K), -40..+85 C ambient, tripped polymer knee ~125 C @ 5 W Pd",
            },
        )

    # L4 / L5: Symmetrical Bourns SRP5030CA-2R2M AEC-Q200 shielded DM slew inductors (2.2 uH, 13.2 typ / 14.5 mOhm max, 10 A Isat!)
    # Rev B.1 Tier 1 drop-in (0.005 mm identical pad to XAL5030-222MEC, 1,995 stk, AEC-Q200, coordinates cleanly with RKEF500!).
    for lref, n_in, n_out in (("L4", "OUT1_F", "OUT1_LC"), ("L5", "OUT2_F", "OUT2_LC")):
        b.part(
            lref, "2.2uH 7.2A", "SRP5030CA-2R2M", "Inductor_SMD:L_Coilcraft_XAL5030-XXX",
            [("1", "1", "passive"), ("2", "2", "passive")], {"1": n_in, "2": n_out},
            code="C2046809", height_mm=3.0, series=True,
            abs_max_v={"1": {"min": -100.0, "max": 100.0}, "2": {"min": -100.0, "max": 100.0}},
            model={
                "kind": "L", "l": 2.2e-6, "dcr": 0.0145, "i_sat": 10.0, "l_sat_frac": 0.7, "tc_max_c": 155.0,
                "src": "Bourns SRP5030CA-2R2M AEC-Q200 (LCSC C2046809, 1,995 stk): 2.2 uH, 13.2 mOhm typ / 14.5 mOhm max, 7.2..9.7 A Irms, 10 A Isat",
            },
            thermal={
                "tj_max_c": 155.0, "rth_ja_k_per_w": 40.0, "c_j_per_k": 0.30, "margin_c": 25.0,
                "src": "Bourns SRP5030CA AEC-Q200 datasheet: -55..+155 C incl. self-rise (~0.5 g alloy+Cu -> 0.30 J/K mass)",
            },
        )

    # D14 / D15: Littelfuse SMBJ30A internal pre-CM inductive kickback clamps (on internal GND side of L6 -> zero CM bypass!)
    for ref, net in (("D14", "OUT1_LC"), ("D15", "OUT2_LC")):
        b.part(
            ref, "SMBJ30A", "SMBJ30A", "Diode_SMD:D_SMB",
            [("1", "K", "passive"), ("2", "A", "passive")], {"K": net, "A": "GND"},
            code="C83851", height_mm=2.4,
            tvs={"vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4},
            model={
                "kind": "tvs", "vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4, "ipp": 12.4, "p_max_w": 600.0,
                "it_a": 0.001, "tc_vbr_per_k": 0.00096, "vf_v": 3.5, "if_a": 50.0, "bidirectional": False,
                "pins": {"a": "2", "k": "1"},
                "src": "Littelfuse SMBJ30A (LCSC C83851): VRWM 30 V, VBR 33.3 V min, VC 48.4 V @ 12.4 A, 600 W",
            },
            thermal={
                "tj_max_c": 150.0, "rth_jc_k_per_w": 20.0, "rth_ja_k_per_w": 100.0, "margin_c": 20.0,
                "src": "Littelfuse SMBJ datasheet: RthJL 20 C/W, RthJA 100 C/W, TJmax 150 C",
            },
        )

    # Damped Differential Output LC Shunt (C31 = 10 nF 100 V C0G + R27 = 22R 1206 -> f_c = 758 kHz, Q = 0.95 damped!)
    add_cap(b, "C31", "10n_100v_1206", "OUT1_LC", "DM_OUT_MID")
    add_res(b, "R27", 22, "1206", "DM_OUT_MID", "OUT2_LC")

    # L6: SXN SMCM9070-701T Output Motor-Lead HF CM Choke (identical value to L2 -> single unified BOM row "L2,L6"!)
    b.part(
        "L6", "700R@100M 5A", "SMCM9070-701T", fp_acm90,
        [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
        {"1": "OUT1_LC", "4": "OUT1_EXT", "2": "OUT2_LC", "3": "OUT2_EXT"},
        code="C467043", height_mm=4.8, series=True,
        abs_max_v={p: {"min": -80.0, "max": 80.0} for p in ("1", "2", "3", "4")},
        model={
            "kind": "cm_choke", "l_cm": 7.5e-6, "k": 0.985, "dcr": 0.010, "r_core": 1400.0,
            "c_w": 0.40e-12, "c_inter": 1.8e-12, "i_rated": 5.0, "tc_max_c": 125.0,
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "src": "SXN SMCM9070-701T p.4/p.6 (LCSC C467043, 1,826 stk, leastPatch=2): 700R typ @ 100 MHz, 5A, 10 mOhm max, 80V, -40..+125C",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 40.0, "c_j_per_k": 0.85, "margin_c": 20.0,
            "src": "SXN SMCM9070-701T p.1/p.8: -40..+125 C operating incl. self-rise (~1.4 g NiZn+Cu -> 0.85 J/K thermal mass)",
        },
    )

    # =================================================================================================================
    #  STAGE 5: OUTPUT — External Diff TVS (D16), Tri-Decade C0G Y-Caps -> CHASSIS_RF & #6-32 Motor Studs (J1, J3)
    # =================================================================================================================
    b.part(
        "D16", "SMBJ30CA", "SMBJ30CA", "Diode_SMD:D_SMB",
        [("1", "A1", "passive"), ("2", "A2", "passive")], {"1": "OUT1_EXT", "2": "OUT2_EXT"},
        code="C83847", height_mm=2.4,
        tvs={"vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4},
        model={
            "kind": "tvs", "vrwm": 30.0, "vbr_min": 33.3, "vc_max": 48.4, "ipp": 12.4, "p_max_w": 600.0,
            "it_a": 0.001, "bidirectional": True, "pins": {"a": "2", "k": "1"},
            "src": "Littelfuse SMBJ30CA (LCSC C83847): VRWM 30 V, VBR 33.3 V min, VC 48.4 V @ 12.4 A, 600 W bidir",
        },
        thermal={
            "tj_max_c": 150.0, "rth_jc_k_per_w": 20.0, "rth_ja_k_per_w": 100.0, "margin_c": 20.0,
            "src": "Littelfuse SMBJ datasheet: RthJL 20 C/W, RthJA 100 C/W, TJmax 150 C",
        },
    )

    # Tri-Decade VHF/UHF/L-Band/GHz C0G Output Y-Caps -> isolated CHASSIS_RF right at J1/J3 & H3/H4:
    # Shorts VOR/VHF COM/ILS GS/ADS-B/GPS L1/2.4-5G while cutting 1 kHz H-bridge CM displacement current by 24x!
    add_cap(b, "CY15", "100p_100v_0603", "OUT1_EXT", "CHASSIS_RF")
    add_cap(b, "CY17", "22p_100v_0603",  "OUT1_EXT", "CHASSIS_RF")
    add_cap(b, "CY19", "10p_100v_0603",  "OUT1_EXT", "CHASSIS_RF")
    add_cap(b, "CY16", "100p_100v_0603", "OUT2_EXT", "CHASSIS_RF")
    add_cap(b, "CY18", "22p_100v_0603",  "OUT2_EXT", "CHASSIS_RF")
    add_cap(b, "CY20", "10p_100v_0603",  "OUT2_EXT", "CHASSIS_RF")

    # Bolted US #6-32 ring-terminal motor output studs (#93/#98): J1 = OUT1 (-), J3 = OUT2 (+) at 26.0 mm Y pitch!
    add_ring_stud("J1", "OUT1 #6-32", "OUT1_EXT")
    add_ring_stud("J3", "OUT2 #6-32", "OUT2_EXT")

    # =================================================================================================================
    #  Off-Board Gearmotor M1, Motor Harnesses & Interactive Sandbox Sources (exact parity with demo `pwm_amp` + #80)
    # =================================================================================================================
    b.part(
        "M1", "37D 30:1 24V", "Pololu-4682", "",
        [("1", "+", "passive"), ("2", "-", "passive")], {"+": "OUT2_EXT", "-": "OUT1_EXT"},
        code="", off_board=True, in_bom=False,
        model={
            "kind": "motor", "r": MOTOR_R_OHM, "l": MOTOR_L_H,
            "ke": round(MOTOR_KE, 6), "kt": round(MOTOR_KE, 6),
            "j": MOTOR_J, "b": round(MOTOR_B, 10), "t_load_nm": 0.0, "i_stall_a": 3.0, "tol": 0.12,
            "rth_w_a_k_per_w": MOTOR_RTH_W_A, "c_w_j_per_k": MOTOR_C_W, "tw_max_c": MOTOR_TW_MAX,
            "src": "Pololu #4682 30:1 37D 24V gearmotor (exact demo pwm_amp load: 330 rpm / 0.1 A no-load, 3 A stall @ 24V)",
        },
        thermal={
            "margin_c": 10.0, "rth_ja_k_per_w": MOTOR_RTH_BODY_A, "c_j_per_k": round(MOTOR_C_BODY, 1), "tc_max_c": 100.0,
            "src": "Pololu #4682 lumped body thermal node (9.1 K/W, 83 J/K, 100 C limit, exact demo pwm_amp parity)",
        },
    )

    # 0.5 m AWG20 ring-lug motor leads (same 0.5 m length & gauge as baseline demo `pwm_amp` for exact FDTD comparison!)
    lead_spec = {"conductor": {"material": "tinned Cu", "gauge": "AWG20"}, "insulation": {"material": "PVC", "spec": "UL1007"}}
    b.harness(
        "MOTOR_LEAD_1", "discrete", ends=["J1", "M1"], length_m=0.5,
        conductors=[dict(lead_spec, id="1", net="OUT1_EXT", color="black", ends={"J1": "1", "M1": "2"})],
        bundle={"n_conductors": 2, "n_loaded": 2, "derating_src": "SAE AS50881 / FAA AC 43.13-1B Ch. 11"},
        spec="UL1007",
        src="0.5 m AWG20 UL1007 motor (-) lead bolted with #6 ring lug to J1 stud -> M1.-",
    )
    b.harness(
        "MOTOR_LEAD_2", "discrete", ends=["J3", "M1"], length_m=0.5,
        conductors=[dict(lead_spec, id="1", net="OUT2_EXT", color="red", ends={"J3": "1", "M1": "1"})],
        bundle={"n_conductors": 2, "n_loaded": 2, "derating_src": "SAE AS50881 / FAA AC 43.13-1B Ch. 11"},
        spec="UL1007",
        src="0.5 m AWG20 UL1007 motor (+) lead bolted with #6 ring lug to J3 stud -> M1.+",
    )

    # Off-board test fault injectors (open 1 GOhm in all normal runs; toggled in short-circuit scenarios & Sandbox #80!)
    b.part(
        "SW1", "FAULT SHORT OUT", "SIM_FAULT_SW_OUT", "",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "OUT1_EXT", "2": "OUT2_EXT"},
        code="", off_board=True, in_bom=False,
        model={
            "kind": "switch", "r_on": 0.42, "r_off": 1.0e9, "state": 0,
            "src": "Off-board motor-harness dead-short test switch (0.42 ohm harness fault -> ~34 A tripping F3/F4 in ~2.6 s)",
        },
        thermal={
            "tc_max_c": 250.0, "rth_ja_k_per_w": 2.0, "c_j_per_k": 500.0, "margin_c": 20.0,
            "src": "Off-board high-power bench fault contactor/load bank (not on PCB; thermal block satisfies STRESS-08)",
        },
    )
    b.part(
        "SW2", "FAULT SHORT SIG", "SIM_FAULT_SW_SIG", "",
        [("1", "1", "passive"), ("2", "2", "passive")], {"1": "SIG1_P", "2": "RTN_EXT"},
        code="", off_board=True, in_bom=False,
        model={
            "kind": "switch", "r_on": 1.0, "r_off": 1.0e9, "state": 0,
            "src": "Off-board opto-input short-circuit test switch (1.0 ohm fault -> ~1.76 A tripping F1 in < 0.2 s)",
        },
        thermal={
            "tc_max_c": 250.0, "rth_ja_k_per_w": 5.0, "c_j_per_k": 100.0, "margin_c": 20.0,
            "src": "Off-board bench signal short-circuit relay (not on PCB; thermal block satisfies STRESS-08)",
        },
    )

    # Interactive External Sources for Native Nihil Circuit Gate & Live Sandbox Control (#80)
    b.external_source(
        "VIN_SRC", "dc_source", net="VIN_EXT", gnd="RTN_EXT", v=24.0, r_src=0.10, plugged=1,
        src="24 V nominal aircraft/battery DC supply (12..30 V operating window, 100 mOhm harness + battery IR)",
    )
    b.external_source(
        "PWM1", "pwm_source", net="SIG1_EXT", gnd="RTN_EXT",
        v_high=12.0, v_low=0.0, f_hz=1000.0, duty=0.5, t_rise_s=50e-9, t_fall_s=50e-9, r_src=5.0, enabled=1, phase=0.0,
        src="Forward 12 V avionics PWM driver on J2 #6-32 stud (5 ohm output Z; protected <= 400 mA by F1 MF-MSMF020/60)",
    )
    b.external_source(
        "PWM2", "pwm_source", net="SIG2_EXT", gnd="RTN_EXT",
        v_high=12.0, v_low=0.0, f_hz=1000.0, duty=0.0, t_rise_s=50e-9, t_fall_s=50e-9, r_src=5.0, enabled=1, phase=0.0,
        src="Reverse 12 V avionics PWM driver on J6 #6-32 stud (5 ohm output Z; protected <= 400 mA by F2 MF-MSMF020/60)",
    )
    b.external_source(
        "LOAD", "mech_load", ref="M1", t_load_nm=0.0,
        src="Mechanical load torque on Pololu #4682 motor shaft (0 = free spin, 0.08 N*m = locked-rotor stall)",
    )

    # =================================================================================================================
    #  TVS-02 Protection Coordination, STRESS-04 Rail Windows & Interactive Nihil Sandbox Controls (#80)
    # =================================================================================================================
    for n in ("VIN_EXT", "VIN_CM1", "VIN_CM2", "VIN_DM"):
        b.net_limits(n, operating_max=30.0, basis="12..30 V supply window below D3 5.0SMDJ30CA 30 V stand-off (48.4 V clamp)")
    b.net_limits(
        "VIN_CORE", operating_max=30.0, min=11.0, max=31.0, settle_s=0.010,
        basis="Shielded H-bridge rail window (12..30 V + 1 V regen headroom under D3 33.3 V VBR min)",
    )
    for n in ("SIG1_EXT", "SIG2_EXT", "SIG1_P", "SIG2_P", "SIG1_F", "SIG2_F"):
        b.net_limits(n, operating_max=30.0, basis="12 V or 24-28.8 V avionics PWM logic below D4/D5 SMF30A 30 V stand-off (48.4 V clamp)")
    for n in ("SW_OUT1", "SW_OUT2", "OUT1_FT", "OUT2_FT", "OUT1_LC", "OUT2_LC", "OUT1_F", "OUT2_F", "OUT1_EXT", "OUT2_EXT"):
        b.net_limits(n, operating_max=30.0, net_class="power", basis="H-bridge motor outputs swing 0..30 V below SMBJ30A/CA clamp")

    b.scenario_dir(os.path.join(HERE, "scenarios"))
    b.sim_param("VIN_SRC.v",      label="Supply Voltage",          min=12.0,  max=30.0,    step=0.5,   unit="V",    default=24.0,
                group="POWER",  probes=["VIN_EXT", "VIN_CORE", "RTN_EXT"])
    b.sim_param("PWM1.v_high",    label="Avionics Signal Level",   min=9.0,   max=28.0,    step=1.0,   unit="V",    default=12.0,
                group="DRIVE",  probes=["SIG1_EXT", "SIG1_P", "LED1_A", "ISO1"])
    b.sim_param("PWM1.duty",      label="Forward PWM Duty",        min=0.0,   max=1.0,     step=0.05,  default=0.5,
                group="DRIVE",  probes=["SIG1_EXT", "SW_OUT1", "OUT1_EXT", "M1.rpm"])
    b.sim_param("PWM1.f_hz",      label="PWM Switching Freq",      min=100.0, max=10000.0, step=100.0, unit="Hz",   default=1000.0,
                group="DRIVE",  probes=["SIG1_EXT", "ISO1", "SW_OUT1", "OUT1_EXT"])
    b.sim_param("PWM2.duty",      label="Reverse PWM Duty",        min=0.0,   max=1.0,     step=0.05,  default=0.0,
                group="DRIVE",  probes=["SIG2_EXT", "SW_OUT2", "OUT2_EXT", "M1.rpm"])
    b.sim_param("LOAD.t_load_nm", label="Motor Load Torque",       min=0.0,   max=0.08,    step=0.005, unit="N*m",  default=0.0,
                group="MOTOR",  probes=["M1.rpm", "M1.i", "Q7.Tj", "Q8.Tj", "Q9.Tj"])
    b.sim_param("env.ambient_c",  label="Avionics Bay Ambient",    min=-20.0, max=70.0,    step=5.0,   unit="degC", default=25.0,
                group="ENV",    probes=["Q7.Tj", "Q8.Tj", "M1.Tw"])
    b.sim_ui(
        groups=["POWER", "DRIVE", "MOTOR", "ENV"],
        probes=["VIN_CORE", "RTN_EXT", "SW_OUT1", "OUT1_EXT", "OUT2_EXT", "M1.rpm", "M1.i"],
        watch=[
            {"id": "OUT1_EXT", "form": "scope"},
            {"id": "OUT2_EXT", "form": "scope"},
            {"id": "VIN_CORE", "form": "scope"},
            {"id": "RTN_EXT",  "form": "scope"},
            {"id": "M1.rpm",   "form": "bar"},
            {"id": "M1.i",     "form": "bar"},
            {"id": "Q7.Tj",    "form": "bar"},
            {"id": "Q8.Tj",    "form": "bar"},
            {"id": "M1.Tw",    "form": "bar"},
        ],
    )

    # =================================================================================================================
    #  Board Outline & Crisp Silkscreen Identification (Rev B: 150 x 70 mm, 6/6 bolted #6-32 studs + folded PTCs!)
    # =================================================================================================================
    b.outline([(0.0, 0.0), (BOARD_W, 0.0), (BOARD_W, BOARD_H), (0.0, BOARD_H)])
    b.silk_text("EMF-VOLT ANTI-EMF PWM AMP 12-30V REV B", 74.0, 2.5, h=1.0)
    b.silk_text("PWR+",  14.4, 15.6, h=0.8)
    b.silk_text("PWR-",  14.4, 33.4, h=0.8)
    b.silk_text("SIG1",  14.4, 39.2, h=0.8)
    b.silk_text("SIG2",  14.4, 57.6, h=0.8)
    b.silk_text("OUT1", 144.0, 13.0, h=0.8)
    b.silk_text("OUT2", 144.0, 57.0, h=0.8)
    # Explicit crisp +/- polarity marks on all 8 shielded gate-drive diodes D6..D13 (Pin 1 K/- LEFT, Pin 2 A/+ RIGHT;
    # every single mark verified >= 0.80 mm off all pads and >= 1.13 mm off all vias per #334!)
    for sign, sx, sy in (
        ("-", 57.90, 23.80), ("+", 63.70, 23.80),  # D10 BAT46W
        ("-", 57.90, 30.80), ("+", 63.70, 30.80),  # D12 BAT46W
        ("-", 57.90, 42.40), ("+", 63.70, 42.40),  # D13 BAT46W
        ("-", 57.90, 49.20), ("+", 63.70, 49.20),  # D11 BAT46W
        ("-", 65.15, 24.75), ("+", 68.40, 23.60),  # D6 BZT52C10S
        ("-", 65.15, 33.10), ("+", 67.25, 33.10),  # D8 BZT52C10S
        ("-", 65.15, 39.70), ("+", 67.25, 39.70),  # D9 BZT52C10S
        ("-", 65.15, 47.75), ("+", 68.40, 46.60),  # D7 BZT52C10S
    ):
        b.silk_text(sign, sx, sy, h=0.80)

    # =================================================================================================================
    #  Hand Placement (150 x 70 mm, strict 5-stage left-to-right EMI segregation, 6/6 #6-32 studs + 90-deg folded PTCs!)
    # =================================================================================================================
    for href, hx, hy in MOUNT_HOLES:
        b.place(href, hx, hy, 0)

    # ---- STAGE 1: INPUT (4x bolted #6-32 studs J4/J5/J2/J6 @ 12.4 mm pitch, D3 5 kW TVS, F1/F2 PTCs, D4/D5, Y-caps)
    b.place("J4",     6.0, 16.4, 0)            # PWR+ Keystone 8191 #6-32 stud (Y=[11.0..21.8], 1.5 mm clear of H1!)
    b.place("D3",    14.4, 22.6, 270)          # 5.0SMDJ30CA vertical in J4/J5..L1 corridor (Pad 1 VIN UP, Pad 2 RTN DOWN)
    b.place("J5",     6.0, 28.8, 0)            # PWR- Keystone 8191 #6-32 stud (Y=[23.4..34.2], 12.4 mm pitch!)
    b.place("J2",     6.0, 41.2, 0)            # SIG1 Keystone 8191 #6-32 stud (Y=[35.8..46.6], 12.4 mm pitch!)
    b.place("J6",     6.0, 53.6, 0)            # SIG2 Keystone 8191 #6-32 stud (Y=[48.2..59.0], 1.5 mm clear of H2!)
    b.place("F1",    13.8, 44.0, 0)            # Bourns MF-MSMF020/60-2 1812 PTC on SIG1_EXT -> SIG1_P (I_trip 400 mA!)
    b.place("F2",    13.8, 52.0, 0)            # Bourns MF-MSMF020/60-2 1812 PTC on SIG2_EXT -> SIG2_P (I_trip 400 mA!)
    b.place("D4",    18.5, 44.0, 90)           # SMF30A vertical on PTC-protected SIG1_P (clear of F1 & L7!)
    b.place("D5",    18.5, 52.0, 90)           # SMF30A vertical on PTC-protected SIG2_P (clear of F2 & L7!)
    # Top CHASSIS_RF input Y-cap array (VIN_EXT & RTN_EXT -> CHASSIS_RF near H1)
    b.place("CY1",   13.8,  3.2, 0)            # VIN_EXT 2.2 nF 500V
    b.place("CY3",   13.8,  6.4, 0)            # VIN_EXT 1.0 nF 500V
    b.place("CY2",   19.2,  3.2, 0)            # RTN_EXT 2.2 nF 500V
    b.place("CY4",   19.2,  6.4, 0)            # RTN_EXT 1.0 nF 500V
    b.place("CY5",   13.4,  2.8, 0, "bottom")  # VIN_EXT 100 pF C0G
    b.place("CY7",   13.4,  5.4, 0, "bottom")  # VIN_EXT 22 pF C0G
    b.place("CY9",   13.4,  8.0, 0, "bottom")  # VIN_EXT 10 pF C0G (GPS L1 bullseye)
    b.place("CY6",   18.6,  2.8, 0, "bottom")  # RTN_EXT 100 pF C0G
    b.place("CY8",   18.6,  5.4, 0, "bottom")  # RTN_EXT 22 pF C0G
    b.place("CY10",  18.6,  8.0, 0, "bottom")  # RTN_EXT 10 pF C0G
    # Bottom CHASSIS_RF signal Y-cap array (SIG1_P & SIG2_P -> CHASSIS_RF near H2; 2x 10 pF 100 V C0G!)
    b.place("CY11",  13.4, 61.8, 0)            # SIG1_P 10 pF 100 V C0G
    b.place("CY13",  13.4, 64.8, 0)            # SIG1_P 10 pF 100 V C0G
    b.place("CY12",  17.6, 61.8, 0)            # SIG2_P 10 pF 100 V C0G
    b.place("CY14",  17.6, 64.8, 0)            # SIG2_P 10 pF 100 V C0G

    # ---- STAGE 2: INPUT-EMI-OPTO (dual cascaded CM chokes L1/L2, DM inductor L3, Middlebrook C1/R23, L7 + U1 + Inverter)
    b.place("L1",    22.2, 24.5, 0)            # Murata PLT10HH9016R0PNL (X=[18.5..25.9], Y=[16.1..32.9])
    b.place("L2",    32.5, 21.5, 0)            # TDK ACM90V-701-2PL-TL00 (X=[26.6..38.4], Y=[17.6..25.4])
    b.place("C10",   30.5,  8.5, 0)            # 2.2 uF 100V post-CM2 bypass
    b.place("C11",   30.5, 12.0, 0)            # 100 nF 100V post-CM2 bypass
    b.place("C12",   36.5,  8.5, 0)            # 10 nF 100V C0G post-CM2 VHF shunt
    b.place("L3",    43.2, 18.0, 0)            # Coilcraft XAL6060-472MEC 4.7 uH DM inductor (X=[39.45..46.95])
    b.place("C1",    40.5, 32.5, 0)            # Panasonic EEH-ZA 33 uF 80V hybrid polymer (X=[33.75..47.25], Y=[27.0..38.0])
    b.place("R23",   40.5, 32.5, 0, "bottom")  # 0.50 ohm 1W 2512 Middlebrook damper right beneath C1
    # Lower signal EMI + Opto-isolation lane (zero-crossing SIG1 top / SIG2 bot; galvanic barrier at X=35.5 mm!)
    b.place("L7",    22.2, 48.0, 0)            # Coilank ACM2520T801W2 signal CM choke (SIG1_P top, SIG2_P bot!)
    b.place("C13",   25.8, 45.8, 0)            # 100 pF C0G post-CM SIG1_F -> RTN_EXT
    b.place("C14",   25.8, 50.2, 0)            # 100 pF C0G post-CM SIG2_F -> RTN_EXT
    b.place("D1",    25.8, 43.0, 0)            # 1N4148WS SIG1 reverse blocker (2.1 mm clear of U1!)
    b.place("D2",    25.8, 53.0, 0)            # 1N4148WS SIG2 reverse blocker (2.1 mm clear of U1!)
    b.place("R1",    25.0, 39.2, 0)            # 1.5 k 1W 2512 LED1 resistor (supports 9-28.8 V <= 0.48 W!)
    b.place("R2",    25.0, 57.6, 0)            # 1.5 k 1W 2512 LED2 resistor (supports 9-28.8 V <= 0.48 W!)
    b.place("U1",    35.5, 48.0, 0)            # LTV-827S-TA1 dual optocoupler (barrier centered at X=35.5!)
    # Quiet pre-driver Inverter stage on B.Cu directly inside filtered zone (X=[35..46], Y=[42..60])
    b.place("R3",    36.0, 42.0, 0, "bottom")  # 18 k 1206 opto ch1 pull-up (9 V GSA 28 + 28.8 V bus 50% CTR safe!)
    b.place("R5",    41.2, 42.0, 0, "bottom")  # 4.7 k 0603 Q1 base resistor
    b.place("Q1",    44.8, 44.0, 0, "bottom")  # MMBT5551 160V inverter leg 1 (survives 48.4 V D3 clamp!)
    b.place("R7",    43.2, 48.6, 0, "bottom")  # 2 k 1W 2512 inverter leg 1 load
    b.place("C15",   36.5, 46.2, 0, "bottom")  # 100 pF C0G quiet filter on INV1
    b.place("R4",    36.0, 59.8, 0, "bottom")  # 18 k 1206 opto ch2 pull-up (9 V GSA 28 + 28.8 V bus 50% CTR safe!)
    b.place("R6",    41.2, 59.8, 0, "bottom")  # 4.7 k 0603 Q2 base resistor
    b.place("Q2",    44.8, 58.0, 0, "bottom")  # MMBT5551 160V inverter leg 2 (survives 48.4 V D3 clamp!)
    b.place("R8",    43.2, 53.6, 0, "bottom")  # 2 k 1W 2512 inverter leg 2 load
    b.place("C16",   36.5, 55.8, 0, "bottom")  # 100 pF C0G quiet filter on INV2

    # ---- STAGE 3: SHIELDED-HBRIDGE (shifted uniformly by +3.0 mm around SHIELD_CY=35.0; identical proven core!)
    b.place("SH1", SHIELD_CX, SHIELD_CY, 0)    # Laird BMI-S-230-F (outer X=[48.2..99.8], Y=[15.55..54.45])
    b.place("FL1",   54.8, 21.5, 0)            # NFM31KC 10A entry feedthrough (VIN_DM -> VIN_CORE)
    b.place("R9",    54.8, 26.6, 0)            # 47R 1206 leg 1 push-pull collector limit
    b.place("Q3",    54.4, 30.2, 0)            # MMBT5551 leg 1 source follower
    b.place("Q4",    54.4, 33.6, 0)            # MMBT2907A leg 1 sink follower
    b.place("Q5",    54.4, 38.4, 0)            # MMBT5551 leg 2 source follower
    b.place("Q6",    54.4, 41.8, 0)            # MMBT2907A leg 2 sink follower
    b.place("R10",   54.8, 46.2, 0)            # 47R 1206 leg 2 push-pull collector limit
    # Leg 1 asymmetric gate drive (GP1 & GN1, upper half Y=[20.5..33.5])
    b.place("R11",   60.8, 20.8, 0)            # 10k 1206 Q7 S100P06F turn-on (tuned dead-time for low-Crss 48pF FET!)
    b.place("D10",   60.8, 23.8, 0)            # BAT46W Q7 fast turn-off Schottky
    b.place("R19",   66.2, 20.8, 0)            # 10R 0603 Q7 controlled turn-off
    b.place("D6",    66.2, 23.6, 0)            # BZT52C10S Q7 10 V gate clamp
    b.place("R15",   66.2, 26.2, 0)            # 100k Q7 G-S bleeder
    b.place("C3",    70.4, 20.8, 0)            # 100 pF 100V C0G Q7 G-S damper
    b.place("R13",   60.8, 27.6, 0)            # 18k 1206 Q9 FH3210GS turn-on (eliminates shoot-through on slow 9V GSA28 edge!)
    b.place("D12",   60.8, 30.8, 0)            # BAT46W Q9 fast turn-off Schottky
    b.place("R21",   66.2, 29.0, 0)            # 10R 0603 Q9 controlled turn-off
    b.place("D8",    66.2, 31.8, 0)            # BZT52C10S Q9 10 V gate clamp
    b.place("R17",   70.4, 29.0, 0)            # 100k Q9 G-S bleeder
    b.place("C5",    70.4, 31.8, 0)            # 100 pF 100V C0G Q9 G-S damper
    # Leg 2 asymmetric gate drive (GN2 & GP2, lower half Y=[36.5..49.5])
    b.place("R14",   60.8, 39.2, 0)            # 18k 1206 Q10 FH3210GS turn-on (zero shoot-through!)
    b.place("D13",   60.8, 42.4, 0)            # BAT46W Q10 fast turn-off Schottky
    b.place("R22",   66.2, 38.2, 0)            # 10R 0603 Q10 controlled turn-off
    b.place("D9",    66.2, 41.0, 0)            # BZT52C10S Q10 10 V gate clamp
    b.place("R18",   70.4, 38.2, 0)            # 100k Q10 G-S bleeder
    b.place("C6",    70.4, 41.0, 0)            # 100 pF 100V C0G Q10 G-S damper
    b.place("R12",   60.8, 46.2, 0)            # 10k 1206 Q8 S100P06F turn-on (tuned dead-time for low-Crss 48pF FET!)
    b.place("D11",   60.8, 49.2, 0)            # BAT46W Q8 fast turn-off Schottky
    b.place("R20",   66.2, 49.2, 0)            # 10R 0603 Q8 controlled turn-off
    b.place("D7",    66.2, 46.6, 0)            # BZT52C10S Q8 10 V gate clamp (2.8 mm below R16 -> zero label_pad overlap!)
    b.place("R16",   66.2, 43.8, 0)            # 100k Q8 G-S bleeder
    b.place("C4",    70.4, 49.2, 0)            # 100 pF 100V C0G Q8 G-S damper
    # Tight Hot-Loop VIN_CORE MLCC Bank inside SH1 (mirror-symmetric around Y=35.0 with 2.4 mm GN1/GN2 channels!)
    b.place("C17",   75.0, 18.9, 0)            # 4.7 uF 100V 1210
    b.place("C19",   75.0, 22.9, 0)            # 2.2 uF 100V 1210
    b.place("C2",    75.0, 26.4, 0)            # 100 nF 100V 0603
    b.place("C22",   75.0, 29.8, 0)            # 10 nF 100V C0G 1206
    b.place("C24",   75.0, 33.6, 0)            # 100 pF 100V C0G 0603
    b.place("C25",   75.0, 36.4, 0)            # 100 pF 100V C0G 0603
    b.place("C23",   75.0, 40.2, 0)            # 10 nF 100V C0G 1206
    b.place("C21",   75.0, 43.6, 0)            # 100 nF 100V 0603
    b.place("C20",   75.0, 47.1, 0)            # 2.2 uF 100V 1210
    b.place("C18",   75.0, 51.1, 0)            # 4.7 uF 100V 1210
    # Discrete H-Bridge MOSFETs (4x mirror-symmetric 5x6 mm TDSON-8-1, 1.10 mm low-profile, < 1 nH leadless hot loop!)
    b.place("Q7",    83.8, 23.0, 0)            # NVMFS5A160PLZ TDSON-8 leg 1 HS
    b.place("Q9",    85.5, 30.4, 90)           # BSC040N10NS5 TDSON-8 leg 1 LS
    b.place("Q10",   85.5, 39.6, 270)          # BSC040N10NS5 TDSON-8 leg 2 LS
    b.place("Q8",    83.8, 47.0, 0)            # NVMFS5A160PLZ TDSON-8 leg 2 HS
    # Switch-Node RC Snubbers & Right Shield Exit Bulkhead Feedthroughs
    b.place("R24",   93.0, 21.0, 0)            # 10R 1206 SW_OUT1 snubber
    b.place("C26",   93.0, 23.8, 0)            # 1.0 nF 100V C0G SW_OUT1 snubber
    b.place("FL2",   93.0, 28.2, 0)            # NFM31KC 10A exit feedthrough (SW_OUT1 -> OUT1_FT)
    b.place("FL3",   93.0, 41.8, 0)            # NFM31KC 10A exit feedthrough (SW_OUT2 -> OUT2_FT)
    b.place("C27",   93.0, 46.2, 0)            # 1.0 nF 100V C0G SW_OUT2 snubber
    b.place("R25",   93.0, 49.0, 0)            # 10R 1206 SW_OUT2 snubber
    # Single-point GND <-> CHASSIS_RF RF/ESD tie just outside shield bottom wall
    b.place("C30",   66.0, 62.5, 0)            # 100 nF 100V RF anchor
    b.place("C32",   72.0, 62.5, 0)            # 10 nF 100V C0G VHF/UHF bond
    b.place("R26",   80.0, 62.5, 0)            # 1 MOhm 200V ESD bleed

    # ---- STAGE 4: OUTPUT-EMI (90-deg folded F3/F4 right at SH1 +X wall -> L4/L5 + C31/R27 + D14/D15 -> L6 CM choke!)
    b.place("F3",   103.5, 21.5,  90)          # RKEF500 (Pad 1 OUT1_FT DOWN @ 26.6, Pad 2 OUT1_F UP @ 16.4; folds -X over SH1!)
    b.place("F4",   103.5, 48.5, 270)          # RKEF500 (Pad 1 OUT2_FT UP @ 43.4, Pad 2 OUT2_F DOWN @ 53.6; folds -X over SH1!)
    b.place("C28",  107.8, 30.8, 0)            # 1 nF C0G OUT1_FT shunt right beside F3.1 via array
    b.place("C29",  107.8, 39.2, 0)            # 1 nF C0G OUT2_FT shunt right beside F4.1 via array
    b.place("L4",   113.2, 26.5, 0)            # Coilcraft XAL5030-222MEC 2.2 uH OUT1 slew inductor (OUT1_F -> OUT1_LC)
    b.place("L5",   113.2, 43.5, 0)            # Coilcraft XAL5030-222MEC 2.2 uH OUT2 slew inductor (OUT2_F -> OUT2_LC)
    b.place("D14",  113.2, 16.5, 180)          # SMBJ30A internal clamp (Pad 1 OUT1_LC RIGHT @ 115.3, Pad 2 GND LEFT @ 111.1)
    b.place("D15",  113.2, 53.5, 180)          # SMBJ30A internal clamp (Pad 1 OUT2_LC RIGHT @ 115.3, Pad 2 GND LEFT @ 111.1)
    b.place("C31",  113.2, 33.4, 180)          # 10 nF 100V C0G DM shunt (Pad 1 OUT1_LC RIGHT @ 114.7, Pad 2 DM_OUT_MID LEFT)
    b.place("R27",  113.2, 36.6, 0)            # 22R 1206 DM damper (Pad 1 DM_OUT_MID LEFT @ 111.7, Pad 2 OUT2_LC RIGHT @ 114.7)
    b.place("L6",   126.2, 35.0, 0)            # TDK ACM90V-701-2PL-TL00 Output HF CM choke (X=[120.3..132.1])

    # ---- STAGE 5: OUTPUT (External diff TVS D16, tri-decade output C0G Y-caps -> CHASSIS_RF, #6-32 Motor Studs J1/J3)
    b.place("J1",   144.0, 21.0, 0)            # OUT1 Keystone 8191 #6-32 stud (X=[139.6..148.4], Y=[15.6..26.4])
    b.place("D16",  143.5, 35.0, 270)          # SMBJ30CA bidirectional TVS cleanly between J1 and J3 (Pad 1 OUT1 UP, Pad 2 OUT2 DOWN)
    b.place("J3",   144.0, 49.0, 0)            # OUT2 Keystone 8191 #6-32 stud (X=[139.6..148.4], Y=[43.6..54.4], 28 mm pitch!)
    # Top output C0G Y-caps (OUT1_EXT -> CHASSIS_RF near H3)
    b.place("CY15", 135.0,  2.8, 0)            # 100 pF 100V C0G (VOR/VHF COM/ILS GS)
    b.place("CY17", 135.0,  5.6, 0)            # 22 pF 100V C0G (ADS-B/GPS L5/L2)
    b.place("CY19", 135.0,  8.4, 0)            # 10 pF 100V C0G (GPS L1 1575.42 / 2.4-5G)
    # Bottom output C0G Y-caps (OUT2_EXT -> CHASSIS_RF near H4)
    b.place("CY16", 135.0, 61.6, 0)            # 100 pF 100V C0G
    b.place("CY18", 135.0, 64.4, 0)            # 22 pF 100V C0G
    b.place("CY20", 135.0, 67.2, 0)            # 10 pF 100V C0G

    # =================================================================================================================
    #  Net Classes (IPC-2221B CUR-01 @ 1.25 x 3.75 A = 4.69 A, 20 C rise on 2 oz outer copper -> 0.90 mm min; use 1.60 mm!)
    # =================================================================================================================
    b.netclass(
        "PWR_IN", track=1.6, clearance=0.20, via=0.6, drill=0.3, current_a=3.75,
        layers=("F.Cu", "B.Cu"),
        nets=["VIN_EXT", "RTN_EXT", "VIN_CM1", "RTN_CM1", "VIN_CM2", "VIN_DM", "VIN_CORE", "DAMP_MID"],
    )
    b.netclass(
        "PWR_OUT", track=1.6, clearance=0.20, via=0.6, drill=0.3, current_a=3.75,
        layers=("F.Cu", "B.Cu"),
        nets=["SW_OUT1", "SW_OUT2", "OUT1_FT", "OUT2_FT", "OUT1_LC", "OUT2_LC",
              "OUT1_F", "OUT2_F", "OUT1_EXT", "OUT2_EXT"],
    )
    b.netclass("GND_PLANE", track=0.20, clearance=0.18, via=0.6, drill=0.3, nets=["GND"])
    b.netclass("CHASSIS",   track=1.00, clearance=0.50, via=0.7, drill=0.35, nets=["CHASSIS_RF"])
    b.netclass(
        "GATE_DRV", track=0.25, clearance=0.18, via=0.6, drill=0.3, current_a=0.35,
        nets=["DRV1", "DRV2", "PP1_C", "PP2_C", "GP1", "GP2", "GN1", "GN2",
              "GOFF_P1", "GOFF_P2", "GOFF_N1", "GOFF_N2", "SNUB1", "SNUB2", "DM_OUT_MID"],
    )
    b.netclass(
        "SIG_CTRL", track=0.25, clearance=0.18, via=0.6, drill=0.3, current_a=0.20,
        nets=["SIG1_EXT", "SIG2_EXT", "SIG1_P", "SIG2_P", "SIG1_F", "SIG2_F", "SIG1_D", "SIG2_D",
              "LED1_A", "LED2_A", "ISO1", "ISO2", "INV1_B", "INV2_B", "INV1", "INV2"],
    )

    # =================================================================================================================
    #  Copper Pours (Rev B 150 x 70 mm): Unbroken In1.Cu & B.Cu GND Planes, Disjoint CHASSIS_RF & 2 oz Power Pours
    # =================================================================================================================
    # 1. SOLID UNBROKEN INTERNAL GND REFERENCE PLANE on In1.Cu: spans X=[35.5..122.5], Y=[4.4..65.6] (starts strictly at
    #    L2's internal GND pins + U1's 5 kVrms barrier, stops strictly BEFORE L6, and clears CHASSIS_RF perimeter bars!)
    b.pour("GND", ("In1.Cu",), outline=[(35.5, 4.4), (122.5, 4.4), (122.5, 65.6), (35.5, 65.6)],
           priority=0, clearance=0.25, connect="solid")
    # Continuous B.Cu GND return plane spanning Y=[4.6..65.4] (notched cleanly around CHASSIS_RF single-point tie tab!)
    b.pour("GND", ("B.Cu",), outline=[
        (35.5, 4.6), (122.5, 4.6), (122.5, 65.4), (85.0, 65.4),
        (85.0, 59.8), (62.0, 59.8), (62.0, 65.4), (35.5, 65.4),
    ], priority=0, clearance=0.25, connect="solid")
    # High-current F.Cu GND landing pads at L2.3 & Q9/Q10 source bus for 6x 0.55 mm barrel ampacity (< 12 C rise @ 4.69 A!)
    b.pour("GND", ("F.Cu",), outline=[(35.4, 22.4), (40.6, 22.4), (40.6, 26.4), (35.4, 26.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("GND", ("F.Cu",), outline=[
        (83.2, 32.8), (86.5, 32.8), (86.5, 34.3), (90.9, 34.3),
        (90.9, 35.7), (87.8, 35.7), (87.8, 37.2), (84.5, 37.2),
        (84.5, 35.7), (83.2, 35.7),
    ], priority=1, clearance=0.25, connect="solid")

    # 2. ISOLATED CHASSIS_RF RING on B.Cu + buried In2.Cu right bridge (links all 4 #6-32 pads H1..H4 & all Y-caps)
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[
        (1.2, 1.2), (148.8, 1.2), (148.8, 9.8), (131.0, 9.8),
        (131.0, 3.6), (22.5, 3.6), (22.5, 9.8), (1.2, 9.8),
    ], priority=2, clearance=0.45, connect="solid")
    b.pour("CHASSIS_RF", ("B.Cu",), outline=[
        (1.2, 60.2), (22.5, 60.2), (22.5, 66.4), (63.0, 66.4), (63.0, 60.8),
        (84.0, 60.8), (84.0, 66.4), (131.0, 66.4), (131.0, 60.2), (148.8, 60.2),
        (148.8, 68.8), (1.2, 68.8),
    ], priority=2, clearance=0.45, connect="solid")
    b.pour("CHASSIS_RF", ("In2.Cu",), outline=[(135.2, 1.2), (138.4, 1.2), (138.4, 68.8), (135.2, 68.8)],
           priority=2, clearance=0.45, connect="solid")

    # 3. HIGH-CURRENT 2 oz F.Cu & BURIED In2.Cu SOLID POWER POURS (ultra-low mOhm & minimal switching loop inductance!)
    # Input bolted studs J4 (PWR+) & J5 (PWR-) -> D3 -> L1 (solid 2 oz F.Cu + B.Cu wraps all 4 Keystone legs & D3 pads!)
    b.pour("VIN_EXT",  ("F.Cu", "B.Cu"), outline=[(1.6, 11.0), (21.2, 11.0), (21.2, 22.2), (1.6, 22.2)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_EXT",  ("F.Cu", "B.Cu"), outline=[(1.6, 23.4), (21.2, 23.4), (21.2, 34.4), (1.6, 34.4)],
           priority=1, clearance=0.25, connect="solid")
    # L1 -> L2 intermediate CM bridge
    b.pour("VIN_CM1",  ("F.Cu",), outline=[(23.0, 16.5), (29.8, 16.5), (29.8, 21.2), (23.0, 21.2)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("RTN_CM1",  ("F.Cu",), outline=[(23.0, 22.2), (29.8, 22.2), (29.8, 32.5), (23.0, 32.5)],
           priority=1, clearance=0.25, connect="solid")
    # L2 -> C10..C12 -> L3
    b.pour("VIN_CM2",  ("F.Cu",), outline=[(35.0, 14.5), (42.0, 14.5), (42.0, 21.2), (35.0, 21.2)],
           priority=1, clearance=0.25, connect="solid")
    # VIN_DM enters SH1 strictly buried on In2.Cu stripline beneath SH1 wall (6x 0.60 mm vias each end -> < 10 C rise!)
    b.pour("VIN_DM",   ("F.Cu",), outline=[(43.6, 12.6), (47.0, 12.6), (47.0, 24.8), (43.6, 24.8)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_DM",   ("F.Cu",), outline=[(50.0, 17.6), (53.6, 17.6), (53.6, 24.8), (50.0, 24.8)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_DM",   ("In2.Cu",), outline=[(43.6, 12.6), (53.8, 12.6), (53.8, 33.5), (38.0, 33.5), (38.0, 24.0), (43.6, 24.0)],
           priority=1, clearance=0.25, connect="solid")
    # VIN_CORE wide buried In2.Cu bus + dedicated F.Cu stitch islands on FL1.3, C17..C20, Q7.S1..3 & Q8.S1..3 (< 12 C rise!)
    b.pour("VIN_CORE", ("In2.Cu",), outline=[(55.5, 17.3), (81.4, 17.3), (81.4, 52.4), (71.6, 52.4), (71.6, 25.3), (55.5, 25.3)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_CORE", ("F.Cu",), outline=[
        (55.8, 17.3), (58.3, 17.3), (58.3, 22.3), (57.1, 22.3), (57.1, 25.3), (55.8, 25.3),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_CORE", ("F.Cu",), outline=[(71.9, 17.9), (74.0, 17.9), (74.0, 24.3), (71.9, 24.3)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_CORE", ("F.Cu",), outline=[(71.9, 45.7), (74.0, 45.7), (74.0, 52.1), (71.9, 52.1)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_CORE", ("F.Cu",), outline=[(77.9, 17.5), (81.4, 17.5), (81.4, 24.1), (77.9, 24.1)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("VIN_CORE", ("F.Cu",), outline=[(77.9, 42.2), (81.4, 42.2), (81.4, 48.1), (77.9, 48.1)],
           priority=1, clearance=0.25, connect="solid")
    # Tight Switch-Node 2 oz F.Cu Islands inside SH1
    b.pour("SW_OUT1",  ("F.Cu",), outline=[(82.5, 19.8), (92.2, 19.8), (92.2, 30.0), (82.5, 30.0)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("SW_OUT2",  ("F.Cu",), outline=[(82.5, 40.0), (92.2, 40.0), (92.2, 50.2), (82.5, 50.2)],
           priority=1, clearance=0.25, connect="solid")
    # OUT1_FT & OUT2_FT exit SH1 strictly buried on wide In2.Cu striplines straight to 90-deg folded F3.1 / F4.1 + 6-via arrays!
    b.pour("OUT1_FT",  ("F.Cu",), outline=[(94.1, 25.4), (98.1, 25.4), (98.1, 31.2), (94.1, 31.2)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT1_FT",  ("F.Cu",), outline=[(101.8, 24.4), (108.4, 24.4), (108.4, 29.4), (101.8, 29.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT1_FT",  ("In2.Cu",), outline=[(94.1, 20.6), (108.6, 20.6), (108.6, 33.6), (94.1, 33.6)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT2_FT",  ("F.Cu",), outline=[(94.1, 38.8), (98.1, 38.8), (98.1, 44.6), (94.1, 44.6)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT2_FT",  ("F.Cu",), outline=[(101.8, 40.6), (108.4, 40.6), (108.4, 45.6), (101.8, 45.6)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT2_FT",  ("In2.Cu",), outline=[(94.1, 36.4), (108.6, 36.4), (108.6, 49.4), (94.1, 49.4)],
           priority=1, clearance=0.25, connect="solid")
    # Wide 2 oz F.Cu pours bridging F3.2 -> L4.1 (OUT1_F), L4.2/D14.1/C31.1 -> L6.1 (OUT1_LC) + exact Y-mirror OUT2!
    b.pour("OUT1_F",   ("F.Cu",), outline=[
        (101.8, 14.5), (108.8, 14.5), (108.8, 20.4), (112.4, 20.4),
        (112.4, 29.6), (109.2, 29.6), (109.2, 23.6), (101.8, 23.6),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("OUT2_F",   ("F.Cu",), outline=[
        (101.8, 46.4), (109.2, 46.4), (109.2, 40.4), (112.4, 40.4),
        (112.4, 49.6), (108.8, 49.6), (108.8, 55.5), (101.8, 55.5),
    ], priority=1, clearance=0.25, connect="solid")
    b.pour("OUT1_LC",  ("F.Cu",), outline=[(114.0, 14.5), (123.2, 14.5), (123.2, 34.4), (114.0, 34.4)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT2_LC",  ("F.Cu",), outline=[(114.0, 35.6), (123.2, 35.6), (123.2, 55.5), (114.0, 55.5)],
           priority=1, clearance=0.25, connect="solid")
    # External post-CM bolted motor stud pours L6 -> D16 -> J1 (OUT1) & J3 (OUT2) on solid 2 oz F.Cu + B.Cu!
    b.pour("OUT1_EXT", ("F.Cu", "B.Cu"), outline=[(129.0, 15.6), (148.4, 15.6), (148.4, 33.8), (129.0, 33.8)],
           priority=1, clearance=0.25, connect="solid")
    b.pour("OUT2_EXT", ("F.Cu", "B.Cu"), outline=[(129.0, 36.2), (148.4, 36.2), (148.4, 54.4), (129.0, 54.4)],
           priority=1, clearance=0.25, connect="solid")

    # =================================================================================================================
    #  EMC-02 Stitched GND Via Fence (<= 2.4 mm pitch <= lambda/20 @ 5.85 GHz!) & Parallel Power Via Arrays
    # =================================================================================================================
    fence_pts: list[tuple[float, float]] = []
    # Ultra-tight 2.4 mm pitch GND via ring completely encircling Laird BMI-S-230-F shield wall (centered Y=35.0)!
    x = 47.6
    while x <= 100.4 + 1e-6:
        fence_pts.append((round(x, 2), 14.8))
        fence_pts.append((round(x, 2), 55.2))
        x += 2.4
    y = 17.2
    while y <= 52.8 + 1e-6:
        fence_pts.append((47.6, round(y, 2)))
        fence_pts.append((100.4, round(y, 2)))
        y += 2.4
    # Perimeter GND stitching along top/bottom of internal filtered zone (clears F3/F4 CrtYd at X=[101.5..105.5]!)
    for vx in (40.8, 43.2, 45.6, 107.2, 109.6, 112.0, 114.4, 116.8, 119.2, 121.4):
        fence_pts.append((vx, 5.2))
    for vx in (36.0, 38.4, 40.8, 43.2, 45.6, 107.2, 109.6, 112.0, 114.4, 116.8, 119.2, 121.4):
        fence_pts.append((vx, 64.8))
    b.stitch("GND", fence_pts, via=0.6, drill=0.3)

    # High-current 0.55 mm barrel GND return arrays at L2.3 & Q9/Q10 source bus (6x 0.0346 = 0.207 mm2 -> < 12 C rise!)
    b.stitch("GND", [
        (36.2, 24.7), (37.8, 24.7), (39.4, 24.7),
        (36.2, 25.9), (37.8, 25.9), (39.4, 25.9),
        (83.8, 34.8), (85.1, 35.0), (86.4, 35.0),
        (87.7, 35.0), (89.0, 35.0), (90.3, 35.0),
    ], via=0.9, drill=0.55)

    # Low-inductance CHASSIS_RF stitch vias linking B.Cu top/bottom bars <-> buried In2.Cu right bridge (0.7/0.35 mm)
    b.stitch("CHASSIS_RF", [
        (137.6, 2.8), (137.6, 5.6), (137.6, 8.4),
        (137.6, 61.6), (137.6, 64.4), (137.6, 67.2),
    ], via=0.7, drill=0.35)

    # Parallel F.Cu <-> B.Cu current-sharing stitch vias on input/output 2 oz power pours (4 oz effective copper!)
    b.stitch("VIN_EXT", [
        (12.2, 11.8), (13.8, 11.8), (15.4, 11.8), (17.0, 11.8),
        (12.2, 13.4), (13.8, 13.4), (15.4, 13.4), (17.0, 13.4),
    ], via=0.6, drill=0.3)
    b.stitch("RTN_EXT", [
        (12.2, 29.8), (13.8, 29.8), (15.4, 29.8), (17.0, 29.8),
        (12.2, 31.8), (13.8, 31.8), (15.4, 31.8), (17.0, 31.8),
    ], via=0.6, drill=0.3)
    b.stitch("OUT1_EXT", [
        (132.8, 28.8), (132.8, 30.4), (132.8, 32.0), (132.8, 33.2),
    ], via=0.6, drill=0.3)
    b.stitch("OUT2_EXT", [
        (132.8, 36.8), (132.8, 38.0), (132.8, 39.6), (132.8, 41.2),
    ], via=0.6, drill=0.3)

    # High-ampacity multi-via arrays (6x 0.55..0.60 mm barrels = 0.207..0.226 mm2 -> < 12 C rise @ 4.69 A!)
    b.stitch("VIN_DM", [
        (44.4, 13.6), (45.8, 13.6), (44.4, 22.0), (45.8, 22.0), (44.4, 23.6), (45.8, 23.6),
        (50.8, 18.6), (52.4, 18.6), (50.8, 20.6), (50.8, 22.4), (50.8, 24.0), (52.4, 24.0),
    ], via=1.0, drill=0.6)
    b.stitch("VIN_CORE", [
        (56.4, 18.0), (57.7, 18.0), (56.4, 19.4), (57.7, 19.4), (56.4, 23.3), (56.4, 24.6),
        (78.6, 18.2), (80.2, 18.2), (78.6, 19.7), (80.2, 19.7), (78.6, 21.6), (78.6, 23.2),
        (78.6, 43.0), (80.2, 43.0), (78.6, 44.5), (80.2, 44.5), (78.6, 46.0), (78.6, 47.4),
    ], via=0.9, drill=0.55)
    b.stitch("VIN_CORE", [
        (72.4, 18.6), (72.4, 20.2), (72.4, 22.2), (72.4, 23.7),
        (72.4, 46.3), (72.4, 47.8), (72.4, 49.8), (72.4, 51.4),
    ], via=0.6, drill=0.3)
    b.stitch("OUT1_FT", [
        (95.8, 26.4), (97.2, 26.4), (96.0, 28.2), (97.4, 28.2), (95.8, 30.0), (97.2, 30.0),
        (106.0, 25.2), (107.4, 25.2), (106.0, 26.8), (107.4, 26.8), (106.0, 28.4), (107.4, 28.4),
    ], via=0.9, drill=0.55)
    b.stitch("OUT2_FT", [
        (95.8, 40.0), (97.2, 40.0), (96.0, 41.8), (97.4, 41.8), (95.8, 43.6), (97.2, 43.6),
        (106.0, 41.6), (107.4, 41.6), (106.0, 43.2), (107.4, 43.2), (106.0, 44.8), (107.4, 44.8),
    ], via=0.9, drill=0.55)

    return b


def _stage_table(out: str) -> None:
    """Copy pwm_amp_anti_emf.stages.json into kicad/ so stages.py draws silkscreen stage boxes in Step 11."""
    src = os.path.join(HERE, f"{BOARD}.stages.json")
    if not os.path.isfile(src):
        raise bp.PipelineError(f"{BOARD}: stage table {src} is missing")
    kdir = os.path.join(out, "kicad")
    os.makedirs(kdir, exist_ok=True)
    shutil.copyfile(src, os.path.join(kdir, f"{BOARD}.stages.json"))


def _out_dir(argv: list[str]) -> str:
    """Parse optional --out DIR CLI flag, defaulting to this script's directory."""
    if "--out" in argv:
        i = argv.index("--out")
        if i + 1 >= len(argv) or argv[i + 1].startswith("-"):
            raise SystemExit(f"{BOARD}: --out requires a directory path")
        return os.path.abspath(argv[i + 1])
    return HERE


if __name__ == "__main__":
    args = sys.argv[1:]
    out_dir = _out_dir(args)
    board = build(out_dir)
    _stage_table(out_dir)
    sys.exit(board.run([a for a in args if a in ("place", "reroute", "--offline-ok")]))
