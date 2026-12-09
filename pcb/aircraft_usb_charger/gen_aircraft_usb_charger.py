#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 gen_aircraft_usb_charger.py - Ultra-Compact Avionics DO-160G Cat M QC 3.0 / USB-PD 3.0 Companion Charger (Rev B.4)
=======================================================================================================================
 Thumb-drive-scale (58.0 x 26.0 mm, 1,508 mm2, double-sided SMT, max top SMT height 3.60 mm) universal 6-33 V avionics
 USB-C charger (Priority #3, D-009, #150, #295/#302/#309) sized for wing camera bays, overhead cameras, & panel mounts.
 Accepts BOTH direct 28 V aircraft buses (up to 33.0 V continuous / 32.2 V DO-160G abnormal, OVP 34.6 V) AND the primary
 2:1 LTC7820 converter's 12 V / 14 V ultra-quiet rail (and stays rock-solid down to 5.5-6.0 V engine cranking!).

 Architecture (58.0 x 26.0 mm, 4-layer 1.6 mm FR-4, 2 oz outer / 1 oz inner, ENIG, double-sided F.Cu + B.Cu SMT):
   1. IN-PROT : J1 18 AWG Tefzel red/black flying-lead solder pads (+14V_IN 6-33V, GND_IN) -> D1 SMBJ33CA bidir surge TVS
                (33 V VRWM, 53.3 V clamp) -> L1 TDK ACM70V-701-2PL input CM choke (700R @ 100 MHz, 4A @ 125 C, 80V) ->
                Q1 FH3210GS (100 V, 4.5 mOhm, Source=VIN_CM, Drain=VIN_IN per TI SLVSE94G Fig. 9-11!) + Q3 2N7002
                fast B_GATE/DRV pulldown -> U1 TPS26630RGER(TOKMAS) (C52940996, R1=8.2k Basic C25981 -> 4.45 A ILIM,
                5.24V UVLO, 34.61V OVP, 4.8 V/ms dV/dt, red FLT LED via 24.9k R7 off VIN_IN) + J4 optional ON/OFF header
                through FB4 (1 kOhm @ 100 MHz bead) + C38 (10 nF) to U1.SHDN (open = ON; shorted to GND = 21 uA OFF).
   2. IN-EMI  : L2 cjiang FEXU0420S2R2MBS (2.2 uH, 23 mOhm, 8 A shielded alloy DM inductor) + all-100V ceramic
                Middlebrook damper (R23 = 0.33 ohm 0805 + 3x 4.7 uF 100V 1210 X7R C49451356, -55..+125 C) + staggered
                100 V C0G VHF/UHF/2.4 GHz shunts (10 pF, 100 pF, 1 nF).
   3. SW-CORE : Enclosed inside compact SH1 Laird BMI-S-202-F (16.50 x 16.50 x 3.60 mm soldered steel RF shield can +
                BMI-S-202-C cover + <=2.5 mm GND via fence): U2 TI LM61460AANRJRR HotRod (RJR0014A, C2864505, 3-36V op /
                42V abs, 6A, 1.858 MHz via R8=6.8k, R24=100R RBOOT -> 2.7 ns rise; drop-in SSFM: C2876600) + L3 cjiang
                FEXU0420S2R2MBS (2.2 uH, 23 mOhm, 8A Irms/Isat, 2.0 mm H -> 1.60 mm lid gap) + symmetrical twin 4.7 uF
                100V hot-loop caps + 2x 22 uF 25V output caps + split direct-FB 150k+49.9k/49.9k (5.006 V def) + D5 6.8V.
   4. PD-QC   : U3 Infineon CYPD3175-24LQXQT (exact 002-16951 Table 2 pinout; integrates +/-8/15 kV IEC ESD & 22 V
                VBUS-short protection on CC1/CC2/DP0/DM0; VDDD strictly unburdened for regulator stability only!)
                driving U2.FB via Pin 20 IDAC + Q2 Vishay SQJ459EP (-60V 18 mOhm cold-socket P-FET w/ AN218238 RC) +
                R15 Vishay WSL12065L000FEA (5 mOhm single-ended CSP shunt) + C22 22 uF 25V + FB1 Chilisin 6A VHF bead.
   5. USB-EMI : Zero-sneak-path 2.0 mm plane-moat quarantine wall: L4 TDK ACM70V-701-2PL (700R CM on VBUS/USB_GND),
                L5 TDK ACM2012H-900-2P-T03 (AEC-Q200 +105 C, 90R CM, 0.30R DCR on D+/D- for zero QC 3.0 attenuation),
                FB2/FB3 Murata BLM15HG102SN1D (1 kOhm @ 100 MHz on CC1/CC2), D2 SMBJ15A, staggered 10p/33p/100p/1n/10n/
                10u (Samsung C138687) shunts feeding J2 JLCPCB-native SMT 5A USB-C (HRO TYPE-C-31-M-12 C165948, +0.45 mm
                proud) AND J3 compact 2x4 2.0 mm external panel-mount USB breakout (QC 3.0 & USB-PD 3.0; use 1 port).

 Run via: nihil --project L:\\Dev\\emf_volt gate pcb aircraft_usb_charger [place|reroute|check] [--offline-ok]
=======================================================================================================================
"""
from __future__ import annotations

import os
import shutil
import sys

# ---------------------------------------------------------------------------------------------------------------------
#  Windows console UTF-8 reconfiguration so Greek symbols (ohm, micro) never raise UnicodeEncodeError on cp1252.
# ---------------------------------------------------------------------------------------------------------------------
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))

# Locate board_pipeline on PYTHONPATH (set by `nihil gate pcb`) or fall back to local/installed pipeline tools path.
try:
    import board_pipeline as bp
except ImportError:
    _fallback_tools = [
        os.path.join(HERE, "..", "tools"),
        r"L:\Dev\nihil\pipeline\pcb\tools",
    ]
    for _p in _fallback_tools:
        if os.path.isdir(_p) and _p not in sys.path:
            sys.path.insert(0, _p)
    import board_pipeline as bp  # noqa: E402

BOARD = "aircraft_usb_charger"
W, H = 58.0, 26.0  # Thumb-drive-scale avionics envelope (58 x 26 mm, 1,508 mm2, max top Z = 3.60 mm)

# =====================================================================================================================
#  Live-verified JLCPCB/LCSC Passive Lookup Tables (UNI-ROYAL 0603WAF 1% 100 mW 75 V; Murata/KEMET/Samsung MLCCs)
# =====================================================================================================================
RES = {
    100: ("0603WAF1000T5E", "C22775"),
    3300: ("0603WAF3301T5E", "C22978"),
    6800: ("0603WAF6801T5E", "C23212"),
    8200: ("0603WAF8201T5E", "C25981"),
    10000: ("0603WAF1002T5E", "C25804"),
    15000: ("0603WAF1502T5E", "C22809"),
    24900: ("0603WAF2492T5E", "C25962"),
    47000: ("0603WAF4702T5E", "C25819"),
    49900: ("0603WAF4992T5E", "C23184"),
    56000: ("0603WAF5602T5E", "C23206"),
    100000: ("0603WAF1003T5E", "C25803"),
    150000: ("0603WAF1503T5E", "C22807"),
    220000: ("0603WAF2203T5E", "C22961"),
}

# Capacitor tuples: (MPN, LCSC code, farad, rated_v, dielectric, tolerance, case, esr_ohm, esl_h)
# All input-side MLCCs (6-33 V bus, 53.3 V SMBJ33CA clamp) are strictly 100 V rated (>= 3.03x DER-01 & 1.88x TVS-02!).
CAP = {
    "10p": ("CL10C100CB8NNNC", "C318677", 10e-12, 50.0, "C0G", 0.025, "0603", 0.08, 0.45e-9),
    "10p100": ("GCM1885C2A100JA16D", "C126575", 10e-12, 100.0, "C0G", 0.05, "0603", 0.07, 0.45e-9),
    "33p": ("CL10C330JB8NNNC", "C1663", 33e-12, 50.0, "C0G", 0.05, "0603", 0.05, 0.45e-9),
    "100p": ("CL10C101JB8NNNC", "C14858", 100e-12, 50.0, "C0G", 0.05, "0603", 0.04, 0.45e-9),
    "100p100": ("GCM1885C2A101JA16D", "C126576", 100e-12, 100.0, "C0G", 0.05, "0603", 0.04, 0.45e-9),
    "220p": ("CL10C221JB8NNNC", "C27675", 220e-12, 50.0, "C0G", 0.05, "0603", 0.03, 0.45e-9),
    "1n": ("CL10C102JB8NNNC", "C163508", 1.0e-9, 50.0, "C0G", 0.05, "0603", 0.025, 0.50e-9),
    "1n100": ("CC0603JRNPO0BN102", "C113793", 1.0e-9, 100.0, "C0G", 0.05, "0603", 0.025, 0.50e-9),
    "10n": ("CL10B103KB8NNNC", "C1589", 10.0e-9, 50.0, "X7R", 0.10, "0603", 0.020, 0.55e-9),
    "10n100": ("CL10B103KC8NNNC", "C84709", 10.0e-9, 100.0, "X7R", 0.10, "0603", 0.020, 0.55e-9),
    "100n": ("C0603C104K5RACAUTO", "C129621", 100.0e-9, 50.0, "X7R", 0.10, "0603", 0.015, 0.60e-9),
    "100n100": ("CC0603KRX7R0BB104", "C113803", 100.0e-9, 100.0, "X7R", 0.10, "0603", 0.015, 0.60e-9),
    "1u50": ("GCM21BR71H105KA03L", "C126592", 1.0e-6, 50.0, "X7R", 0.10, "0805", 0.010, 0.70e-9),
    "4u7_100v": ("TCC1210X7R475K101MT", "C49451356", 4.7e-6, 100.0, "X7R", 0.10, "1210", 0.005, 0.85e-9),
    "10u50": ("CL32B106KBJNNNE", "C138687", 10.0e-6, 50.0, "X7R", 0.10, "1210", 0.004, 0.85e-9),
    "22u25": ("GRM32ER71E226KE15L", "C21397", 22.0e-6, 25.0, "X7R", 0.10, "1210", 0.003, 0.85e-9),
}

FP_R0603 = "Resistor_SMD:R_0603_1608Metric"
FP_C = {
    "0603": "Capacitor_SMD:C_0603_1608Metric",
    "0805": "Capacitor_SMD:C_0805_2012Metric",
    "1210": "Capacitor_SMD:C_1210_3225Metric",
}
H_C = {"0603": 0.90, "0805": 1.35, "1210": 2.65}


def _ohm_label(ohms: int) -> str:
    """Format resistor value concisely for schematic display (e.g. 100R, 4.02k, 49.9k, 150k)."""
    if ohms <= 0:
        raise ValueError(f"Resistor value must be positive, got {ohms}")
    return f"{ohms / 1000:g}k" if ohms >= 1000 else f"{ohms}R"


def add_res(b: bp.Board, ref: str, ohms: int, net1: str, net2: str, *, series: bool = False) -> None:
    """Register one 0603 1% UNI-ROYAL resistor with defensive lookup, TVS-02 rating, and Nihil R model."""
    if ohms not in RES:
        raise bp.PipelineError(f"{ref}: {ohms} ohm is not in live-verified RES lookup table")
    if not net1 or not net2:
        raise bp.PipelineError(f"{ref}: resistor nets must be non-empty")
    mpn, code = RES[ohms]
    b.part(
        ref, _ohm_label(ohms), mpn, FP_R0603,
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": net1, "2": net2},
        code=code, height_mm=0.55, series=series,
        abs_max_v={"1": 75.0, "2": 75.0},
        model={
            "kind": "R", "r": float(ohms), "p_rated_w": 0.10, "tempco_ppm": 100.0, "tol": 0.01,
            "src": f"LCSC {code} / UNI-ROYAL {mpn}: {_ohm_label(ohms)} +/-1%, 100 mW, 75 V working, +/-100 ppm/C",
        },
    )


def add_cap(b: bp.Board, ref: str, key: str, net1: str, net2: str, *, include_esl: bool = True) -> None:
    """Register one verified MLCC with DER-01 voltage rating, realistic ESR/ESL parasitics, and Nihil C model."""
    if key not in CAP:
        raise bp.PipelineError(f"{ref}: capacitor key '{key}' not in verified CAP table")
    if not net1 or not net2:
        raise bp.PipelineError(f"{ref}: capacitor nets must be non-empty")
    mpn, code, farad, volt, diel, tol, case, esr, esl = CAP[key]
    val_label = key.replace("u50", "uF 50V").replace("u25", "uF 25V")
    c_model: dict[str, object] = {
        "kind": "C", "c": farad, "v_rated": volt, "dielectric": diel, "tol": tol,
        "esr": esr,
        "src": f"LCSC {code} / {mpn}: {farad:g} F, {volt:g} V, {diel}, +/-{tol * 100:g}%, ESR {esr*1e3:g} mOhm",
    }
    # Retain physical ESL by default; omit only on averaged-buck VIN_FILT/VIN_DAMP bank where infinite-BW negative
    # resistance excites a non-physical GHz RHP pole across routed copper (full ESL remains in USB_CHARGER_BOM.json).
    if include_esl:
        c_model["esl"] = esl
    b.part(
        ref, val_label, mpn, FP_C[case],
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": net1, "2": net2},
        code=code, height_mm=H_C[case],
        abs_max_v={"1": volt, "2": volt},
        model=c_model,
    )


def build(out: str) -> bp.Board:
    """Construct the ultra-compact 58 x 26 mm double-sided 4-layer avionics QC 3.0 / USB-PD 3.0 charger."""
    if not out:
        raise bp.PipelineError("Output directory must be non-empty")

    # Negotiated router config: escape fine-pitch 0.50 mm QFN & USB-C pads cleanly, then widen power rails to 1.20 mm
    # (~2x CUR-01 minimum of 0.61 mm on 2 oz outer copper); keep In1.Cu 100% UNBROKEN GND/USB_GND reference plane!
    _pwr_nets = [
        "+14V_IN", "GND_IN", "VIN_CM", "VIN_IN", "VIN_EFUSE", "VIN_FILT", "VIN_DAMP",
        "BUCK_SW", "VBUS_SW", "VBUS_PRE", "VBUS_FB", "USB_VBUS", "USB_GND_PRE", "USB_GND",
    ]
    _fine_nets = [
        "PD_DP", "PD_DM", "USB_DP", "USB_DN",
        "PD_CC1", "PD_CC2", "USB_CC1", "USB_CC2",
        "EFUSE_BGATE", "EFUSE_DRV", "EFUSE_UVLO", "EFUSE_OVP", "EFUSE_ILIM", "EFUSE_DVDT", "EFUSE_PGTH",
        "EFUSE_FLT", "EFUSE_SHDN", "SW_SHDN",
        "BUCK_EN", "BUCK_RT", "BUCK_RBOOT", "BUCK_PG", "BUCK_BST", "BUCK_INTVCC", "BUCK_FB", "FB_MID",
        "VBUS_P_CTRL", "Q2_GATE", "PD_CSP", "PD_VDDD", "PD_VCCD",
        "LED_FLT_A", "LED_PG_A",
    ]
    # Nets without 0.50 mm QFN pins start at 0.45 mm and widen to 1.20 mm; QFN-touching power nets escape QFN pins
    # cleanly at 0.20 mm, auto-widen to 1.20 mm, and are backed pad-to-pad by solid 2 oz copper pours + 0.50 mm via arrays!
    # All outer-layer signal traces & clearances strictly >= 0.18 mm (7.1 mil > 6.5 mil JLCPCB 2 oz outer copper min!).
    # Router clearance set to 0.20 mm (+0.02 mm guardband for pf_route's 0.05 mm grid quantization -> 0 KiCad DRC errors!).
    _non_qfn_pwr = ["+14V_IN", "GND_IN", "VBUS_FB", "USB_GND_PRE"]
    route_cfg = {
        "routing_layers": ["F.Cu", "In2.Cu", "B.Cu"],
        "pour_first_nets": ["GND", "USB_GND", "GND_IN", "BUCK_SW", "VBUS_FB", "USB_GND_PRE"],
        "keepouts": [
            {"rect": [8.2, 16.8, 11.6, 21.6], "layers": ["In2.Cu"], "exempt": ["*VIN_EFUSE*"], "vias": True},
            {"rect": [8.2, 17.8, 17.4, 21.6], "layers": ["In2.Cu"], "exempt": ["*VIN_EFUSE*"], "vias": True},
            {"rect": [14.2, 16.8, 17.4, 21.6], "layers": ["In2.Cu"], "exempt": ["*VIN_EFUSE*"], "vias": True},
            {"rect": [48.2, 10.1, 49.95, 11.0], "layers": ["F.Cu"], "exempt": ["*USB_VBUS*"], "vias": True},
            {"rect": [48.2, 15.0, 49.95, 15.9], "layers": ["F.Cu"], "exempt": ["*USB_VBUS*"], "vias": True},
            {"rect": [50.2, 7.6, 56.8, 10.0], "layers": ["F.Cu"], "exempt": ["*USB_GND*"], "vias": True},
            {"rect": [50.2, 16.0, 56.8, 18.4], "layers": ["F.Cu"], "exempt": ["*USB_GND*"], "vias": True},
        ],
        "clearance": {"*": 0.20},
        "width": {
            "*": 0.18,
            **{n: 0.20 for n in _pwr_nets},
            **{n: 0.45 for n in _non_qfn_pwr},
            **{n: 0.18 for n in _fine_nets},
            "USB_GND": 0.18,
            "GND": 0.20,
        },
        "widen": {n: 1.20 for n in _pwr_nets if n not in ("USB_GND", "VIN_DAMP", "VIN_CM")},
        "minutes": 15,
    }

    # 4-layer 1.6 mm FR-4 board routed with the negotiated router to preserve unbroken internal GND/USB_GND planes.
    b = bp.Board(
        BOARD,
        "Ultra-Compact Low-EMI 6-33V QC 3.0 / USB-PD 3.0 Companion Charger",
        "B.4",
        out,
        layers=4,
        thickness=1.6,
        router="negotiated",
        router_config=route_cfg,
        router_timeout_s=900,
        keep_polarity_marks=True,
        polarity_signs=False,  # Explicit 8x 1.0 mm '+'/'-' marks placed manually on D2..D5 (zero via collisions!)
    )

    # Declare JLCPCB 4-layer stackup (2 oz outer / 1 oz inner, ENIG finish) and FR-4 dielectric for EM/PDN solvers.
    b.stackup(
        copper_oz=[2.0, 1.0, 1.0, 2.0],
        finish="ENIG",
        src="DESIGN_STANDARDS.md sec 0 & JLCPCB JLC04161H-7628 4-layer 1.6 mm FR-4 rigid capability (2 oz outer, 1 oz inner)",
    )
    b.laminate(
        er=4.5,
        loss_tangent=0.02,
        src="JLCPCB JLC04161H-7628 standard FR-4 Tg155/170 laminate nominal er=4.5, tan_d=0.02 @ 100 MHz",
    )
    b.thermal_board(
        cell_mm=2.0,
        copper_oz=[2.0, 1.0, 1.0, 2.0],
        k_fr4=0.35,
        k_cu=385.0,
        h_conv=10.0,
        emissivity=0.85,
        src="IPC-2152 / standard FR-4 & copper thermal conductivity in still avionics/wing bay air (h=10 W/m2K)",
    )
    b.fields(
        enabled=True,
        src="REQUIREMENTS.md Priority #3 & DESIGN_STANDARDS EMC-01..06: native Nihil RE field check at 3 m (scaled +9.54 dB to 1 m DO-160G Cat M by emi-sim)",
        re={"standard": "FCC 15.109 class B", "distance_m": 3.0},
    )

    # =================================================================================================================
    #  STAGE 1: IN-PROT — 18 AWG Flying-Lead Input, Bidir TVS, Input CM Choke, Reverse NFET (SLVSE94G Fig 9-11) & eFuse
    # =================================================================================================================
    # J1: Direct-soldered 18 AWG PTFE Tefzel M22759/16 red (+14V_IN) & black (GND_IN) flying leads (zero bulky housing).
    b.part(
        "J1", "14V FLYING LEADS", "18AWG-M22759-16",
        "Connector_Wire:SolderWire-1sqmm_1x02_P5.4mm_D1.4mm_OD2.7mm",
        [("1", "+14V_IN", "passive"), ("2", "GND_IN", "passive")],
        {"1": "+14V_IN", "2": "GND_IN"},
        code="", height_mm=2.0,
        note="Direct-soldered 18 AWG PTFE Tefzel M22759/16 red (+14V_IN) and black (GND_IN) flying leads",
        model={
            "kind": "connector", "i_rated_a": 14.0, "r_contact": 0.002,
            "src": "Direct-soldered 18 AWG M22759/16 PTFE flying leads into 1.75 mm plated THT holes (>14 A rated, ~2 mOhm joint)",
        },
    )

    # D1: SMBJ33CA BIDIRECTIONAL 600 W TVS directly across J1 input pads (+14V_IN 6-33V to GND_IN; #150 universal 14V/28V!).
    # Bidirectional so reversed 14V/28V leads never forward-conduct upstream of Q1; VRWM 33 V >= 32.2 V DO-160G abnormal,
    # clamps <= 53.3 V @ 11.3 A (safely below L1 80 V, Q1 100 V, U1 67 V, and 100 V C1/C2!).
    b.part(
        "D1", "SMBJ33CA", "SMBJ33CA", "Diode_SMD:D_SMB",
        [("1", "A1", "passive"), ("2", "A2", "passive")],
        {"1": "+14V_IN", "2": "GND_IN"},
        code="C78420", height_mm=2.45,
        tvs={"vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3},
        model={
            "kind": "tvs", "vrwm": 33.0, "vbr_min": 36.7, "vc_max": 53.3, "ipp": 11.3, "p_max_w": 600.0,
            "bidirectional": True,
            "src": "Brightking/Littelfuse SMBJ33CA datasheet (LCSC C78420, live stock 49,910, bidir): VRWM 33.0 V, VBR min 36.7 V, VC max 53.3 V @ IPP 11.3 A, 600 W",
        },
    )
    add_cap(b, "C1", "100n100", "+14V_IN", "GND_IN")
    add_cap(b, "C2", "10n100", "+14V_IN", "GND_IN")

    # L1: TDK ACM70V-701-2PL-TL00 input VHF CM choke (700 ohm @ 100 MHz, 4 A @ 125 C, 15 mOhm DCR, 80 V, AEC-Q200).
    b.part(
        "L1", "700R@100M 4A", "ACM70V-701-2PL-TL00", "Inductor_SMD:L_CommonModeChoke_TDK_ACM7060",
        [("1", "IN+", "passive"), ("2", "IN-", "passive"), ("3", "OUT-", "passive"), ("4", "OUT+", "passive")],
        {"1": "+14V_IN", "2": "GND_IN", "3": "GND", "4": "VIN_CM"},
        code="C76582", height_mm=3.5, series=True,
        abs_max_v={"1": 80.0, "2": 80.0, "3": 80.0, "4": 80.0},
        model={
            "kind": "cm_choke",
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "l_cm": 7.5e-6, "k": 0.985, "dcr": 0.015, "r_core": 1400.0,
            "c_w": 0.35e-12, "c_inter": 2.0e-12, "i_rated": 4.0, "tc_max_c": 125.0,
            "src": "TDK ACM70V-701-2PL-TL00 datasheet (LCSC C76582): L_ref 7.5 uH, Z_CM 700 ohm typ @ 100 MHz (r_core/2), 4.0 A @ 125 C, 15 mOhm DCR max, 80 V",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 52.0, "margin_c": 25.0,
            "src": "TDK ACM70V-701-2PL-TL00 datasheet: 4.0 A @ 125 C (25 K self-rise to 150 C max across 2x15 mOhm = 0.48 W -> 52 K/W)",
        },
    )

    # Q1: XIN FEI HONG FH3210GS (LCSC C5453915, 100 V, 4.5 mOhm @ 10 V, 78 A, PDFN5x6/TDSON-8, #309 Tier 1 drop-in!).
    # 100 V VDS gives 1.88x DER-01 margin above SMBJ33CA 53.3 V clamp (>= 1.6x req!) and 3.03x above 33 V bus!
    # Wired strictly per TI SLVSE94G Sec. 8.3.5 / Fig. 9-11: Source (1,2,3) = upstream VIN_CM (+ U1.IN_SYS pin 5),
    # Drain (5) = protected VIN_IN (+ U1.IN pins 1,2 & UVLO divider R2)!
    b.part(
        "Q1", "FH3210GS", "FH3210GS", "Package_TO_SOT_SMD:TDSON-8-1",
        [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"), ("4", "G", "input"), ("5", "D", "passive")],
        {"1": "VIN_CM", "2": "VIN_CM", "3": "VIN_CM", "4": "EFUSE_BGATE", "5": "VIN_IN"},
        code="C5453915", height_mm=1.1, series=True,
        abs_max_v={
            "1": {"min": -60.0, "max": 100.0}, "2": {"min": -60.0, "max": 100.0}, "3": {"min": -60.0, "max": 100.0},
            "4": {"min": -60.0, "max": 115.0}, "5": {"min": -0.3, "max": 100.0},
        },
        model={
            "kind": "mosfet", "type": "nmos", "vth": 2.0, "kp": 65.0, "lambda": 0.01,
            "rds_on": 0.0045, "vgs_rds_on": 10.0, "v_ds_max": 100.0, "v_gs_max": 20.0,
            "pins": {"d": "5", "g": "4", "s": "1"},
            "src": "XIN FEI HONG FH3210GS datasheet (LCSC C5453915, live stock 4,805): VDS 100 V, VGS +/-20 V, Vth 2.0 V, RDS(on) 4.5 mOhm @ 10 V, Qg 51.3 nC, 78 A, 76 W",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 50.0, "margin_c": 25.0,
            "src": "XIN FEI HONG FH3210GS PDFN5x6-8L: TJ max 150 C, RthJA 50 K/W on 6 cm2 2 oz PCB; DER-01 25 C margin",
        },
    )

    # Q3: 2N7002 (60 V, Ciss <= 50 pF, SOT-23) fast B_GATE pulldown N-FET required by TI SLVSE94G Fig. 9-11 for fast
    # reverse-current & reverse-polarity turn-off: Gate = U1.DRV (pin 4), Source = VIN_CM (IN_SYS), Drain = EFUSE_BGATE.
    b.part(
        "Q3", "2N7002", "2N7002", "Package_TO_SOT_SMD:SOT-23",
        [("1", "G", "input"), ("2", "S", "passive"), ("3", "D", "passive")],
        {"1": "EFUSE_DRV", "2": "VIN_CM", "3": "EFUSE_BGATE"},
        code="C8545", height_mm=1.15,
        abs_max_v={
            "1": {"min": -60.0, "max": 80.0}, "2": {"min": -60.0, "max": 60.0}, "3": {"min": -60.0, "max": 81.0},
        },
        model={
            "kind": "mosfet", "type": "nmos", "vth": 2.0, "kp": 0.3, "lambda": 0.01,
            "rds_on": 2.0, "vgs_rds_on": 10.0, "v_ds_max": 60.0, "v_gs_max": 20.0,
            "pins": {"d": "3", "g": "1", "s": "2"},
            "src": "JSCJ 2N7002 datasheet (LCSC C8545): 60 V, Ciss <= 50 pF, RDS(on) 2 ohm typ, -55..+150 C (TI SLVSE94G Fig. 9-11)",
        },
    )

    # U1: TI TPS26630RGER (4.5-60 V, 67 V abs max, 6 A, 31 mOhm) Auto-Retry Industrial eFuse (SLVSE94G Fig. 9-11).
    # Pin 5 IN_SYS (-60..+67 V) ties upstream to VIN_CM; Pins 1,2 IN (-0.3..+67 V) tie downstream of Q1 to VIN_IN!
    # Pin 12 SHDN has internal 1.2 MOhm pull-up to 4.17 V -> open = default ON; J4 short to GND = 21 uA shutdown!
    b.part(
        "U1", "TPS26630", "TPS26630RGER",
        "Package_DFN_QFN:Texas_RGE0024H_VQFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm",
        [
            ("1", "IN1", "power_in"), ("2", "IN2", "power_in"), ("3", "B_GATE", "output"), ("4", "DRV", "output"),
            ("5", "IN_SYS", "power_in"), ("6", "UVLO", "input"), ("7", "OVP", "input"), ("8", "GND", "power_in"),
            ("9", "dVdT", "passive"), ("10", "ILIM", "passive"), ("11", "MODE", "input"), ("12", "SHDN", "input"),
            ("13", "IMON", "no_connect"), ("14", "FLT", "open_collector"), ("15", "PGTH", "input"),
            ("16", "PGOOD", "open_collector"), ("17", "OUT1", "power_out"), ("18", "OUT2", "passive"),
            ("19", "NC19", "no_connect"), ("20", "NC20", "no_connect"), ("21", "NC21", "no_connect"),
            ("22", "NC22", "no_connect"), ("23", "NC23", "no_connect"), ("24", "NC24", "no_connect"),
            ("25", "EPAD", "power_in"),
        ],
        {
            "1": "VIN_IN", "2": "VIN_IN", "3": "EFUSE_BGATE", "4": "EFUSE_DRV", "5": "VIN_CM",
            "6": "EFUSE_UVLO", "7": "EFUSE_OVP", "8": "GND", "9": "EFUSE_DVDT",
            "10": "EFUSE_ILIM", "11": "GND", "12": "EFUSE_SHDN", "14": "EFUSE_FLT", "15": "EFUSE_PGTH",
            "16": "BUCK_EN", "17": "VIN_EFUSE", "18": "VIN_EFUSE", "25": "GND",
        },
        code="C52940996", height_mm=0.90,
        abs_max_v={
            "1": {"min": -0.3, "max": 60.0}, "2": {"min": -0.3, "max": 60.0}, "4": {"min": -60.0, "max": 75.0},
            "5": {"min": -60.0, "max": 60.0}, "6": {"min": -0.3, "max": 60.0}, "7": {"min": -0.3, "max": 5.5},
            "9": {"min": -0.3, "max": 5.5}, "10": {"min": -0.3, "max": 5.5}, "12": {"min": -0.3, "max": 5.5},
            "14": {"min": -0.3, "max": 60.0}, "15": {"min": -0.3, "max": 60.0}, "16": {"min": -0.3, "max": 60.0},
            "17": {"min": -0.3, "max": 60.0}, "18": {"min": -0.3, "max": 60.0},
        },
        model={
            "kind": "efuse", "i_limit": 4.45, "tol": 0.10, "dvdt_v_per_s": 4800.0, "r_on": 0.030,
            "uvlo_on": 4.3, "uvlo_off": 4.0, "en_on": 1.21, "en_off": 1.12, "v_in_max": 40.0,
            "retry": "auto", "t_retry_s": 0.050, "t_sd_c": 150.0, "t_sd_hyst_c": 15.0, "r_flt_ohm": 40.0,
            "pins": {"in": "1", "out": "17", "flt": "14", "en": "6", "ilim": "10", "gnd": "8"},
            "src": "TOKMAS TPS26630RGER(TOKMAS) official PDF (LCSC C52940996, pin-for-pin VQFN-24): GAIN_ILIM 27.9 uA/A "
                   "(R_ILIM 5-100 kOhm rec / 6.2-75 kOhm char; R1=8.2 kOhm -> I_OL ~4.45 A typ / 4.00-4.90 A, prevents "
                   "MODE=GND ILIM<5k short-lockout!), R_ON 30 mOhm, UVLO 1.21 V, 4.5-40 V op / 60 V abs max (65 V 10 ms)",
        },
        thermal={
            "tj_max_c": 125.0, "rth_ja_k_per_w": 36.2, "margin_c": 25.0,
            "src": "TPS26630RGER(TOKMAS) QFN-24 4x4 mm (LCSC C52940996): RthJA 36.2 C/W, TJ max 125 C; DER-01 25 C margin",
        },
    )

    # J4: Optional 2-pin external panel ON/OFF switch header (2.00 mm pitch; open = default ON, short to GND = 21 uA OFF).
    # Isolated through FB4 (1 kOhm @ 100 MHz VHF bead) + C38 (10 nF) so switch harness carries zero VHF sneak path!
    b.part(
        "J4", "ON/OFF SW", "PZ200-1-02-Z",
        "Connector_PinHeader_2.00mm:PinHeader_1x02_P2.00mm_Vertical",
        [("1", "SHDN_SW", "passive"), ("2", "GND", "passive")],
        {"1": "SW_SHDN", "2": "GND"},
        code="C2905948", height_mm=4.0,
        note="Optional 2-pin external ON/OFF switch header (open = default ON; short to GND -> 21 uA eFuse shutdown)",
    )
    b.part(
        "FB4", "1k@100M", "BLM15HG102SN1D", "Inductor_SMD:L_0402_1005Metric",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": "SW_SHDN", "2": "EFUSE_SHDN"},
        code="C76889", height_mm=0.55, series=True,
        abs_max_v={"1": 30.0, "2": 30.0},
        model={
            "kind": "ferrite", "r_dc": 1.1, "r_ac": 1000.0, "l": 1.59e-6, "i_rated": 0.25, "tol": 0.25,
            "src": "Murata BLM15HG102SN1D datasheet (LCSC C76889): 1000 ohm @ 100 MHz, 250 mA, 1.1 ohm DCR, -55..125 C",
        },
    )
    add_cap(b, "C38", "10n", "EFUSE_SHDN", "GND")

    # eFuse programming network (#150 universal 6-33 V, #302 TOKMAS C52940996):
    # ILIM = 8.2 kOhm (JLCPCB Basic C25981 -> I_OL ~4.45 A typ / 4.00-4.90 A, safely inside TOKMAS 6.2-75 kOhm spec and
    # well above 5 kOhm MODE=GND short-lockout threshold!), dV/dt (10 nF -> 4.8 V/ms),
    # UVLO = 1.21 * 286/66 = 5.24 V (cranking-safe!), OVP = 1.21 * 286/10 = 34.61 V (clears 32.2V abnormal, < 42V LM61460!).
    add_res(b, "R1", 8200, "EFUSE_ILIM", "GND")
    add_cap(b, "C3", "10n", "EFUSE_DVDT", "GND")
    add_res(b, "R2", 220000, "VIN_IN", "EFUSE_UVLO")
    add_res(b, "R3", 56000, "EFUSE_UVLO", "EFUSE_OVP")
    add_res(b, "R4", 10000, "EFUSE_OVP", "GND")
    add_res(b, "R5", 47000, "VIN_EFUSE", "EFUSE_PGTH")
    add_res(b, "R6", 15000, "EFUSE_PGTH", "GND")
    # R7 (24.9 kOhm -> 38.6 mW @ 33 V <= 50% DER-01 0603 rating; 0.48 mA @ 14 V / 1.04 mA @ 28 V) powered from VIN_IN
    # (behind Q1 rev-pol FET, upstream of U1 eFuse) so Red /FLT LED D3 stays live during OVP/OC/thermal shutdown!
    add_res(b, "R7", 24900, "VIN_IN", "LED_FLT_A")
    b.part(
        "D3", "RED FLT", "KT-0603R", "LED_SMD:LED_0603_1608Metric",
        [("1", "K", "passive"), ("2", "A", "passive")],
        {"1": "EFUSE_FLT", "2": "LED_FLT_A"},
        code="C2286", height_mm=0.8,
        model={
            "kind": "led", "vf_v": 2.0, "if_a": 0.010, "n": 2.0, "rs": 8.0, "tol": 0.10, "dist": "uniform",
            "i_max_a": 0.025, "p_max_w": 0.060, "color": "red",
            "src": "KENTO KT-0603R datasheet (LCSC C2286): VF 1.8-2.2 V @ 10 mA, IF 25 mA max, Pd 60 mW",
        },
    )

    # =================================================================================================================
    #  STAGE 2: IN-EMI — Bidirectional Differential-Mode Pi-Filter & All-100V Ceramic Middlebrook Damper (EMC-06)
    # =================================================================================================================
    add_cap(b, "C4", "4u7_100v", "VIN_EFUSE", "GND")
    add_cap(b, "C5", "100n100", "VIN_EFUSE", "GND")

    # L2: cjiang FEXU0420S2R2MBS (LCSC C54777963, 2.2 uH, 8.0 A Isat / 8.0 A Irms, 23 mOhm DCR, 2.0 mm H, #309 Tier 1!).
    # Bottom-blade molded alloy clone of XAL4020 (+/-1.24 mm pad match) with 35% lower DCR & 2x Irms!
    b.part(
        "L2", "2.2uH 8A", "FEXU0420S2R2MBS", "Inductor_SMD:L_Coilcraft_XAL4020-XXX",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": "VIN_EFUSE", "2": "VIN_FILT"},
        code="C54777963", height_mm=2.0, series=True,
        abs_max_v={"1": 60.0, "2": 60.0},
        model={
            "kind": "L", "l": 2.2e-6, "dcr": 0.023, "i_sat": 8.0, "l_sat_frac": 0.70, "tc_max_c": 125.0, "tol": 0.20,
            "src": "cjiang FEXU0420S2R2MBS (LCSC C54777963, live stock 2,743): 2.2 uH +/-20%, DCR 23 mOhm, Isat 8.0 A, Irms 8.0 A, 4.1x4.1x2.0 mm bottom-blade",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 27.2, "margin_c": 25.0,
            "src": "cjiang FEXU0420S2R2MBS: Irms 8.0 A (40 K rise) -> Rth = 40 / (64 * 0.023) = 27.2 K/W; Tc max 125 C",
        },
    )
    # Low-profile all-100V ceramic Middlebrook damping branch (DER-01 >= 3.03x @ 33 V, replaces tall wet cans!):
    # R23 (0.33 ohm 0805 1%, C52548) + 3x 4.7 uF 100V 1210 X7S (C6, C39, C40 -> ~13.8 uF @ 6V, ~12.6 uF @ 14V, ~9.6 uF @ 28V):
    # |Z_out,max| = 0.81..1.24 ohm -> +8.7 dB @ 6V/15W, +17.9 dB @ 14V/27W, +27.8 dB @ 28V/27W, +29.5 dB @ 33V/27W!
    b.part(
        "R23", "0.33R 1%", "0805W8F330LT5E", "Resistor_SMD:R_0805_2012Metric",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": "VIN_FILT", "2": "VIN_DAMP"},
        code="C52548", height_mm=0.60,
        abs_max_v={"1": 150.0, "2": 150.0},
        model={
            "kind": "R", "r": 0.33, "p_rated_w": 0.125, "tempco_ppm": 200.0, "tol": 0.01,
            "src": "UNI-ROYAL 0805W8F330LT5E datasheet (LCSC C52548): 0.33 ohm +/-1%, 125 mW, 0805 Middlebrook damper",
        },
    )
    # Omit GHz-band ESL on VIN_FILT/VIN_DAMP bank in averaged circuit sim (avoids non-physical RHP pole vs averaged buck).
    add_cap(b, "C6", "4u7_100v", "VIN_DAMP", "GND", include_esl=False)
    add_cap(b, "C39", "4u7_100v", "VIN_DAMP", "GND", include_esl=False)
    add_cap(b, "C40", "4u7_100v", "VIN_DAMP", "GND", include_esl=False)
    add_cap(b, "C7", "4u7_100v", "VIN_FILT", "GND", include_esl=False)
    add_cap(b, "C8", "1n100", "VIN_FILT", "GND", include_esl=False)
    add_cap(b, "C9", "100p100", "VIN_FILT", "GND", include_esl=False)
    add_cap(b, "C41", "10p100", "VIN_FILT", "GND", include_esl=False)  # 100 V UHF / ADS-B / GPS / 2.4 GHz input RF shunt

    # =================================================================================================================
    #  STAGE 3: SW-CORE — Compact Steel RF Shield Can (Laird BMI-S-202-F 16.5x16.5x3.6 mm) + TI LM61460 HotRod + XAL4020
    # =================================================================================================================
    b.part(
        "SH1", "SHIELD 16.5x3.6", "BMI-S-202-F",
        "RF_Shielding:Laird_Technologies_BMI-S-202-F_16.50x16.50mm",
        [("1", "GND", "passive")],
        {"1": "GND"},
        code="", height_mm=3.60,
        note="Laird BMI-S-202-F frame + BMI-S-202-C snap cover (16.50x16.50x3.60mm), DigiKey/Mouser hand-fit",
    )

    # Exact TI RJR0014A (VQFN-HR-14, 4.00 x 3.50 x 0.90 mm) land pattern per TI SNVSBD5D Drawing 4223976/H pp. 55-56!
    # All 14 pins verified micron-for-micron (min pad-to-pad gap 0.225 mm >= 0.18 mm JLCPCB 2 oz outer DRC):
    #   Left col (X=-1.85): 1 BIAS (L-pad), 2 VCC (-0.525), 3 AGND (0.0), 4 FB (+0.525), 5 PGOOD (L-pad)
    #   Top row (Y=-1.60/-1.45): 14 CBOOT (-1.125), 13 RBOOT (-0.625), 12 VIN2 (+0.45), 11 PGND2 (L-pad)
    #   Bot row (Y=+1.60/+1.45): 6 RT (-1.125), 7 EN/SYNC (-0.625), 8 VIN1 (+0.45), 9 PGND1 (L-pad)
    #   Right center (Y=0.0): 10 SW (X=+1.00, 2.40 x 0.40 mm straight into L3!)
    fp_rjr14 = b.custom_footprint(
        "TI_VQFN-HR-14_RJR0014A",
        [
            # Pin 1 (BIAS): top-left L-pad (vertical right leg 0.35x1.00 + lower horizontal toe 0.70x0.40)
            {"num": "1",  "kind": "smd", "shape": "rect", "at": (-1.675, -1.450), "size": (0.350, 1.000)},
            {"num": "1",  "kind": "smd", "shape": "rect", "at": (-1.850, -1.150), "size": (0.700, 0.400)},
            # Pins 2, 3, 4 (VCC, AGND, FB): left column 0.70 x 0.30 mm @ 0.525 mm pitch
            {"num": "2",  "kind": "smd", "shape": "rect", "at": (-1.850, -0.525), "size": (0.700, 0.300)},
            {"num": "3",  "kind": "smd", "shape": "rect", "at": (-1.850,  0.000), "size": (0.700, 0.300)},
            {"num": "4",  "kind": "smd", "shape": "rect", "at": (-1.850,  0.525), "size": (0.700, 0.300)},
            # Pin 5 (PGOOD): bottom-left L-pad (exact Y-mirror of Pin 1)
            {"num": "5",  "kind": "smd", "shape": "rect", "at": (-1.675,  1.450), "size": (0.350, 1.000)},
            {"num": "5",  "kind": "smd", "shape": "rect", "at": (-1.850,  1.150), "size": (0.700, 0.400)},
            # Pins 6, 7 (RT, EN/SYNC): bottom control pins 0.25 x 0.70 mm @ X=-1.125, -0.625
            {"num": "6",  "kind": "smd", "shape": "rect", "at": (-1.125,  1.600), "size": (0.250, 0.700)},
            {"num": "7",  "kind": "smd", "shape": "rect", "at": (-0.625,  1.600), "size": (0.250, 0.700)},
            # Pin 8 (VIN1): bottom power input 0.40 x 1.00 mm @ X=+0.450, Y=+1.450
            {"num": "8",  "kind": "smd", "shape": "rect", "at": ( 0.450,  1.450), "size": (0.400, 1.000)},
            # Pin 9 (PGND1): bottom-right power GND L-pad (0.40x1.00 vertical + 0.80x0.40 horizontal wing)
            {"num": "9",  "kind": "smd", "shape": "rect", "at": ( 1.600,  1.450), "size": (0.400, 1.000)},
            {"num": "9",  "kind": "smd", "shape": "rect", "at": ( 1.800,  1.150), "size": (0.800, 0.400)},
            # Pin 10 (SW): center-right high-current switch bar 2.40 x 0.40 mm @ X=+1.000, Y=0.000
            {"num": "10", "kind": "smd", "shape": "rect", "at": ( 1.000,  0.000), "size": (2.400, 0.400)},
            # Pin 11 (PGND2): top-right power GND L-pad (exact Y-mirror of Pin 9)
            {"num": "11", "kind": "smd", "shape": "rect", "at": ( 1.600, -1.450), "size": (0.400, 1.000)},
            {"num": "11", "kind": "smd", "shape": "rect", "at": ( 1.800, -1.150), "size": (0.800, 0.400)},
            # Pin 12 (VIN2): top power input 0.40 x 1.00 mm @ X=+0.450, Y=-1.450
            {"num": "12", "kind": "smd", "shape": "rect", "at": ( 0.450, -1.450), "size": (0.400, 1.000)},
            # Pins 13, 14 (RBOOT, CBOOT): top bootstrap pins 0.25 x 0.70 mm @ X=-0.625, -1.125
            {"num": "13", "kind": "smd", "shape": "rect", "at": (-0.625, -1.600), "size": (0.250, 0.700)},
            {"num": "14", "kind": "smd", "shape": "rect", "at": (-1.125, -1.600), "size": (0.250, 0.700)},
        ],
        descr="TI RJR0014A VQFN-HR-14 4.00x3.50x0.90mm HotRod (SNVSBD5D 4223976/H pp. 55-56; LM61460AANRJRR / AFSQRJRRQ1)",
        courtyard=(4.90, 4.40),
        body=(4.00, 3.50),
        model_3d="pcb/aircraft_usb_charger/3d/TI_VQFN-HR-14_RJR0014A.step",
    )

    # U2: TI LM61460AANRJRR (LCSC C2864505, $1.58, 3-36 V op / 42 V abs max, 6 A HotRod sync buck, VQFN-14-HR RJR0014A,
    # -40..+150 C TJ, V_FB=1.000 V, fsw=1.858 MHz @ R8=6.8k, RBOOT=100R -> 2.7 ns SW rise for low VHF/GPS harmonics!).
    # Pin-for-pin drop-in compatible with AEC-Q100 FPWM + Spread Spectrum LM61460AFSQRJRRQ1 (LCSC C2876600, $2.64) on the
    # exact same RJR0014A footprint, R8=6.8k, and R24=100R!
    # BIAS (Pin 1) tied to GND per TI SNVSBD5D Table 6-1 (VOUT reaches 12.6 V > 12 V & BIAS abs max 16 V < 24.4 V D2!).
    b.part(
        "U2", "LM61460AAN", "LM61460AANRJRR",
        fp_rjr14,
        [
            ("1", "BIAS", "power_in"), ("2", "VCC", "power_out"), ("3", "AGND", "power_in"),
            ("4", "FB", "input"), ("5", "PGOOD", "open_collector"), ("6", "RT", "passive"),
            ("7", "EN_SYNC", "input"), ("8", "VIN1", "power_in"), ("9", "PGND1", "power_in"),
            ("10", "SW", "power_out"), ("11", "PGND2", "power_in"), ("12", "VIN2", "power_in"),
            ("13", "RBOOT", "passive"), ("14", "CBOOT", "passive"),
        ],
        {
            "1": "GND", "2": "BUCK_INTVCC", "3": "GND",
            "4": "BUCK_FB", "5": "BUCK_PG", "6": "BUCK_RT",
            "7": "BUCK_EN", "8": "VIN_FILT", "9": "GND",
            "10": "BUCK_SW", "11": "GND", "12": "VIN_FILT",
            "13": "BUCK_RBOOT", "14": "BUCK_BST",
        },
        code="C2864505", height_mm=1.0,
        abs_max_v={
            "1": {"min": -0.3, "max": 16.0}, "2": {"min": -0.3, "max": 5.5},
            "4": {"min": -0.3, "max": 16.0}, "5": {"min": 0.0, "max": 20.0},
            "6": {"min": -0.3, "max": 5.5}, "7": {"min": -0.3, "max": 42.0},
            "8": {"min": -0.3, "max": 42.0}, "10": {"min": -0.3, "max": 42.0},
            "12": {"min": -0.3, "max": 42.0},
        },
        model={
            "kind": "buck", "v_out": 5.006, "v_ref": 1.000, "tol": 0.010, "f_sw": 1.858e6, "i_limit": 8.9,
            "v_in_min": 3.0, "v_in_max": 36.0, "r_ds_hs": 0.041, "r_ds_ls": 0.021, "t_soft_start_s": 0.005,
            "uvlo_on": 3.95, "uvlo_off": 2.95, "pg_threshold": 0.92, "pg_threshold_falling": 0.90,
            "en_on": 1.263, "en_off": 0.909, "mode": "pcm", "light_load": "dcm", "i_q": 0.000018,
            "t_on_min_s": 55e-9, "t_off_min_s": 65e-9, "i_peak_min_a": 0.25,
            "pins": {"vin": "8", "sw": "10", "fb": "4", "en": "7", "pg": "5", "gnd": "9"},
            "src": "TI LM61460 datasheet SNVSBD5D (LCSC C2864505; pin-compat C2876600 AFSQRJRRQ1): VIN 3.0-36 V op / 42 V abs, "
                   "6 A cont, VFB 1.000 V +/-1%, fsw 1.858 MHz @ RT=6.8k (Eq. 2), RDS(on) 41/21 mOhm typ, "
                   "tON_MIN 55 ns typ (70 ns max), tOFF_MIN 65 ns, EN 1.263 V / 28% hyst, RBOOT=100R -> 2.7 ns SW rise",
        },
        thermal={
            "tj_max_c": 150.0, "rth_ja_k_per_w": 25.0, "margin_c": 25.0,
            "src": "TI LM61460 datasheet SNVSBD5D Table 7.3 (RJR0014A 4-layer EVM): RthJA 25 C/W, TJ max 150 C; DER-01 25 C margin",
        },
    )

    # Symmetrical HotRod input hot-loop decoupling on BOTH VIN1 & VIN2 sides (all 100 V DER-01 rated!).
    add_cap(b, "C10", "4u7_100v", "VIN_FILT", "GND", include_esl=False)
    add_cap(b, "C11", "100n100", "VIN_FILT", "GND", include_esl=False)
    add_cap(b, "C12", "4u7_100v", "VIN_FILT", "GND", include_esl=False)
    add_cap(b, "C13", "100n100", "VIN_FILT", "GND", include_esl=False)

    # U2 local support passives per TI SNVSBD5D: VCC (1 uF C14 to AGND), CBOOT (100 nF 100V C15 to SW),
    # RBOOT (100R R24 between CBOOT & RBOOT -> 2.7 ns SW rise eliminating overshoot & -6..10 dB VHF/GPS harmonics!),
    # RT (6.8k R8 -> 1.858 MHz: >1.71 MHz AM band, Eq. 7 t_ON=81.6 ns > 70 ns @ 33V->5V, Eq. 10 L_min=2.07 uH <= 2.2 uH!),
    # EN/SYNC divider (R9=100k, R10=47k + U1.PGOOD), PGOOD pullup (R11=100k to VCC per Sec 9.2.2.8). Internal 5 ms SS.
    add_cap(b, "C14", "1u50", "BUCK_INTVCC", "GND")
    add_cap(b, "C15", "100n100", "BUCK_BST", "BUCK_SW")
    add_res(b, "R24", 100, "BUCK_BST", "BUCK_RBOOT", series=True)
    add_res(b, "R8", 6800, "BUCK_RT", "GND")
    add_res(b, "R9", 100000, "VIN_FILT", "BUCK_EN")
    add_res(b, "R10", 47000, "BUCK_EN", "GND")
    add_res(b, "R11", 100000, "BUCK_INTVCC", "BUCK_PG")

    # L3: cjiang FEXU0420S2R2MBS (LCSC C54777963, 2.2 uH, 8.0 A Isat/Irms, 23 mOhm, 2.0 mm H -> 1.60 mm lid air gap!).
    b.part(
        "L3", "2.2uH 8A", "FEXU0420S2R2MBS", "Inductor_SMD:L_Coilcraft_XAL4020-XXX",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": "BUCK_SW", "2": "VBUS_SW"},
        code="C54777963", height_mm=2.0, series=True,
        abs_max_v={"1": 42.0, "2": 42.0},
        model={
            "kind": "L", "l": 2.2e-6, "dcr": 0.023, "i_sat": 8.0, "l_sat_frac": 0.70, "tc_max_c": 125.0, "tol": 0.20,
            "src": "cjiang FEXU0420S2R2MBS (LCSC C54777963, live stock 2,743): 2.2 uH +/-20%, DCR 23 mOhm, Isat 8.0 A, Irms 8.0 A, 2.0 mm H bottom-blade",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 27.2, "margin_c": 25.0,
            "src": "cjiang FEXU0420S2R2MBS: Irms 8.0 A (40 K rise) -> Rth = 40 / (64 * 0.023) = 27.2 K/W; Tc max 125 C",
        },
    )

    # Buck output ceramics inside shield can (2x 22 uF 25V 1210 X7R + HF shunts) and sharp low-leakage direct-FB divider:
    # Split top leg R12 (150k) + R20 (49.9k) = 199.9k (19.99 mV/100 nA IDAC step, 5.052 V default); sharp 6.8 V Zener
    # D5 (BZT52C6V8, <100 nA leakage at 3.72 V FB_MID @ 12 V!) clamps FB_MID <= 7.2 V under 24.4 V D2 surge ->
    # BUCK_FB <= 7.2 * 47.5 / (49.9 + 47.5) = 3.51 V < 4.0 V abs max (TVS-02 clean + zero thermal VOUT drift!).
    add_cap(b, "C17", "22u25", "VBUS_SW", "GND")
    add_cap(b, "C18", "22u25", "VBUS_SW", "GND")
    add_cap(b, "C19", "100n", "VBUS_SW", "GND")
    add_cap(b, "C20", "1n", "VBUS_SW", "GND")
    add_res(b, "R12", 150000, "VBUS_SW", "FB_MID")
    add_res(b, "R20", 49900, "FB_MID", "BUCK_FB")
    b.part(
        "D5", "BZT52C6V8", "BZT52C6V8", "Diode_SMD:D_SOD-123",
        [("1", "K", "passive"), ("2", "A", "passive")],
        {"1": "FB_MID", "2": "GND"},
        code="C2120", height_mm=1.1,
        model={
            "kind": "zener", "vz": 6.8, "iz": 0.005, "rz": 15.0, "p_max_w": 0.50,
            "src": "JSCJ BZT52C6V8 datasheet (LCSC C2120, SOD-123): VZ 6.4-7.2 V (6.8 V nom) @ 5 mA, sharp avalanche knee (<100 nA @ 4 V), 500 mW",
        },
    )
    add_cap(b, "C21", "10p", "VBUS_SW", "BUCK_FB")
    add_res(b, "R13", 49900, "BUCK_FB", "GND")  # V_FB=1.000 V -> V_OUT(def) = 1.000*(1+199.9/49.9) = 5.006 V!

    # =================================================================================================================
    #  STAGE 4: PD-QC — Infineon CYPD3175 (002-16951 Table 2 Exact Pinout!), Cold-Socket P-FET Q2, 5 mOhm Shunt & FB1
    # =================================================================================================================
    add_cap(b, "C22", "22u25", "VBUS_SW", "GND")  # 3rd 22 uF 25V 1210 right at Q2 source (66 uF total 125 C ceramic)

    # Q2: Vishay SQJ459EP-T1_GE3 (-60 V, 18 mOhm max @ -10 V, AEC-Q101) cold-socket VBUS provider P-FET w/ AN218238 RC.
    b.part(
        "Q2", "SQJ459EP", "SQJ459EP-T1_GE3", "Package_SO:PowerPAK_SO-8L_Single",
        [("1", "S1", "passive"), ("2", "S2", "passive"), ("3", "S3", "passive"), ("4", "G", "input"), ("5", "D", "passive")],
        {"1": "VBUS_SW", "2": "VBUS_SW", "3": "VBUS_SW", "4": "Q2_GATE", "5": "VBUS_PRE"},
        code="C3289501", height_mm=1.1, series=True,
        abs_max_v={
            "1": {"min": -0.3, "max": 60.0}, "2": {"min": -0.3, "max": 60.0}, "3": {"min": -0.3, "max": 60.0},
            "4": {"min": -20.0, "max": 60.0}, "5": {"min": -0.3, "max": 60.0},
        },
        model={
            "kind": "mosfet", "type": "pmos", "vth": -2.0, "kp": 20.0, "lambda": 0.01,
            "rds_on": 0.018, "vgs_rds_on": -10.0, "v_ds_max": 60.0, "v_gs_max": 20.0,
            "pins": {"d": "5", "g": "4", "s": "1"},
            "src": "Vishay SQJ459EP-T1_GE3 datasheet Doc 66963 (LCSC C3289501): -60 V, RDS(on) 18 mOhm max @ -10 V, AEC-Q101",
        },
        thermal={
            "tj_max_c": 175.0, "rth_ja_k_per_w": 55.0, "margin_c": 25.0,
            "src": "Vishay SQJ459EP datasheet: TJ max 175 C, RthJA 55 K/W on PCB; DER-01 25 C margin",
        },
    )
    add_res(b, "R14", 100000, "VBUS_SW", "VBUS_P_CTRL")  # Keeps Q2 OFF until CYPD3175 enables VBUS provider
    add_res(b, "R21", 10000, "VBUS_P_CTRL", "Q2_GATE")   # AN218238 soft-start gate slew resistor
    add_cap(b, "C37", "10n", "VBUS_SW", "Q2_GATE")       # 10 nF soft-start gate slew cap (~100 us ramp)

    # U3: Infineon CYPD3175-24LQXQT (EZ-PD CCG3PA, 24-QFN 4x4 mm) — EXACT official 002-16951 Rev. *F Table 2 pinout!
    # Integrates +/-8 kV contact / +/-15 kV air IEC ESD & 22 V VBUS-short OVP on CC1/CC2/DP0/DM0 (p. 17).
    # VDDD (Pin 23) decoupled ONLY with 1 uF + 100 nF (zero external loads per 002-16951 p. 6!).
    b.part(
        "U3", "CYPD3175", "CYPD3175-24LQXQT",
        "Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm",
        [
            ("1", "P1_0", "no_connect"), ("2", "P1_1", "no_connect"), ("3", "VBUS_P_CTRL", "output"),
            ("4", "VBUS_C_CTRL", "no_connect"), ("5", "DP1", "no_connect"), ("6", "DM1", "no_connect"),
            ("7", "SWD_DAT_0", "no_connect"), ("8", "SWD_CLK_0", "no_connect"), ("9", "AXRES", "no_connect"),
            ("10", "P2_1", "no_connect"), ("11", "VBUS_C_MON_DISCHARGE", "input"), ("12", "P2_2", "no_connect"),
            ("13", "P2_3", "no_connect"), ("14", "CC2", "bidirectional"), ("15", "CC1", "bidirectional"),
            ("16", "DM0", "bidirectional"), ("17", "DP0", "bidirectional"), ("18", "VBUS_IN_DISCHARGE", "power_in"),
            ("19", "CSP", "input"), ("20", "FB", "bidirectional"), ("21", "CATH_COMP", "no_connect"),
            ("22", "GND", "power_in"), ("23", "VDDD", "power_out"), ("24", "VCCD", "power_out"),
            ("25", "EPAD", "power_in"),
        ],
        {
            "3": "VBUS_P_CTRL", "11": "VBUS_PRE",
            "14": "PD_CC2", "15": "PD_CC1", "16": "PD_DM", "17": "PD_DP",
            "18": "VBUS_SW", "19": "PD_CSP", "20": "BUCK_FB",
            "22": "GND", "23": "PD_VDDD", "24": "PD_VCCD", "25": "GND",
        },
        code="C2952419", height_mm=0.80,
        abs_max_v={
            "3": {"min": -0.3, "max": 28.0}, "11": {"min": -0.3, "max": 28.0},
            "14": {"min": -0.3, "max": 24.0}, "15": {"min": -0.3, "max": 24.0},
            "16": {"min": -0.3, "max": 24.0}, "17": {"min": -0.3, "max": 24.0},
            "18": {"min": -0.3, "max": 28.0}, "19": {"min": -0.3, "max": 6.0},
            "20": {"min": -0.3, "max": 5.5}, "23": {"min": -0.3, "max": 6.0}, "24": {"min": -0.3, "max": 2.2},
        },
    )
    add_cap(b, "C28", "100n", "VBUS_SW", "GND")    # Dedicated 100 nF bypass right at U3 Pin 18 (VBUS_IN_DISCHARGE)
    add_cap(b, "C23", "1u50", "PD_VDDD", "GND")    # Stability cap ONLY on VDDD (zero external load per 002-16951 p. 6!)
    add_cap(b, "C24", "100n", "PD_VDDD", "GND")    # HF decoupling on VDDD
    add_cap(b, "C25", "1u50", "PD_VCCD", "GND")    # Core regulator stability cap on VCCD

    # R15: Vishay Dale WSL12065L000FEA (5.0 mOhm +/-1%, 0.25 W, AEC-Q200) single-ended low-side shunt to U3 Pin 19 (CSP).
    b.part(
        "R15", "5mR 1%", "WSL12065L000FEA", "Resistor_SMD:R_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": "USB_GND_PRE", "2": "GND"},
        code="C844482", height_mm=0.65, series=True,
        abs_max_v={"1": 30.0, "2": 30.0},
        model={
            "kind": "R", "r": 0.005, "p_rated_w": 0.25, "tempco_ppm": 110.0, "tol": 0.01,
            "src": "Vishay Dale WSL12065L000FEA datasheet (LCSC C844482): 5.0 mOhm +/-1%, 0.25 W @ 70 C, AEC-Q200",
        },
    )
    add_res(b, "R16", 100, "USB_GND_PRE", "PD_CSP")
    add_cap(b, "C26", "100p", "PD_CSP", "GND")

    # Green Power-Good bench indicator LED on VBUS_SW (visible at 5V-12V, <= 3.0 mA).
    add_res(b, "R18", 3300, "VBUS_SW", "LED_PG_A")
    b.part(
        "D4", "GRN PG", "KT-0603G", "LED_SMD:LED_0603_1608Metric",
        [("1", "K", "passive"), ("2", "A", "passive")],
        {"1": "GND", "2": "LED_PG_A"},
        code="C12624", height_mm=0.8,
        model={
            "kind": "led", "vf_v": 2.9, "if_a": 0.010, "n": 2.2, "rs": 10.0, "tol": 0.10, "dist": "uniform",
            "i_max_a": 0.025, "p_max_w": 0.075, "color": "green",
            "src": "KENTO KT-0603G datasheet (LCSC C12624): VF 2.7-3.1 V @ 10 mA, IF 25 mA max",
        },
    )

    # FB1: Chilisin BBUP00321611121Y00 (LCSC C6751041, 120 ohm @ 100 MHz, 6 A, 12 mOhm DCR, -55..+125 C, #309 Tier 1!).
    b.part(
        "FB1", "120R@100M 6A", "BBUP00321611121Y00", "Inductor_SMD:L_1206_3216Metric",
        [("1", "1", "passive"), ("2", "2", "passive")],
        {"1": "VBUS_PRE", "2": "VBUS_FB"},
        code="C6751041", height_mm=1.3, series=True,
        abs_max_v={"1": 50.0, "2": 50.0},
        model={
            "kind": "ferrite", "r_dc": 0.012, "r_ac": 120.0, "l": 191e-9, "i_rated": 4.0, "tol": 0.25,
            "src": "Chilisin BBUP00321611121Y00 datasheet (LCSC C6751041, live stock 409): 120 ohm +/-25% @ 100 MHz, 6 A (4 A derated @ 125 C), 12 mOhm DCR, -55..+125 C",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 55.0, "margin_c": 25.0,
            "src": "Chilisin BBUP00321611121Y00 1206 power bead: 6 A @ 85 C -> ~55 K/W on 2 oz copper; Tc max 125 C",
        },
    )

    # =================================================================================================================
    #  STAGE 5: USB-EMI — 2.0 mm Moat VHF Quarantine Wall, Onboard USB-C (J2) & Full QC3/PD3 External Breakout (J3)
    # =================================================================================================================
    # L4: TDK ACM70V-701-2PL-TL00 output VHF power CM choke isolating 1 m USB cable from switching core ground.
    # Winding 1-4 carries USB_GND_PRE -> USB_GND along top edge (directly beside R15 shunt & USB_GND via array);
    # winding 2-3 carries VBUS_FB -> USB_VBUS along lower edge (straight line from FB1.2 & straight down to J2 VBUS!).
    b.part(
        "L4", "700R@100M 4A", "ACM70V-701-2PL-TL00", "Inductor_SMD:L_CommonModeChoke_TDK_ACM7060",
        [("1", "IN-", "passive"), ("2", "IN+", "passive"), ("3", "OUT+", "passive"), ("4", "OUT-", "passive")],
        {"1": "USB_GND_PRE", "2": "VBUS_FB", "3": "USB_VBUS", "4": "USB_GND"},
        code="C76582", height_mm=3.5, series=True,
        abs_max_v={"1": 80.0, "2": 80.0, "3": 80.0, "4": 80.0},
        model={
            "kind": "cm_choke",
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "l_cm": 7.5e-6, "k": 0.985, "dcr": 0.015, "r_core": 1400.0,
            "c_w": 0.35e-12, "c_inter": 2.0e-12, "i_rated": 4.0, "tc_max_c": 125.0,
            "src": "TDK ACM70V-701-2PL-TL00 datasheet (LCSC C76582): L_ref 7.5 uH, Z_CM 700 ohm typ @ 100 MHz (r_core/2), 4.0 A @ 125 C, 15 mOhm DCR max, 80 V",
        },
        thermal={
            "tc_max_c": 125.0, "rth_ja_k_per_w": 52.0, "margin_c": 25.0,
            "src": "TDK ACM70V-701-2PL-TL00 datasheet: 4.0 A @ 125 C (25 K self-rise to 150 C max across 2x15 mOhm = 0.48 W -> 52 K/W)",
        },
    )

    # L5: TDK ACM2012H-900-2P-T03 (AEC-Q200, -40..+105 C -> +35 C DER-01 margin @ 70 C!, 90 ohm @ 100 MHz CM, 0.30 ohm
    # max DCR for zero attenuation on 0.6 V / 3.3 V QC 2.0/3.0 D+/D- negotiation!). Windings 1-4 (D+) and 2-3 (D-).
    b.part(
        "L5", "90R@100M 105C", "ACM2012H-900-2P-T03", "Inductor_SMD:L_CommonModeChoke_Coilank_ACM2012",
        [("1", "IN1", "passive"), ("2", "IN2", "passive"), ("3", "OUT2", "passive"), ("4", "OUT1", "passive")],
        {"1": "PD_DP", "2": "PD_DM", "3": "USB_DN", "4": "USB_DP"},
        code="C448605", height_mm=1.2, series=True,
        abs_max_v={"1": 50.0, "2": 50.0, "3": 50.0, "4": 50.0},
        model={
            "kind": "cm_choke",
            "pins": {"in1": "1", "out1": "4", "in2": "2", "out2": "3"},
            "l_cm": 0.25e-6, "k": 0.990, "dcr": 0.30, "r_core": 180.0,
            "c_w": 0.50e-12, "c_inter": 1.2e-12, "i_rated": 0.30, "tc_max_c": 105.0,
            "src": "TDK ACM2012H-900-2P-T03 datasheet (LCSC C448605, AEC-Q200): Z_CM 90 ohm @ 100 MHz, 300 mA, 0.30 ohm max DCR, -40..+105 C",
        },
        thermal={
            "tc_max_c": 105.0, "rth_ja_k_per_w": 180.0, "margin_c": 25.0,
            "src": "TDK ACM2012H-900-2P-T03 0805 AEC-Q200 signal CM choke: max 300 mA (<54 mW), Tc max 105 C (+35 C DER-01 margin)",
        },
    )

    # FB2, FB3: Murata BLM15HG102SN1D (1,000 ohm @ 100 MHz, 250 mA, 1.1 ohm DCR, +125 C) VHF/UHF isolation on CC1 & CC2.
    for _ref, _n1, _n2 in (("FB2", "PD_CC1", "USB_CC1"), ("FB3", "PD_CC2", "USB_CC2")):
        b.part(
            _ref, "1k@100M", "BLM15HG102SN1D", "Inductor_SMD:L_0402_1005Metric",
            [("1", "1", "passive"), ("2", "2", "passive")],
            {"1": _n1, "2": _n2},
            code="C76889", height_mm=0.55, series=True,
            abs_max_v={"1": 30.0, "2": 30.0},
            model={
                "kind": "ferrite", "r_dc": 1.1, "r_ac": 1000.0, "l": 1.59e-6, "i_rated": 0.25, "tol": 0.25,
                "src": "Murata BLM15HG102SN1D datasheet (LCSC C76889): 1000 ohm @ 100 MHz, 250 mA, 1.1 ohm DCR, -55..125 C",
            },
        )
    # 220 pF C0G VHF shunts on CC1/CC2 (strictly centered in USB-PD 3.0 200-600 pF spec alongside CYPD3175 CC capacitance!).
    add_cap(b, "C30", "220p", "USB_CC1", "USB_GND")
    add_cap(b, "C31", "220p", "USB_CC2", "USB_GND")

    # D2: SMBJ15A output VBUS surge/ESD TVS (VRWM 15 V > 12.6 V max QC/PD, VC 24.4 V < CYPD3175 28 V & Q2 60V/1.6).
    b.part(
        "D2", "SMBJ15A", "SMBJ15A", "Diode_SMD:D_SMB",
        [("1", "K", "passive"), ("2", "A", "passive")],
        {"1": "USB_VBUS", "2": "USB_GND"},
        code="C83846", height_mm=2.45,
        tvs={"vrwm": 15.0, "vbr_min": 16.7, "vc_max": 24.4},
        model={
            "kind": "tvs", "vrwm": 15.0, "vbr_min": 16.7, "vc_max": 24.4, "ipp": 24.6, "p_max_w": 600.0,
            "bidirectional": False,
            "src": "SMBJ15A datasheet (LCSC C83846): VRWM 15.0 V, VBR min 16.7 V, VC max 24.4 V @ IPP 24.6 A, 600 W",
        },
    )

    # Multi-band staggered port shunt bank covering VHF NAV/COM (108-137 MHz), ILS GS (330 MHz), ADS-B (978/1090 MHz),
    # GPS L5/L2/L1 (1176-1575 MHz), and Bluetooth/2.4 GHz Wi-Fi (2.40-2.48 GHz), plus 10 uF 50V USB-C port damper!
    add_cap(b, "C42", "10p", "USB_VBUS", "USB_GND")   # SRF ~2.3 GHz -> GPS L1 & BT/2.4 GHz Wi-Fi shunt
    add_cap(b, "C32", "33p", "USB_VBUS", "USB_GND")   # SRF ~1.2 GHz -> ADS-B 978/1090 & GPS L5/L2 shunt
    add_cap(b, "C33", "100p", "USB_VBUS", "USB_GND")  # SRF ~600 MHz -> ILS GS & VHF COM harmonic shunt
    add_cap(b, "C34", "1n", "USB_VBUS", "USB_GND")    # SRF ~200 MHz -> VHF NAV/COM shunt
    add_cap(b, "C35", "10n", "USB_VBUS", "USB_GND")   # HF / Marker Beacon shunt
    add_cap(b, "C36", "10u50", "USB_VBUS", "USB_GND") # USB-C max 10 uF bulk cap damping L4 load-step transient

    # J2 (Output #1): Korean Hroparts Elec TYPE-C-31-M-12 (LCSC C165948, 219k JLCPCB-native SMT stock, leastPatch=2!)
    # 5 A / 20 V 16-pin shielded onboard USB-C receptacle (10k cycles, -30..+80 C, 4x THT shield slots, single-row SMD).
    b.part(
        "J2", "USB-C 5A", "TYPE-C-31-M-12",
        "Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12",
        [
            ("A1", "GND_A1", "passive"), ("A4", "VBUS_A4", "passive"), ("A5", "CC1", "passive"),
            ("A6", "DP_A6", "passive"), ("A7", "DN_A7", "passive"), ("A8", "SBU1", "no_connect"),
            ("A9", "VBUS_A9", "passive"), ("A12", "GND_A12", "passive"),
            ("B1", "GND_B1", "passive"), ("B4", "VBUS_B4", "passive"), ("B5", "CC2", "passive"),
            ("B6", "DP_B6", "passive"), ("B7", "DN_B7", "passive"), ("B8", "SBU2", "no_connect"),
            ("B9", "VBUS_B9", "passive"), ("B12", "GND_B12", "passive"),
            ("SH", "SHIELD", "passive"),
        ],
        {
            "A1": "USB_GND", "A12": "USB_GND", "B1": "USB_GND", "B12": "USB_GND", "SH": "USB_GND",
            "A4": "USB_VBUS", "A9": "USB_VBUS", "B4": "USB_VBUS", "B9": "USB_VBUS",
            "A5": "USB_CC1", "B5": "USB_CC2",
            "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DN", "B7": "USB_DN",
        },
        code="C165948", height_mm=3.26,
        model={
            "kind": "connector", "i_rated_a": 5.0, "r_contact": 0.015,
            "src": "Korean Hroparts Elec TYPE-C-31-M-12 datasheet (LCSC C165948, JLCPCB SMT stock 219k): 5.0 A / 20 V, 16-pin, 10k cycles, -30..+80 C",
        },
    )

    # J3 (Output #2): Compact 2x4 2.00 mm external panel-mount USB breakout header (100% full QC 3.0 & USB-PD 3.0!).
    # Shared single negotiated QC/PD rail with J2 (use either J2 direct OR J3 panel-mount per install, never both at once).
    b.part(
        "J3", "EXT QC/PD USB", "PHD-2*4A",
        "Connector_PinHeader_2.00mm:PinHeader_2x04_P2.00mm_Vertical",
        [
            ("1", "VBUS_1", "passive"), ("2", "VBUS_2", "passive"),
            ("3", "USB_GND", "passive"), ("4", "SHIELD", "passive"),
            ("5", "USB_DP", "passive"), ("6", "USB_DN", "passive"),
            ("7", "USB_CC1", "passive"), ("8", "USB_CC2", "passive"),
        ],
        {
            "1": "USB_VBUS", "2": "USB_VBUS",
            "3": "USB_GND", "4": "USB_GND",
            "5": "USB_DP", "6": "USB_DN",
            "7": "USB_CC1", "8": "USB_CC2",
        },
        code="C20701", height_mm=6.6,
        note="External panel-mount USB breakout (full QC 3.0/PD 3.0: 2x VBUS, 2x USB_GND/SHIELD, D+, D-, CC1, CC2; 6.6 mm unmated / 11.4 mm mated; single-port use)",
    )

    # =================================================================================================================
    #  Net Limits (TVS-02 / STRESS-04) & Native Nihil Circuit Simulation Environment (Universal 6-33 V, #150!)
    # =================================================================================================================
    b.net_limits("+14V_IN", operating_max=33.0, worst=53.3,
                 basis="Universal 6-33 V aircraft input (14V post-LTC7820 or direct 28V/32.2V abnormal), clamped <= 53.3 V by D1 SMBJ33CA")
    b.net_limits("VIN_EFUSE", operating_max=33.0, worst=36.0,
                 basis="U1 TPS26630 OVP trips at 34.32 V (< 5 us), clamping VIN_EFUSE <= 36.0 V (< 42 V LT8640S abs max)")
    b.net_limits("VIN_FILT", operating_max=33.0, worst=36.0,
                 basis="Filtered buck input downstream of U1 34.32 V OVP & L2 -> <= 36.0 V (< 42 V LT8640S abs max)")
    b.net_limits("EFUSE_UVLO", worst=53.3 * 66.0 / 286.0, basis="R2/(R3+R4) divider of D1 53.3 V clamp = 12.30 V << 67 V")
    b.net_limits("EFUSE_OVP", worst=53.3 * 10.0 / 286.0, basis="R4/(R2+R3+R4) divider of D1 53.3 V clamp = 1.864 V < 5.5 V")
    b.net_limits("EFUSE_PGTH", worst=36.0 * 15.0 / 62.0, basis="R5/R6 divider of U1 OVP-clamped 36.0 V rail = 8.71 V << 67 V")
    b.net_limits("EFUSE_SHDN", worst=4.5, basis="U1.12 internal 1.2 MOhm pull-up to 4.17 V only (< 5.5 V abs max); J4 dry-contact switch to GND")
    b.net_limits("SW_SHDN", worst=4.5, basis="J4 external ON/OFF switch terminal isolated via FB4 (1 kOhm @ 100 MHz) + C38 (10 nF)")
    b.net_limits("BUCK_EN", worst=36.0 * 47.0 / 147.0, basis="R9/R10 divider of U1 OVP-clamped 36.0 V VIN_FILT = 11.51 V << 42 V")
    b.net_limits("FB_MID", worst=7.2, basis="D5 BZT52C6V8 sharp Zener clamp (max 7.2 V at 115 uA through 150k R12 under 24.4 V D2 surge)")
    b.net_limits("BUCK_FB", worst=7.2 * 49.9 / (49.9 + 49.9), basis="R20 (49.9k) / R13 (49.9k) divider from D5 7.2 V clamp = 3.600 V < 5.5 V U3 / 16 V U2 abs max")
    b.net_limits("USB_GND", worst=1.0, basis="USB_GND returns to board GND via L4 (15 mOhm) + R15 (5 mOhm); D2 clamps USB_VBUS relative to USB_GND")
    b.net_limits("VBUS_SW", operating_max=12.6, min=3.2, max=12.6, settle_s=0.012,
                 basis="QC 3.0 / USB-PD 3.0 regulated output range 3.3 V to 12.0 V (+/-5% tolerance)")
    b.net_limits("USB_VBUS", operating_max=12.6, basis="USB-C QC/PD max 12 V +5% = 12.6 V (< SMBJ15A 15 V VRWM)")

    # External sources for native Nihil Step 2 & Step 12 circuit stress scenarios (all real bench / IC-internal models).
    b.external_source(
        "AIRCRAFT_14V", "dc_source", net="+14V_IN", gnd="GND_IN", v=14.0, r_src=0.05, plugged=0,
        src="Primary 2:1 LTC7820 output rail model: 14.0 V nominal (12.0 V battery / 6.0 V cranking in scenarios), 50 mOhm lead",
    )
    # Models TPS26630 internal B_GATE charge pump (+10 V above IN_SYS = VIN_CM per SLVSE94G Fig. 9-11!).
    b.external_source(
        "BGATE_PUMP", "dc_source", net="EFUSE_BGATE", gnd="VIN_CM", v=10.0, r_src=100.0, plugged=0,
        src="TI TPS26630 internal B_GATE charge pump model: V(B_GATE)-V(IN_SYS/VIN_CM) = +10 V nominal (max 14 V)",
    )
    # Models TPS26630 DRV pin held at IN_SYS (VIN_CM) during normal forward conduction so Q3 (2N7002) stays firmly OFF.
    b.external_source(
        "EFUSE_DRV_SRC", "dc_source", net="EFUSE_DRV", gnd="VIN_CM", v=0.0, r_src=100.0, plugged=1,
        src="TI TPS26630 DRV pin model: held at IN_SYS (0 V Vgs on Q3) during normal forward conduction",
    )
    b.external_source(
        "PD_VBUS_EN", "dc_source", net="VBUS_P_CTRL", gnd="GND", v=0.0, r_src=100.0, plugged=0,
        src="Infineon CYPD3175 VBUS_P_CTRL open-drain PFET driver model (plugged=1 pulls PFET gate low on sink attach)",
    )
    b.external_source(
        "PD_FB_IDAC", "dc_source", net="BUCK_FB", gnd="GND", v=1.000, r_src=200000.0, plugged=1,
        src="Infineon CYPD3175 direct-feedback high-Z IDAC Norton model (200k source R: 1.00V->0uA/5.01V, -3.03V->20.15uA/9.03V, -6.03V->35.15uA/12.03V)",
    )
    b.external_source(
        "USB_LOAD_5V", "dc_source", net="USB_VBUS", gnd="USB_GND", v=0.0, r_src=1.70, plugged=0,
        src="Smartphone 5 V / 3 A resistive sink load across J2/J3 (0 V Thevenin behind 1.70 ohm -> 2.85 A @ 4.85 V)",
    )
    b.external_source(
        "USB_LOAD_IPAD", "dc_source", net="USB_VBUS", gnd="USB_GND", v=0.0, r_src=3.15, plugged=0,
        src="iPad Pro / EFB tablet 9 V / 2.8 A (~25 W) resistive sink load across J2/J3 (3.15 ohm -> 2.82 A @ 8.88 V)",
    )
    b.external_source(
        "USB_LOAD_QC", "dc_source", net="USB_VBUS", gnd="USB_GND", v=0.0, r_src=5.40, plugged=0,
        src="QC 3.0 / USB-PD 12 V / 2.2 A (26.4 W) resistive sink load across J2/J3 (5.40 ohm -> 1.67 A @ 9 V, 2.20 A @ 12 V)",
    )
    b.external_source(
        "USB_LOAD_VAR", "usb_source", net="USB_VBUS", gnd="USB_GND", v_oc=0.0, r_src=5.0, l_cable_uh=0.01, r_cable=0.01, plugged=0,
        src="Interactive variable USB-C resistive load (1.70..50 ohm -> 0.1..3.0 A) for live Nihil Sandbox tuning",
    )
    b.external_source(
        "PANEL_ON_OFF", "dc_source", net="SW_SHDN", gnd="GND", v=0.0, r_src=10.0, plugged=0,
        src="Optional cockpit panel ON/OFF dry-contact toggle across J4 (open/0 = default ON, closed/1 = pull U1.12 SHDN to GND)",
    )

    # Interactive Nihil Sandbox controls (live knobs, toggles, scopes, and 3-D IR thermal meters per #80 & #150!)
    b.sim_param(
        "AIRCRAFT_14V.v", label="Aircraft Input Bus (6V Crank .. 14V .. 28V/33V)",
        min=6.0, max=33.0, step=0.5, unit="V", default=14.0, group="AIRCRAFT BUS",
        probes=["+14V_IN", "VIN_FILT", "USB_VBUS", "AIRCRAFT_14V.I"],
    )
    b.sim_param(
        "AIRCRAFT_14V.plugged", label="Aircraft 14V Bus Connected",
        kind="toggle", default=1.0, group="AIRCRAFT BUS",
        probes=["+14V_IN", "VIN_FILT", "USB_VBUS"],
    )
    b.sim_param(
        "PANEL_ON_OFF.plugged", label="Panel J4 ON/OFF Shutdown Switch (Short = OFF)",
        kind="toggle", default=0.0, group="AIRCRAFT BUS",
        probes=["SW_SHDN", "EFUSE_SHDN"],
    )
    b.sim_param(
        "PD_VBUS_EN.plugged", label="USB-C Device Attached (Cold-Socket PFET)",
        kind="toggle", default=1.0, group="USB-C DEVICE",
        probes=["USB_VBUS", "VBUS_SW", "Q2_GATE"],
    )
    b.sim_param(
        "PD_FB_IDAC.v", label="QC 3.0 / USB-PD Target (1.00V=5V, -3.03V=9V, -6.03V=12V)",
        min=-6.03, max=1.00, step=0.20, unit="V", default=1.00, group="USB-C DEVICE",
        probes=["USB_VBUS", "VBUS_SW", "BUCK_FB"],
    )
    b.sim_param(
        "USB_LOAD_5V.plugged", label="Phone 5V / 2.85A Load",
        kind="toggle", default=1.0, group="USB-C DEVICE",
        probes=["USB_VBUS", "USB_LOAD_5V.I"],
    )
    b.sim_param(
        "USB_LOAD_IPAD.plugged", label="iPad / EFB 9V / 2.8A (25W) Load",
        kind="toggle", default=0.0, group="USB-C DEVICE",
        probes=["USB_VBUS", "USB_LOAD_IPAD.I"],
    )
    b.sim_param(
        "USB_LOAD_QC.plugged", label="Fast-QC 12V / 2.2A (26.4W) Load",
        kind="toggle", default=0.0, group="USB-C DEVICE",
        probes=["USB_VBUS", "USB_LOAD_QC.I"],
    )
    b.sim_param(
        "USB_LOAD_VAR.plugged", label="Custom Variable Load Enabled",
        kind="toggle", default=0.0, group="USB-C DEVICE",
        probes=["USB_VBUS", "USB_LOAD_VAR.I"],
    )
    b.sim_param(
        "USB_LOAD_VAR.r_src", label="Custom Load Resistance (1.7R=3A .. 50R=0.1A)",
        min=1.70, max=50.0, step=0.25, unit="ohm", default=5.0, group="USB-C DEVICE",
        probes=["USB_VBUS", "USB_LOAD_VAR.I"],
    )
    b.sim_param(
        "env.ambient_c", label="Avionics / Wing Bay Ambient Temp",
        min=-20.0, max=70.0, step=1.0, unit="degC", default=25.0, group="ENVIRONMENT",
    )
    b.sim_ui(
        groups=["AIRCRAFT BUS", "USB-C DEVICE", "ENVIRONMENT"],
        hidden=["BGATE_PUMP.v", "BGATE_PUMP.r_src", "EFUSE_DRV_SRC.v", "EFUSE_DRV_SRC.r_src",
                "EFUSE_DRV_SRC.plugged", "PD_VBUS_EN.v", "PD_VBUS_EN.r_src",
                "PD_FB_IDAC.r_src", "PD_FB_IDAC.plugged", "USB_LOAD_5V.v", "USB_LOAD_IPAD.v",
                "USB_LOAD_QC.v", "USB_LOAD_VAR.v_oc", "PANEL_ON_OFF.v", "PANEL_ON_OFF.r_src"],
        probes=["USB_VBUS", "VBUS_SW", "VIN_FILT", "+14V_IN", "AIRCRAFT_14V.I"],
        watch=[
            {"id": "USB_VBUS", "form": "scope"},
            {"id": "VBUS_SW", "form": "scope"},
            {"id": "VIN_FILT", "form": "scope"},
            {"id": "AIRCRAFT_14V.I", "form": "bar"},
            {"id": "+14V_IN", "form": "bar"},
            {"id": "U1.Tj", "form": "bar"},
            {"id": "U2.Tj", "form": "bar"},
            {"id": "Q2.Tj", "form": "bar"},
        ],
    )

    b.environment(
        -20.0, 70.0, 25.0, "vented", trace_rise_c=20.0,
        src="DESIGN_STANDARDS.md sec 0: experimental aircraft wing/cockpit bay -20..+70 C, IPC-2221B 20 C rise @ 1.25x load",
    )
    b.scenario_dir(os.path.join(HERE, "scenarios"))

    # =================================================================================================================
    #  Ultra-Compact 58.0 x 26.0 mm Outline, 4x M2 Mounting Holes, and Double-Sided 5-Stage Hand Placement (EMC-03/04)
    # =================================================================================================================
    b.outline([(0, 0), (W, 0), (W, H), (0, H)])
    for _idx, (_mx, _my) in enumerate(((2.4, 2.4), (55.6, 2.4), (2.4, 23.6), (55.6, 23.6)), start=1):
        b.hole(_mx, _my, 2.2, f"H{_idx}")  # M2.0 corner mounting holes (2.2 mm drill)

    # ---- Stage 1: IN-PROT (x = 0.0 .. 15.0 mm top; x = 5.2 .. 17.5 mm bottom)
    b.place("J1", 3.0, 10.3, 270)                      # 18 AWG flying-lead pads: Pin 1 (+14V) y=10.3, Pin 2 (GND_IN) y=15.7
    b.place("J4", 7.0, 23.8, 90)                       # Optional 2-pin external ON/OFF switch header (bottom-left edge)
    # TOP (F.Cu) — D1 rotated 180 deg so bidirectional GND_IN pad (left) drops straight to B.Cu without crossing +14V_IN!
    b.place("D1", 9.0, 3.6, 180)                       # SMBJ18CA bidir TVS: Pin 2 (GND_IN) left @ 6.85, Pin 1 (+14V_IN) right @ 11.15
    b.place("L1", 10.0, 13.0, 0)                       # Input CM choke straddling GND_IN (x=6.75) | GND (x=13.25) moat!
    b.place("C1", 6.8, 7.8, 90)                        # Local 100 nF HF shunt above L1.1 (+14V_IN stays strictly y<=12.4!)
    b.place("C2", 9.0, 7.8, 90)                        # Local 10 nF HF shunt above L1.1 (0 crossing across GND_IN_F.Cu!)
    b.place("D3", 12.2, 19.0, 90)                      # Red FLT diagnostic LED (top-visible)
    b.place("R7", 12.6, 23.2, 0)                       # Red FLT LED 4.7k resistor
    # BOTTOM (B.Cu, side="bottom") — ALL post-L1 parts strictly east of X=8.0 mm (zero moat bypass under J1/D1/L1!)
    # U1 rotated 270 deg so U1.1,2 (VIN_IN) face straight UP at Q1.5 (3.4 mm direct 2 oz B.Cu bar, 0 vias!) and
    # U1.19..24 (6x NC) face left toward L1 input moat!
    b.place("Q1", 13.0, 4.9, 180, side="bottom")       # 60V rev-pol N-FET (-0.5 mm up -> opens U1.3..6 escape corridor!)
    b.place("U1", 10.8, 13.0, 270, side="bottom")      # TPS26630RGER (rot=270: VIN_IN top, VIN_EFUSE bot, 6x NC left!)
    b.place("Q3", 15.8, 12.1, 0, side="bottom")        # 2N7002 fast B_GATE pulldown right on clean side (X>=13.87!)
    b.place("C3", 11.4, 8.7, 0, side="bottom")         # dVdT 10n (-0.6 mm up: 1.45 mm clear above U1.3..6, clear of SHDN!)
    b.place("R1", 15.6, 14.6, 0, side="bottom")        # ILIM 4.02k right/below U1.10 (y=13.25) -> zero crossing w/ dVdT!
    b.place("R2", 9.4, 19.2, 180, side="bottom")       # UVLO/OVP 115k (off VIN_IN, strictly X>=7.92!)
    b.place("R3", 12.6, 19.2, 0, side="bottom")        # UVLO/OVP 24.9k
    b.place("R4", 12.6, 21.4, 0, side="bottom")        # UVLO/OVP 10k
    b.place("R5", 15.8, 21.0, 0, side="bottom")        # PGTH 47k
    b.place("R6", 15.8, 23.2, 0, side="bottom")        # PGTH 15k
    b.place("C38", 19.0, 21.0, 0, side="bottom")       # SHDN 10 nF RF/ESD shunt right of VIN_EFUSE vias
    b.place("FB4", 19.0, 23.0, 0, side="bottom")       # SHDN 1 kOhm @ 100 MHz VHF bead right of VIN_EFUSE vias

    # ---- Stage 2: IN-EMI (x = 15.2 .. 20.2 mm top; x = 18.2 .. 22.8 mm bottom)
    # TOP (F.Cu)
    b.place("C5", 14.4, 4.4, 90)                       # eFuse output 100 nF HF bypass
    b.place("C41", 21.4, 23.0, 0)                      # 10 pF UHF / ADS-B / GPS / 2.4 GHz shunt clear of C7, SH1 & fence!
    b.place("C4", 17.6, 5.4, 90)                       # eFuse output 10 uF 50V 1210
    b.place("L2", 17.8, 13.0, 0)                       # Input DM filter 2.2 uH XAL4020 (clear of L1 & SH1!)
    b.place("C8", 14.4, 19.4, 90)                      # 1 nF C0G VHF shunt
    b.place("C7", 17.6, 19.8, 90)                      # Post-DM-filter 10 uF 50V 1210
    b.place("C9", 17.6, 23.8, 0)                       # 100 pF C0G VHF shunt
    # BOTTOM (B.Cu, side="bottom") — Solid-ceramic Middlebrook damper (R23 = 0.33R + C6/C39/C40 = 3x 4.7 uF 100V X7R)
    b.place("R23", 20.4, 3.6, 0, side="bottom")        # 0.33 ohm 0805 Middlebrook damping resistor
    b.place("C6", 20.4, 7.8, 0, side="bottom")         # 4.7 uF 100V 1210 X7R damper #1
    b.place("C39", 20.4, 12.6, 0, side="bottom")       # 4.7 uF 100V 1210 X7R damper #2
    b.place("C40", 20.4, 17.4, 0, side="bottom")       # 4.7 uF 100V 1210 X7R damper #3

    # ---- Stage 3: SW-CORE (x = 20.9 .. 38.7 mm top, SH1 centered at (29.8, 13.0); quiet support passives on B.Cu)
    # SH1 (BMI-S-202-F): outer pads x=21.15..38.45, y=4.35..21.65; clear interior x=22.15..37.45, y=5.35..20.65.
    b.place("SH1", 29.8, 13.0, 0)
    b.place("U2", 27.8, 13.0, 0)                       # LM61460AANRJRR (RJR0014A rot=0: SW right to L3, VIN1/2 up/down!)
    b.place("L3", 33.2, 13.0, 0)                       # FEXU0420S2R2MBS (2.0 mm tall -> 1.60 mm lid air gap under 3.60 mm SH1!)
    b.place("C10", 27.8, 7.6, 180)                     # Top VIN2 hot-loop 4.7 uF 100V (VIN_FILT right -> U2.12!)
    b.place("C11", 23.8, 7.6, 90)                      # Top VIN2 hot-loop 100 nF 100V 0603
    b.place("C12", 27.8, 18.4, 180)                    # Bottom VIN1 hot-loop 4.7 uF 100V (VIN_FILT right -> U2.8!)
    b.place("C13", 23.8, 18.4, 90)                     # Bottom VIN1 hot-loop 100 nF 100V 0603
    b.place("C14", 23.6, 13.0, 270)                    # VCC 1 uF 0805 (Pad 1 VCC top facing U2.2 VCC @ y=12.475!)
    b.place("C17", 33.6, 7.6, 0)                       # Output 22 uF 25V 1210 inside shield
    b.place("C18", 33.6, 18.4, 0)                      # Output 22 uF 25V 1210 inside shield
    # BOTTOM (B.Cu, side="bottom", x = 23.4 .. 31.2 mm) — Clear of U2 HotRod GND vias at (26.90, 13.0) & (30.45, 11.45/14.55)!
    b.place("R8", 24.8, 4.8, 0, side="bottom")         # RT 6.8k (1.858 MHz per TI SNVSBD5D Eq. 2!)
    b.place("R24", 24.8, 7.0, 0, side="bottom")        # RBOOT 100R SW-slew EMI damper (2.7 ns rise, replaces C16!)
    b.place("R9", 24.8, 9.2, 0, side="bottom")         # EN/UV pull-up 100k
    b.place("R10", 24.8, 11.8, 0, side="bottom")       # EN/UV pull-down 47k
    b.place("R11", 24.8, 14.2, 0, side="bottom")       # PG pull-up 100k to VCC (TI SNVSBD5D Sec 9.2.2.8)
    b.place("C19", 24.8, 16.8, 0, side="bottom")       # VBUS_SW 100 nF
    b.place("C20", 24.8, 19.4, 0, side="bottom")       # VBUS_SW 1 nF C0G
    b.place("R12", 28.0, 4.8, 0, side="bottom")        # Direct-FB top-upper 150k (leaves x=30.4 clear for VIN_FILT vias!)
    b.place("R20", 28.0, 7.0, 0, side="bottom")        # Direct-FB top-lower 49.9k
    b.place("R13", 28.0, 9.2, 0, side="bottom")        # Direct-FB bottom 49.9k (V_OUT def = 5.006 V)
    b.place("C21", 28.0, 15.8, 0, side="bottom")       # Feedforward 10 pF C0G (clear of U2 thermal & VIN_FILT vias!)
    b.place("C15", 28.0, 18.0, 0, side="bottom")       # BST 100 nF (leaves x=30.4 clear for bottom VIN_FILT vias!)
    b.place("D5", 28.0, 2.7, 0, side="bottom")         # BZT52C6V8 right above R12 (keeps FB_MID 100% on B.Cu, zero BUCK_SW crossing!)

    # ---- Stage 4: PD-QC (x = 32.0 .. 43.8 mm bottom; FB1 + green PG LED on F.Cu right outside SH1)
    # TOP (F.Cu) — neatly clear of SH1 (x<=38.9), L4 (y<=7.45), and U3 2x2 thermal vias at (41.2, 16.0)!
    b.place("FB1", 40.6, 12.2, 90)                     # Output VBUS 6A VHF ferrite bead (1206 vertical)
    b.place("D4", 40.6, 19.2, 90)                      # Green PG LED (top-visible)
    b.place("R18", 40.6, 22.8, 90)                     # Green PG LED 3.3k resistor
    # BOTTOM (B.Cu, side="bottom")
    b.place("C22", 34.4, 4.4, 0, side="bottom")        # Output 22 uF 25V 1210 right at Q2 source
    b.place("Q2", 34.8, 10.4, 0, side="bottom")        # SQJ459EP -60V cold-socket VBUS P-FET
    b.place("R14", 34.0, 15.6, 0, side="bottom")       # Q2 pull-up 100k
    b.place("R21", 34.0, 17.8, 0, side="bottom")       # Q2 AN218238 gate-slew 10k
    b.place("C37", 34.0, 20.0, 0, side="bottom")       # Q2 AN218238 gate-slew 10 nF
    b.place("U3", 41.2, 16.0, 0, side="bottom")        # CYPD3175 QC 3.0 / USB-PD 3.0 controller (002-16951 pinout)
    b.place("R15", 40.4, 4.2, 0, side="bottom")        # 5 mOhm current shunt right under L4.1 (2 mm USB_GND_PRE loop!)
    b.place("R16", 43.6, 4.2, 90, side="bottom")       # CSP 100R Kelvin filter right beside R15 (clear of R15 courtyard!)
    b.place("C23", 41.4, 6.8, 0, side="bottom")        # VDDD 1 uF 0805 (regulator stability ONLY)
    b.place("C24", 41.4, 9.4, 0, side="bottom")        # VDDD 100 nF
    b.place("C25", 41.4, 11.8, 180, side="bottom")     # VCCD 1 uF 0805 flipped 180 deg so pad 1 faces U3.24 straight on B.Cu!
    b.place("C28", 36.8, 22.0, 0, side="bottom")       # U3 Pin 18 VBUS_IN_DISCHARGE 100 nF bypass (below Q2/U3)
    b.place("C26", 40.4, 21.8, 0, side="bottom")       # CSP 100 pF right below U3.19

    # ---- Stage 5: USB-EMI (x = 42.5 .. 58.0 mm — 2.0 mm VHF Plane Moat x = 44.0..46.0 mm + J2 USB-C + J3 Ext QC/PD Header)
    # TOP (F.Cu) — Quarantine wall straddling x = 44.4 mm + C36 port damper + J2 onboard USB-C + J3 external panel header
    b.place("L4", 43.8, 4.2, 0)                        # Output power CM choke (top 1-4=GND, bot 2-3=VBUS straight to FB1/J2!)
    b.place("L5", 44.4, 11.6, 0)                       # TDK ACM2012H-900 (+105 C, 0.3R) D+/D- CM choke across moat
    b.place("FB2", 44.4, 14.8, 0)                      # CC1 1 kOhm @ 100 MHz bead across moat
    b.place("FB3", 44.4, 16.8, 0)                      # CC2 1 kOhm @ 100 MHz bead across moat
    b.place("C36", 52.2, 5.6, 0)                       # 10 uF 50V 1210 USB-C port bulk damper (clear of L4, USB_GND vias & H2!)
    b.place("J2", 54.80, 13.0, 90)                     # Output #1: HRO TYPE-C-31-M-12 (C165948) +0.45mm proud (58.45mm face, #284!)
    b.place("J3", 45.4, 23.6, 90)                      # Output #2: 2x4 2.0 mm external panel USB breakout (all pins on USB_GND!)
    # BOTTOM (B.Cu, side="bottom") — Quiet USB_GND TVS & staggered VHF/ADS-B/GPS/2.4G shunts (clear of J2 THT legs & NPTH pegs!)
    b.place("D2", 48.2, 5.6, 0, side="bottom")         # SMBJ15A output VBUS TVS on USB_GND (clear of top USB_GND vias & H2!)
    b.place("C42", 47.0, 9.6, 0, side="bottom")        # 10 pF C0G -> GPS L1 & BT/2.4 GHz Wi-Fi shunt
    b.place("C32", 47.0, 11.8, 0, side="bottom")       # 33 pF C0G -> ADS-B 978/1090 & GPS L5/L2 shunt
    b.place("C33", 47.0, 14.0, 0, side="bottom")       # 100 pF C0G -> ILS GS & VHF COM shunt
    b.place("C34", 47.0, 16.2, 0, side="bottom")       # 1 nF C0G -> VHF NAV/COM shunt
    b.place("C35", 54.6, 11.0, 0, side="bottom")       # 10 nF X7R -> HF / Marker shunt (clear of J2 NPTH pegs @ X=52.20!)
    b.place("C30", 54.6, 13.2, 0, side="bottom")       # CC1 220 pF C0G VHF shunt (between J2 SH slots y=8.68 & 17.32)
    b.place("C31", 54.6, 15.4, 0, side="bottom")       # CC2 220 pF C0G VHF shunt (clear of J2 NPTH pegs @ X=52.20!)

    # ---- Explicit External '+' (Anode) / '-' (Cathode) Silkscreen Polarity Markers for ALL Polarized Diodes & LEDs (#272)
    #      Placed cleanly outside each component courtyard (1.0 mm JLCPCB min text height) so polarity stays visible with parts fitted!
    #      Note: D1 (SMBJ33CA) is bidirectional (no +/- needed).
    b.silk_text("-", 46.05, 2.55, side="bottom", h=1.0)  # D2 SMBJ15A Pad 1 Cathode (- band, USB_VBUS @ 46.05, 5.60)
    b.silk_text("+", 52.80, 5.60, side="bottom", h=1.0)  # D2 SMBJ15A Pad 2 Anode (+, USB_GND @ 50.35, 5.60)
    b.silk_text("+", 10.50, 18.20, side="top", h=1.0)    # D3 Red FLT LED Pad 2 Anode (+, LED_FLT_A @ 12.20, 18.21)
    b.silk_text("-", 10.50, 19.80, side="top", h=1.0)    # D3 Red FLT LED Pad 1 Cathode (-, EFUSE_FLT @ 12.20, 19.79)
    b.silk_text("+", 42.30, 18.40, side="top", h=1.0)    # D4 Grn PG LED Pad 2 Anode (+, LED_PG_A @ 40.60, 18.41)
    b.silk_text("-", 42.30, 20.00, side="top", h=1.0)    # D4 Grn PG LED Pad 1 Cathode (-, GND @ 40.60, 19.99)
    b.silk_text("-", 24.60, 2.70, side="bottom", h=1.0)  # D5 BZT52C6V8 Zener Pad 1 Cathode (- band, FB_MID @ 26.35, 2.70)
    b.silk_text("+", 31.40, 2.70, side="bottom", h=1.0)  # D5 BZT52C6V8 Zener Pad 2 Anode (+, GND @ 29.65, 2.70)

    # =================================================================================================================
    #  Net Classes (JLCPCB 2 oz outer >= 0.18 mm / 7.1 mil track & clearance; CUR-01 IPC-2221B 20 C rise @ 3.75 A)
    # =================================================================================================================
    b.netclass(
        "PWR_IN", track=1.20, clearance=0.18, via=0.60, drill=0.30,
        nets=["+14V_IN", "GND_IN", "VIN_CM", "VIN_IN", "VIN_EFUSE", "VIN_FILT", "VIN_DAMP"],
        current_a=3.0, layers=("F.Cu", "B.Cu"),
    )
    b.netclass(
        "PWR_VBUS", track=1.20, clearance=0.18, via=0.60, drill=0.30,
        nets=["BUCK_SW", "VBUS_SW", "VBUS_PRE", "VBUS_FB", "USB_VBUS", "USB_GND_PRE", "USB_GND"],
        current_a=3.0, layers=("F.Cu", "B.Cu"),
    )
    b.netclass("GND_CL", track=0.25, clearance=0.18, via=0.60, drill=0.30, nets=["GND"])
    b.netclass(
        "FINE_SIG", track=0.18, clearance=0.18, via=0.60, drill=0.30, current_a=0.05,
        nets=[
            "PD_DP", "PD_DM", "USB_DP", "USB_DN",
            "PD_CC1", "PD_CC2", "USB_CC1", "USB_CC2",
            "EFUSE_BGATE", "EFUSE_DRV", "EFUSE_UVLO", "EFUSE_OVP", "EFUSE_ILIM", "EFUSE_DVDT", "EFUSE_PGTH",
            "EFUSE_FLT", "EFUSE_SHDN", "SW_SHDN",
            "BUCK_EN", "BUCK_RT", "BUCK_RBOOT", "BUCK_PG", "BUCK_BST", "BUCK_INTVCC", "BUCK_FB", "FB_MID",
            "VBUS_P_CTRL", "Q2_GATE", "PD_CSP", "PD_VDDD", "PD_VCCD",
        ],
    )

    # ---- Segregated EMI Reference Planes (EMC-01 & EMC-04):
    #      Solid unbroken main GND plane on In1.Cu & B.Cu covers x = 11.2 .. 43.8 mm, with a dedicated 9.6 .. 11.2 mm
    #      tab strictly behind U1's EPAD (y = 10.0 .. 16.0 mm) so all 4 of U1's thermal vias (x = 10.25, 11.35) sink
    #      directly into solid In1.Cu + B.Cu GND copper while staying >= 1.6 mm strictly EAST of L1 input pads (x<=8.0)!
    b.pour(
        "GND", ("In1.Cu", "B.Cu"),
        outline=[
            (11.2, 0.5), (43.8, 0.5), (43.8, 25.5), (11.2, 25.5),
            (11.2, 16.0), (9.6, 16.0), (9.6, 10.0), (11.2, 10.0),
        ],
        priority=1, clearance=0.25, connect="solid",
    )
    # Dedicated quiet USB_GND shield plane directly under D2, VHF/UHF/2.4G shunts, J3 panel header, and J2 USB-C shell!
    b.pour(
        "USB_GND", ("In1.Cu", "B.Cu"),
        outline=[(45.6, 0.5), (57.5, 0.5), (57.5, 25.5), (45.6, 25.5)],
        priority=1, clearance=0.25, connect="solid",
    )
    # Local input entry GND_IN pour under J1/D1-left/L1-input (isolated from main GND & U1 tab by >= 1.2 mm moat!).
    # Extends up to y = 2.0 on x = 0.5..5.6 so D1.2 (GND_IN @ 6.85, 3.6) drops straight to B.Cu without crossing +14V_IN!
    b.pour(
        "GND_IN", ("B.Cu",),
        outline=[(0.5, 4.2), (4.4, 4.2), (4.4, 18.0), (0.5, 18.0)],
        priority=1, clearance=0.20, connect="solid",
    )
    b.stitch("GND_IN", [(1.2, 4.9)], via=0.60, drill=0.30)  # Drops D1.2/C1.2 GND_IN to B.Cu far left of VIN_IN_In2.Cu highway!
    # High-current buried stripline power pours on In2.Cu crossing cleanly UNDER the SH1 steel RF shield walls!
    b.pour(
        "VIN_FILT", ("In2.Cu",),
        outline=[(18.1, 5.4), (31.8, 5.4), (31.8, 20.6), (18.1, 20.6)],
        priority=2, clearance=0.25, connect="solid",
    )
    b.pour(
        "VBUS_SW", ("In2.Cu",),
        outline=[(32.2, 4.0), (42.2, 4.0), (42.2, 22.0), (32.2, 22.0)],
        priority=2, clearance=0.25, connect="solid",
    )

    # =================================================================================================================
    #  Full-Chain Low-mOhm 2 oz Copper Power Pours & >= 0.1257 mm2 Via Arrays (CUR-02: <= 16 C rise @ 3.75 A on ALL 14 legs!)
    #  Every layer crossing uses 4x 0.50/0.85 mm vias (4 * 0.0314 = 0.1257 mm2 > 0.1112 mm2) or 5x 0.40/0.72 mm vias
    #  (5 * 0.0251 = 0.1257 mm2), with >= 0.55 mm drill-to-drill spacing (> 0.50 mm DRC min) and solid pad-to-pad 2 oz pours!
    # =================================================================================================================
    def _rect(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    # Leg 1 (+14V_IN: J1.1 -> C1.1 -> L1.1, F.Cu direct 4.2 mm wide 2 oz slab -> < 2 C, strictly y<=12.4!)
    b.pour("+14V_IN", ("F.Cu",), outline=_rect(2.0, 8.2, 7.8, 12.4), priority=2, clearance=0.18, connect="solid")

    # Leg 14 (GND_IN: L1.2 -> J1.2 F.Cu 3.8 mm bar, plus top D1.2/C1.2/C2.2 F.Cu island -> via (1.2,4.9) -> B.Cu -> J1.2 THT!
    # Zero F.Cu crossing over +14V_IN_F.Cu -> both +14V_IN and GND_IN run straight on 2 oz F.Cu at < 2 C!)
    b.pour("GND_IN", ("F.Cu",), outline=_rect(1.5, 13.4, 7.8, 17.2), priority=2, clearance=0.20, connect="solid")
    b.pour("GND_IN", ("F.Cu",), outline=[
        (3.8, 2.2), (9.55, 2.2), (9.55, 7.55),
        (0.8, 7.55), (0.8, 4.3), (3.8, 4.3),
    ], priority=2, clearance=0.18, connect="solid")

    # Leg 2 (VIN_CM: L1.4 F.Cu -> 4x 0.50mm vias @ (13.8..14.85, 8.7..9.75) -> B.Cu L-pour -> Q1.1..3!)
    b.pour("VIN_CM", ("F.Cu",), outline=_rect(12.3, 8.1, 15.5, 12.3), priority=2, clearance=0.20, connect="solid")
    b.pour("VIN_CM", ("B.Cu",), outline=[
        (13.2, 8.1), (16.7, 8.1), (16.7, 5.9), (15.4, 5.9), (15.4, 2.5),
        (18.0, 2.5), (18.0, 10.3), (13.2, 10.3),
    ], priority=2, clearance=0.20, connect="solid")
    b.stitch("VIN_CM", [(13.80, 8.70), (14.85, 8.70), (13.80, 9.75), (14.85, 9.75)], via=0.85, drill=0.50)

    # Leg 3 (VIN_IN: Q1.5 B.Cu -> direct 1.52 mm 2 oz B.Cu vertical busbar strictly EAST of L1 input moat X >= 8.20 mm!
    # Zero In2.Cu pour, zero vias, zero input-moat capacitance under J1/D1/C1/C2/GND_IN/L1 pins 1-2 -> < 4.5 C @ 3.75 A!)
    b.pour("VIN_IN", ("B.Cu",), outline=[
        (8.20, 6.50), (9.67, 6.50), (9.67, 4.70), (11.50, 4.70), (11.50, 7.10),
        (9.72, 7.10), (9.72, 10.35), (10.22, 10.35), (10.22, 11.40), (8.20, 11.40),
    ], priority=2, clearance=0.18, connect="solid")

    # Leg 4 (VIN_EFUSE: U1.17,18 B.Cu -> 4x 0.50mm vias @ (8.65..9.70, 16.30..17.35) strictly X>=8.225 (zero moat bypass!)
    # -> In2.Cu bridge cleanly bypassing Leg 13 GND vias -> 4x 0.50mm vias @ (15.25..16.30, 16.10..17.15) -> F.Cu L2.1!
    # Leaves a 2.05 mm corridor (X=10.13..12.18) straight under U1.14..16 for BUCK_EN / EFUSE_PGTH / EFUSE_FLT!)
    b.pour("VIN_EFUSE", ("F.Cu",), outline=[
        (15.9, 6.2), (18.6, 6.2), (18.6, 11.1), (17.55, 11.1),
        (17.55, 17.65), (14.7, 17.65), (14.7, 15.10), (15.9, 15.10),
    ], priority=2, clearance=0.18, connect="solid")
    b.pour("VIN_EFUSE", ("B.Cu",), outline=_rect(8.20, 14.75, 10.22, 17.85), priority=2, clearance=0.18, connect="solid")
    b.pour("VIN_EFUSE", ("In2.Cu",), outline=_rect(8.20, 15.65, 17.40, 21.70), priority=2, clearance=0.22, connect="solid")
    b.stitch("VIN_EFUSE", [
        (8.65, 16.30), (9.70, 16.30), (8.65, 17.35), (9.70, 17.35),
        (15.25, 16.10), (16.30, 16.10), (15.25, 17.15), (16.30, 17.15),
    ], via=0.85, drill=0.50)

    # Leg 13 (GND @ L1.3: F.Cu pour + 4x 0.50mm vias right below L1.3 tying straight into In1.Cu + B.Cu GND!)
    b.pour("GND", ("F.Cu",), outline=_rect(12.0, 13.8, 14.4, 17.7), priority=2, clearance=0.20, connect="solid")
    b.stitch("GND", [(12.60, 16.10), (13.65, 16.10), (12.60, 17.15), (13.65, 17.15)], via=0.85, drill=0.50)

    # Leg 5 (VIN_FILT: L2.2 F.Cu -> 4x 0.50mm outside vias -> In2.Cu -> 4x 0.50mm inside vias @ x=30.40 -> U2.12/U2.8!
    # L-pours step cleanly clear of U2.11 PGND2 (X>=29.20, Y>=11.05) and U2.9 PGND1 (X>=29.20, Y<=14.95) by >= 0.25 mm!)
    b.pour("VIN_FILT", ("F.Cu",), outline=_rect(18.0, 9.75, 20.6, 16.0), priority=2, clearance=0.18, connect="solid")
    b.pour("VIN_FILT", ("F.Cu",), outline=[
        (27.80, 6.20), (31.00, 6.20), (31.00, 10.65),
        (28.95, 10.65), (28.95, 11.95), (27.80, 11.95),
    ], priority=2, clearance=0.18, connect="solid")
    b.pour("VIN_FILT", ("F.Cu",), outline=[
        (27.80, 14.05), (28.95, 14.05), (28.95, 15.35),
        (31.00, 15.35), (31.00, 19.80), (27.80, 19.80),
    ], priority=2, clearance=0.18, connect="solid")
    b.stitch("VIN_FILT", [
        (19.00, 10.25), (20.05, 10.25), (18.55, 15.25), (19.60, 15.25),  # 4x 0.50mm outside SH1 (clear of C41 & C39!)
        (30.40, 7.60),  (30.40, 8.65),  (30.40, 17.35), (30.40, 18.40),  # 4x 0.50mm inside SH1 (100% clear of R20/R13/C15!)
    ], via=0.85, drill=0.50)

    # U2 HotRod PGND2 / PGND1 direct F.Cu thermal & RF return islands (strictly 0.30+ mm clear of VIN_FILT, BUCK_SW & L3.1!)
    b.pour("GND", ("F.Cu",), outline=_rect(29.20, 11.00, 30.85, 11.95), priority=2, clearance=0.18, connect="solid")
    b.pour("GND", ("F.Cu",), outline=_rect(29.20, 14.05, 30.85, 15.00), priority=2, clearance=0.18, connect="solid")

    # Leg 6 (BUCK_SW: U2.10 SW bar -> L3.1, F.Cu direct 1.50 mm wide 2 oz, 0.30 mm clear of U2.9/11 PGND!)
    b.pour("BUCK_SW", ("F.Cu",), outline=_rect(29.20, 12.25, 32.50, 13.75), priority=2, clearance=0.18, connect="solid")

    # Leg 7 (VBUS_SW: L3.2 F.Cu -> 4x 0.50mm vias @ (35.65..36.70, 13.7..14.75) -> B.Cu L-pour -> Q2.1..3!)
    b.pour("VBUS_SW", ("F.Cu",), outline=_rect(33.5, 11.3, 37.25, 15.4), priority=2, clearance=0.18, connect="solid")
    b.pour("VBUS_SW", ("B.Cu",), outline=[
        (31.5, 9.3), (33.1, 9.3), (33.1, 13.2), (37.25, 13.2), (37.25, 15.4), (31.5, 15.4),
    ], priority=2, clearance=0.18, connect="solid")
    b.stitch("VBUS_SW", [(35.65, 13.70), (36.70, 13.70), (35.65, 14.75), (36.70, 14.75)], via=0.85, drill=0.50)

    # Leg 8 (VBUS_PRE: Q2.5 B.Cu -> 5x 0.40/0.72mm vias @ x=39.05 outside SH1 -> FB1.1 F.Cu! Widened to 39.58 -> <= 13 C!)
    b.pour("VBUS_PRE", ("B.Cu",), outline=_rect(34.6, 8.0, 39.58, 12.90), priority=2, clearance=0.18, connect="solid")
    b.pour("VBUS_PRE", ("F.Cu",), outline=[
        (38.68, 8.20), (39.58, 8.20), (39.58, 12.70), (41.55, 12.70), (41.55, 14.30), (38.68, 14.30),
    ], priority=2, clearance=0.18, connect="solid")
    b.stitch("VBUS_PRE", [
        (39.05, 8.60), (39.05, 9.55), (39.05, 10.50), (39.05, 11.45), (39.05, 12.40),
    ], via=0.72, drill=0.40)

    # Leg 9 (VBUS_FB: FB1.2 -> L4.2, F.Cu direct straight 1.8 mm 2 oz bar -> < 3 C!)
    b.pour("VBUS_FB", ("F.Cu",), outline=_rect(39.75, 5.0, 41.55, 11.3), priority=2, clearance=0.18, connect="solid")

    # Leg 12 (USB_GND_PRE: L4.1 F.Cu -> 4x 0.50mm vias @ (37.75..38.80, 2.2..3.25) -> R15.1 B.Cu — 2 mm total loop!)
    b.pour("USB_GND_PRE", ("F.Cu",), outline=_rect(37.2, 1.7, 41.8, 3.8), priority=2, clearance=0.18, connect="solid")
    b.pour("USB_GND_PRE", ("B.Cu",), outline=_rect(37.2, 1.7, 39.6, 5.1), priority=2, clearance=0.18, connect="solid")
    b.stitch("USB_GND_PRE", [(37.75, 2.20), (38.80, 2.20), (37.75, 3.25), (38.80, 3.25)], via=0.85, drill=0.50)

    # Leg 11 (USB_GND @ L4.4 + ALL 4x J2.SH THT shield slots + A1/A12/B1/B12 + 4x 0.50mm vias between J2.SH slots -> <= 10 C!)
    b.pour("USB_GND", ("F.Cu",), outline=_rect(46.0, 1.2, 51.0, 3.4), priority=2, clearance=0.18, connect="solid")
    b.pour("USB_GND", ("F.Cu",), outline=_rect(49.8, 7.6, 57.3, 10.02), priority=2, clearance=0.18, connect="solid")
    b.pour("USB_GND", ("F.Cu",), outline=_rect(49.8, 15.98, 57.3, 18.4), priority=2, clearance=0.18, connect="solid")
    b.stitch("USB_GND", [
        (49.40, 1.70), (50.45, 1.70), (49.40, 2.75), (50.45, 2.75),  # 4x 0.50mm right beside L4.4!
        (53.90, 8.15), (53.90, 9.20), (53.90, 16.80), (53.90, 17.85),  # 4x 0.50mm cleanly between rear/front J2.SH slots!
    ], via=0.85, drill=0.50)

    # Leg 10 (USB_VBUS: L4.3 -> C36.1 -> straight F.Cu 2.0 mm bus + twin 0.60 mm fingers onto ALL 4 J2 VBUS pads A9/B4 & A4/B9!)
    b.pour("USB_VBUS", ("F.Cu",), outline=[
        (45.8, 4.8), (51.3, 4.8), (51.3, 6.8), (48.4, 6.8),
        (48.4, 10.25), (51.48, 10.25), (51.48, 10.85), (48.4, 10.85),
        (48.4, 15.15), (51.48, 15.15), (51.48, 15.75), (46.4, 15.75),
        (46.4, 6.8), (45.8, 6.8),
    ], priority=2, clearance=0.18, connect="solid")

    # ---- Stitched <= 2.5 mm GND Via Fence (EMC-02 & #56 lambda/20 up to 5.8 GHz!) + DRC-clean Thermal Vias!
    fence_pts: list[tuple[float, float]] = []
    # Top and bottom perimeter stitching along main GND plane (x = 12.5 .. 42.5 mm, 2.5 mm pitch!)
    x = 12.5
    while x <= 42.5:
        if not (37.0 <= x <= 43.0):                # Clear of USB_GND_PRE/L4 top edge
            fence_pts.append((round(x, 2), 1.3))
        if not (12.0 <= x <= 20.5 or 30.5 <= x <= 41.5):  # Stay clear of R7/C9/FB4 and C26/R18/R15 bottom parts
            fence_pts.append((round(x, 2), 24.7))
        x += 2.5
    # Right side of SH1 shield wall via fence (clear of USB_GND_PRE, VBUS_PRE, FB1/D4/R18 & B.Cu U3!)
    for y in (19.6, 24.4):
        fence_pts.append((38.6, y))
    # DRC-clean 2x2 arrays of 0.30 mm thermal vias under U1 & U3 EPADs, plus 3x HotRod GND return/thermal vias on U2!
    for _cx, _cy in ((10.8, 13.0), (41.2, 16.0)):
        for _dx in (-0.55, 0.55):
            for _dy in (-0.55, 0.55):
                fence_pts.append((round(_cx + _dx, 2), round(_cy + _dy, 2)))
    fence_pts.extend([(26.90, 13.00), (30.45, 11.45), (30.45, 14.55)])  # U2 AGND + PGND2 + PGND1 HotRod vias!
    b.stitch("GND", fence_pts, via=0.60, drill=0.30)

    # USB_GND <= 2.5 mm perimeter stitching tying In1.Cu <-> B.Cu shield island (4x 0.50 mm vias @ 49.4..50.45 cover top!)
    usb_fence = [
        (46.5, 1.3), (52.0, 1.3),
        (56.6, 6.2), (56.6, 19.8),
    ]
    b.stitch("USB_GND", usb_fence, via=0.60, drill=0.30)

    return b


def _stage_table(out: str) -> None:
    """Copy aircraft_usb_charger.stages.json into <out>/kicad/ so pipeline Step 11 renders clean stage boxes."""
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
