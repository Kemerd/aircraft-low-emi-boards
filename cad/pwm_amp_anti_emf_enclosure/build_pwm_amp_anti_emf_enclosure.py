#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 build_pwm_amp_anti_emf_enclosure.py - Parametric CadQuery Half-Height Rev B Enclosure for the Avionics Anti-EMF
                                       Bidirectional PWM Motor Amplifier (`pwm_amp_anti_emf` Rev B, 150.0 x 70.0 mm,
                                       6/6 bolted #6-32 studs, 90-deg folded F3/F4 PTCs over Kapton-taped SH1).

 Architecture & User / Fleet Directives (#98, #100, #123, #129, #137, #141, #217, #226):
   - Primary Filament   : Polymaker Fiberon PA612-CF15 (1.03 g/cm3, HDT 114/175 C, 138 MPa flex, static-dissipative).
                          4-5 solid walls (1.6-2.0 mm) + 25-35% Gyroid infill in thick base/ears, zero supports!
   - Half-Height 28 mm  : Slashes total box height -37.5% (44.8 -> 28.0 mm!) by matching Board #5 Rev B's 90-deg
                          folded F3/F4 RKEF500 PTCs hovering ~1.65 mm above Kapton-taped SH1 (max board Z = 11.2 mm)
                          AND unifies lid screws back to fleet-standard #6-32 x 1 in (same SKU as 10 A, 40 A & 6-Ch!).
   - Zero Rigid Clamp   : Explicitly models the 0.10 mm amber Kapton dielectric strip on SH1, 90-deg folded F3/F4
                          wafers w/ bent leads, and a 3.5 mm ultra-soft <=20 Shore 00 open-cell silicone foam lid
                          bumper (Rogers BISCO HT-870) adhered to a solid inner-roof patch — ZERO rigid PTC clamping!
   - 6/6 Bolted #6-32   : 6 individual open-top #6-32 barrier-strip cells (4 on -X: J4 PWR+, J5 PWR-, J2 SIG1, J6
                          SIG2 w/ 2.2 mm dielectric fins; 2 on +X: J1 OUT1, J3 OUT2 w/ 3.0 mm fin) — straight-down
                          Phillips #2 access on ALL 6 studs WITH LID ON! Eliminates Phillips #1/slotted completely!
   - Zero Allen Keys    : Phillips #2 + 11/32 in nut driver ONLY! Zero CNC, zero heatsink, zero brass inserts!
   - Engraved Roof Map  : Crisp 0.40 mm (2-layer) globally unified planar MIL-STD vector legends on 2.4 mm roof
                          (2.00 mm solid floor underneath -> 0 thin wall rays, paint-pen fillable!).

 Interpreter: CadQuery venv Python (L:\\Tools\\cqv\\Scripts\\python.exe).
=======================================================================================================================
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

# Enforce UTF-8 output streams on Windows consoles to prevent cp1252 crashes
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = Path(__file__).resolve().parent
CAD_ROOT = HERE.parent
PROJECT_ROOT = CAD_ROOT.parent

# Resolve Nihil's CAD helper templates and SAE fastener catalog paths dynamically
_NIHIL_CAD_TEMPLATES = Path(r"C:\Users\Donny\AppData\Roaming\Nihil\skills\hardware-in-the-loop\templates\cad")
_NIHIL_PIPELINE_CAD = Path(r"L:\Dev\nihil\pipeline\cad")
_NIHIL_FASTENER_TABLE = Path(r"L:\Dev\nihil\pipeline\pcb\library\threads\fastener_systems.json")

for _p in (CAD_ROOT, _NIHIL_CAD_TEMPLATES, _NIHIL_PIPELINE_CAD):
    if _p.is_dir() and str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

if not os.environ.get("NIHIL_FASTENER_TABLE") and _NIHIL_FASTENER_TABLE.is_file():
    os.environ["NIHIL_FASTENER_TABLE"] = str(_NIHIL_FASTENER_TABLE)

import cadquery as cq  # noqa: E402
import cad_export as cx  # noqa: E402
import cad_fillets as cf  # noqa: E402
import fastening  # noqa: E402

# ---------------------------------------------------------------------------------------------------------------------
#  Assembly Metadata, Physical Material Densities & High-Contrast Visual Palette
# ---------------------------------------------------------------------------------------------------------------------
STEM = "pwm_amp_anti_emf_enclosure"
PRIMARY_MATERIAL = "PA612-CF15"

FRAME = (
    "X left-to-right (-X = 4x #6-32 studs J4 PWR+/J5 PWR-/J2 SIG1/J6 SIG2, +X = 2x #6-32 Motor OUT1/OUT2 J1/J3), "
    "Y front-to-back (+Y = H1 CHASSIS_RF copper lug exit), Z up (Z = 0 aircraft shelf plane; captive #8-32 studs "
    "project below Z = 0), mm"
)

ASSEMBLY = {
    "title": "Avionics Anti-EMF PWM Motor Amp Enclosure Rev B (Half-Height 28 mm PA612-CF15 + 6/6 #6-32 Studs)",
    "summary": (
        "Half-height (-37.5%, 44.8 -> 28.0 mm!) zero-CNC, zero-insert, zero-Allen-key Polymaker PA612-CF15 "
        "(HDT 114/175 C) vented housing for Board #5 pwm_amp_anti_emf Rev B (150x70 mm, 6/6 bolted #6-32 Keystone "
        "8191 studs, 90-deg folded F3/F4 RKEF500 PTCs hovering ~1.65 mm above Kapton-taped SH1 -> 11.2 mm max Z!). "
        "Models Kapton dielectric film on SH1, 90-deg folded F3/F4 wafers + bent leads, and a 3.5 mm ultra-soft "
        "<=20 Shore 00 silicone foam anti-vibration lid bumper on a solid inner-roof pad (ZERO rigid PTC clamping!). "
        "Features 6 isolated open-top #6-32 barrier cells (Phillips #2 access w/ lid ON), H1 +Y copper RF lug notch, "
        "0.40 mm engraved roof legends, +/-X lacing lips, fleet-unified 4x #6-32x1 lid screws, and 4x captive #8-32 ears."
    ),
    "system": "pwm_amp_anti_emf",
    "contains": [],
    "build_base": "base_tray",
    "history": [
        "cad/pwm_amp_anti_emf_enclosure/",
        "cad/fastening.py",
        "cad/filaments/filament_catalog.json",
        "cad/filaments/print_choice.json",
    ],
}

# Realistic engineering material densities (g/cm3) for live mass & CG reporting
DENSITY_G_CM3 = {
    "PA612-CF15": 1.03,
    "FR4": 2.15,
    "A2": 7.93,
    "brass": 8.49,
    "copper": 6.40,
    "copper_solid": 8.96,
    "nickel-silver": 8.70,
    "steel": 3.40,
    "ptc_poly": 1.95,
    "kapton": 1.42,
    "silicone_foam": 0.32,  # Rogers BISCO HT-870 soft open-cell silicone sponge (<=20 Shore 00)
}

COLORS = {
    "base_tray": (0.14, 0.15, 0.18),
    "vented_lid": (0.21, 0.23, 0.27),
    "pcb": (0.09, 0.34, 0.16),
    "shield": (0.74, 0.76, 0.80),
    "kapton": (0.86, 0.52, 0.08),
    "silicone_foam": (0.76, 0.72, 0.66),
    "brass": (0.86, 0.69, 0.24),
    "copper_lug": (0.88, 0.46, 0.22),
    "choke": (0.18, 0.34, 0.56),
    "inductor": (0.24, 0.25, 0.28),
    "cap": (0.76, 0.78, 0.82),
    "ptc": (0.88, 0.64, 0.14),
    "stainless": (0.78, 0.80, 0.84),
    "nyloc": (0.20, 0.44, 0.82),
}

# Unified Fleet US SAE Imperial hardware lengths (mm) — Phillips #2 + 11/32 in ONLY!
PCB_SCREW_LEN_MM = 9.525      # #6-32 x 3/8 in Phillips #2 pan into integral base_tray bosses
LID_SCREW_LEN_MM = 25.40      # #6-32 x 1 in Phillips #2 pan self-tap (UNIFIED WITH 10 A, 40 A & 6-Ch! 3.94x D bite!)
MOUNT_STUD_LEN_MM = 19.05     # #8-32 x 3/4 in hex-head captive airframe stud (same SKU as 10 A & 6-Ch!)
TERM_SCREW_LEN_MM = 6.35      # #6-32 x 1/4 in Phillips #2 binding/pan screw on ALL 6 Keystone 8191 studs
AIRFRAME_PANEL_NOM_MM = 3.00


# ---------------------------------------------------------------------------------------------------------------------
#  Interface Loader & Parametric Dimension Solver
# ---------------------------------------------------------------------------------------------------------------------
def load_pcb_interface(path: Path) -> dict:
    """Read and defensively validate locked pwm_amp_anti_emf Rev B PCB coordinates."""
    if not path.is_file():
        raise FileNotFoundError(f"Missing pcb_interface.json at {path}")
    spec = json.loads(path.read_text(encoding="utf-8"))
    for key in ("board", "mounting_holes_mm", "shield_can", "terminals_studs", "folded_ptcs", "component_envelope"):
        if key not in spec:
            raise ValueError(f"pcb_interface.json missing required key: {key!r}")
    if len(spec["mounting_holes_mm"]) != 4:
        raise ValueError(f"Expected 4 CHASSIS_RF mounting holes (H1..H4), got {len(spec['mounting_holes_mm'])}")
    if len(spec["terminals_studs"]) != 6:
        raise ValueError(f"Expected 6 Keystone 8191 #6-32 studs (Rev B), got {len(spec['terminals_studs'])}")
    if len(spec["folded_ptcs"]) != 2:
        raise ValueError(f"Expected 2 folded RKEF500 PTCs (F3/F4), got {len(spec['folded_ptcs'])}")
    return spec


def compute_params(spec: dict, fx) -> dict:
    """Derive every Rev B half-height enclosure, 6-cell barrier, silicone bumper & fastener coordinate parametrically."""
    bw = float(spec["board"]["width_x_mm"])      # 150.0 mm
    bh = float(spec["board"]["height_y_mm"])     # 70.0 mm (Rev B +6 mm for 4x #6-32 -X studs!)
    bt = float(spec["board"]["thickness_z_mm"])  # 1.6 mm

    # Half-height Z-stack datum (Z = 0 aircraft shelf plane -> 28.0 mm total vs 44.8 mm Rev A!):
    z_base_bot = 0.0
    z_floor_top = 2.6                            # 2.60 mm solid PA612-CF15 insulating floor
    z_pcb_bot = 9.0                              # 6.40 mm plenum (4.40 mm under 2.0 mm THT pins & 5.30 mm under SMD!)
    z_pcb_top = round(z_pcb_bot + bt, 2)         # 10.60 mm
    z_split = 16.4                               # 5.40 mm BELOW 21.80 mm Keystone 8191 ring-lug seating plane!
    z_lid_inner = 25.6                           # 4.80 mm above C1 (20.80) & 4.10 mm rigid clear above 10.9 mm max PTC!
    roof_t = 2.4                                 # 2.40 mm roof -> 2.00 mm solid floor below 0.40 mm engraved text!
    z_top = round(z_lid_inner + roof_t, 2)       # 28.00 mm (2.91 mm safe recess above #6-32 terminal screw heads!)
    engrave_depth = 0.40

    # Recessed ultra-soft <=20 Shore 00 silicone sponge anti-vibration bumper adhered to solid inner ceiling patch
    bumper_t = 3.50                              # 3.50 mm (~1/8 in) BISCO HT-870 sponge (Z = 22.08..25.58 mm)
    bumper_x0, bumper_x1 = 1.0, 26.8             # Directly spans folded F3/F4 wafers (X = [+1.0..+26.8])
    bumper_y_half = 25.5                         # Spans both F3 (+1.45..+25.55) & F4 (-25.55..-1.45)

    # Core XY envelope (1.0 mm PCB slip -> 2.0 mm > 1.10 mm PA612-CF15 0.6% shrinkage req!)
    wall_t = 2.0
    pcb_clr = 1.0
    cav_w = round(bw + 2.0 * pcb_clr, 2)         # 152.0 mm (X = +/-76.0)
    cav_h = round(bh + 2.0 * pcb_clr, 2)         # 72.0 mm (Y = +/-36.0)
    out_w = round(cav_w + 2.0 * wall_t, 2)       # 156.0 mm (X = +/-78.0)
    out_h = round(cav_h + 2.0 * wall_t, 2)       # 76.0 mm (Y = +/-38.0)

    # 4x corner #6-32 x 1 in self-tap lid pilasters flush with Y = +/-38.0, clear of all 6 studs & H1 RF lug!
    lid_boss_r = 4.5                             # 9.0 mm OD > 7.71 mm required 2.2D min!
    lid_boss_x = out_w / 2.0 + 2.2               # 80.2 mm (overall corner length = 169.4 mm)
    lid_boss_y = out_h / 2.0 - 4.5               # 33.5 mm (spans |Y| = 29.0..38.0 -> 5.3 mm clear of -X bays!)

    # 4x captive #8-32 x 3/4 in hex-stud mounting ears on +/-Y flanks (13.0 mm clear of H1 +Y RF lug at X = -69.5!)
    ear_x = 46.0                                 # 92.0 mm X pitch
    ear_y = 46.0                                 # 92.0 mm Y pitch (11/32 in socket R=6.5 -> 39.5 > 38.0 mm!)
    ear_w = 14.0                                 # Spans X = +/-39.0 .. +/-53.0 mm
    ear_y_outer = 53.0                           # Overall Y width = 106.0 mm (7.0 mm meat beyond stud center)
    ear_h = 5.6                                  # 2.60 mm solid floor + 3.00 mm captive 11/32 in hex pocket
    hex_8_32_af = 8.95
    hex_8_32_depth = 3.00

    # Integrated +/-X per-stud strain-relief cable-lacing lips along base_tray bottom (Z = 0..4.5 mm, 0 overhang!)
    ledge_x_out = out_w / 2.0 + 6.5              # 84.5 mm (flush with corner pilasters 84.7 mm!)
    ledge_h = 4.5
    ledge_y_span = 23.5                          # 5.5 mm clear of lid pilasters (Y = +/-29.0)

    # Internal 36-deg alignment guide rails on vented_lid along +/-Y walls (0.60 mm slip -> 1.20 > 1.11 mm req!)
    lip_radial_clr = 0.60
    lip_wall_t = 2.20
    lip_drop = 2.00

    # 6 isolated open-top #6-32 barrier-strip cells:
    #   -X (J4 PWR+, J5 PWR-, J2 SIG1, J6 SIG2 at 12.40 mm pitch -> 4 symmetric 10.20 mm cells, 2.20 mm fins!)
    #   +X (J1 OUT1, J3 OUT2 at 28.00 mm pitch -> 2 symmetric 20.50 mm cells, 3.00 mm central fin!)
    bay_x_in = 61.5                              # 16.5 mm deep bays (3.56 mm clear of studs & >= 2.35 mm clear of L1/L6!)
    bay_in_y_half = 23.7                         # Spans Y = [-23.7 .. +23.7] -> 4x 10.20 mm cells centered on +/-18.6, +/-6.2
    in_fin_t = 2.2                               # 2.20 mm dielectric barrier fins at Y = +12.4, 0.0, -12.4 mm
    bay_out_y_half = 22.0                        # Spans Y = [-22.0 .. +22.0] -> 2x 20.50 mm cells centered on +/-14.0
    out_fin_t = 3.0                              # 3.00 mm central dielectric barrier separating J1 (OUT1) & J3 (OUT2)

    s6_row = fx.size("#6-32")
    s8_row = fx.size("#8-32")

    return {
        "bw": bw, "bh": bh, "bt": bt,
        "z_base_bot": z_base_bot, "z_floor_top": z_floor_top,
        "z_pcb_bot": z_pcb_bot, "z_pcb_top": z_pcb_top,
        "z_split": z_split, "z_lid_inner": z_lid_inner, "roof_t": roof_t, "z_top": z_top,
        "engrave_depth": engrave_depth,
        "bumper_t": bumper_t, "bumper_x0": bumper_x0, "bumper_x1": bumper_x1, "bumper_y_half": bumper_y_half,
        "wall_t": wall_t, "pcb_clr": pcb_clr,
        "cav_w": cav_w, "cav_h": cav_h, "out_w": out_w, "out_h": out_h,
        "lid_boss_r": lid_boss_r, "lid_boss_x": lid_boss_x, "lid_boss_y": lid_boss_y,
        "ear_x": ear_x, "ear_y": ear_y, "ear_w": ear_w, "ear_y_outer": ear_y_outer, "ear_h": ear_h,
        "hex_8_32_af": hex_8_32_af, "hex_8_32_depth": hex_8_32_depth,
        "ledge_x_out": ledge_x_out, "ledge_h": ledge_h, "ledge_y_span": ledge_y_span,
        "lip_radial_clr": lip_radial_clr, "lip_wall_t": lip_wall_t, "lip_drop": lip_drop,
        "bay_x_in": bay_x_in, "bay_in_y_half": bay_in_y_half, "in_fin_t": in_fin_t,
        "bay_out_y_half": bay_out_y_half, "out_fin_t": out_fin_t,
        "s6_row": s6_row, "s8_row": s8_row,
    }


# ---------------------------------------------------------------------------------------------------------------------
#  Primitive B-Rep Helpers & Globally Unified Shapely MIL-STD Planar Vector Engraving
# ---------------------------------------------------------------------------------------------------------------------
def box_at(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> cq.Workplane:
    """Create an axis-aligned solid box spanning [x0..x1] x [y0..y1] x [z0..z1]."""
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    if dx <= 0 or dy <= 0 or dz <= 0:
        raise ValueError(f"Degenerate box dimensions: dx={dx}, dy={dy}, dz={dz}")
    return cq.Workplane("XY").workplane(offset=z0).center((x0 + x1) / 2.0, (y0 + y1) / 2.0).box(dx, dy, dz, centered=(True, True, False))


def cylinder_z(cx: float, cy: float, z0: float, z1: float, diameter: float) -> cq.Workplane:
    """Create a vertical cylinder along Z from z0 to z1 centered at (cx, cy)."""
    return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(diameter / 2.0).extrude(z1 - z0)


def hex_prism_z(cx: float, cy: float, z0: float, z1: float, across_flats: float) -> cq.Workplane:
    """Create a vertical hexagonal prism along Z defined by its across-flats wrench dimension."""
    circum_d = (2.0 * across_flats) / math.sqrt(3.0)
    return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).polygon(6, circum_d).extrude(z1 - z0)


def make_diamond_louver_y(cx: float, y0: float, y1: float, cz: float, width: float, height: float) -> cq.Workplane:
    """Create a 40-deg pointed diamond cooling louver through a Y-normal wall (0.00 mm2 overhang!)."""
    pts = [(cx, cz + height / 2.0), (cx + width / 2.0, cz), (cx, cz - height / 2.0), (cx - width / 2.0, cz)]
    return cq.Workplane("XZ").workplane(offset=y0).polyline(pts).close().extrude(y1 - y0)


_GLYPHS: dict[str, list[tuple[float, float, float, float]]] = {
    "0": [(0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0), (0, 0.2, 1, 0.8)],
    "1": [(0.5, 0, 0.5, 1), (0.2, 0.8, 0.5, 1), (0.15, 0, 0.85, 0)],
    "2": [(0, 1, 1, 1), (1, 1, 1, 0.5), (1, 0.5, 0, 0.5), (0, 0.5, 0, 0), (0, 0, 1, 0)],
    "3": [(0, 1, 1, 1), (1, 1, 1, 0), (1, 0, 0, 0), (0.2, 0.5, 1, 0.5)],
    "4": [(0, 1, 0, 0.5), (0, 0.5, 1, 0.5), (1, 1, 1, 0)],
    "5": [(1, 1, 0, 1), (0, 1, 0, 0.5), (0, 0.5, 1, 0.5), (1, 0.5, 1, 0), (1, 0, 0, 0)],
    "6": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 1, 0.5), (1, 0.5, 0, 0.5)],
    "7": [(0, 1, 1, 1), (1, 1, 0.35, 0)],
    "8": [(0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0), (0, 0.5, 1, 0.5)],
    "9": [(1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0.5), (0, 0.5, 1, 0.5), (0, 0, 1, 0)],
    "A": [(0, 0, 0.5, 1), (0.5, 1, 1, 0), (0.2, 0.38, 0.8, 0.38)],
    "B": [(0, 0, 0, 1), (0, 1, 0.8, 1), (0.8, 1, 1, 0.75), (1, 0.75, 0.8, 0.5), (0, 0.5, 0.85, 0.5), (0.85, 0.5, 1, 0.25), (1, 0.25, 0.8, 0), (0.8, 0, 0, 0)],
    "C": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)],
    "D": [(0, 0, 0, 1), (0, 1, 0.7, 1), (0.7, 1, 1, 0.7), (1, 0.7, 1, 0.3), (1, 0.3, 0.7, 0), (0.7, 0, 0, 0)],
    "E": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0.5, 0.8, 0.5)],
    "F": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0.5, 0.8, 0.5)],
    "G": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 1, 0.48), (1, 0.48, 0.5, 0.48)],
    "H": [(0, 0, 0, 1), (1, 0, 1, 1), (0, 0.5, 1, 0.5)],
    "I": [(0.5, 0, 0.5, 1), (0.15, 1, 0.85, 1), (0.15, 0, 0.85, 0)],
    "M": [(0, 0, 0, 1), (0, 1, 0.5, 0.45), (0.5, 0.45, 1, 1), (1, 1, 1, 0)],
    "N": [(0, 0, 0, 1), (0, 1, 1, 0), (1, 0, 1, 1)],
    "O": [(0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0)],
    "P": [(0, 0, 0, 1), (0, 1, 1, 1), (1, 1, 1, 0.5), (1, 0.5, 0, 0.5)],
    "R": [(0, 0, 0, 1), (0, 1, 1, 1), (1, 1, 1, 0.5), (1, 0.5, 0, 0.5), (0.45, 0.5, 1, 0)],
    "S": [(1, 1, 0, 1), (0, 1, 0, 0.5), (0, 0.5, 1, 0.5), (1, 0.5, 1, 0), (1, 0, 0, 0)],
    "T": [(0, 1, 1, 1), (0.5, 1, 0.5, 0)],
    "U": [(0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 1, 1)],
    "V": [(0, 1, 0.5, 0), (0.5, 0, 1, 1)],
    "W": [(0, 1, 0.2, 0), (0.2, 0, 0.5, 0.55), (0.5, 0.55, 0.8, 0), (0.8, 0, 1, 1)],
    "+": [(0.1, 0.5, 0.9, 0.5), (0.5, 0.1, 0.5, 0.9)],
    "-": [(0.1, 0.5, 0.9, 0.5)],
    "/": [(0.15, 0, 0.85, 1)],
    " ": [],
}


def make_legends_solids(
    legends: list[tuple[str, float, float, float]], z_top: float, depth: float, stroke_w: float = 0.68
) -> list:
    """
    Build strictly disjoint planar engraving cutter solids across ALL roof legends via one global 2D
    Shapely unary_union. Prevents any self-intersecting solids inside the OCCT Compound boolean.
    """
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    hw = stroke_w / 2.0
    z0, z1 = z_top - depth, z_top + 0.20
    all_polys = []

    for text, cx, cy, char_h in legends:
        # 0.34*H inter-glyph gap keeps adjacent diagonal letters cleanly crisp & visually distinct
        char_w = char_h * 0.60
        gap = char_h * 0.34
        pitch = char_w + gap
        total_w = len(text) * pitch - gap
        x_start = cx - total_w / 2.0
        y_start = cy - char_h / 2.0

        for idx, ch in enumerate(text.upper()):
            segs = _GLYPHS.get(ch)
            if not segs:
                continue
            gx = x_start + idx * pitch
            for x0n, y0n, x1n, y1n in segs:
                ax, ay = gx + x0n * char_w, y_start + y0n * char_h
                bx, by = gx + x1n * char_w, y_start + y1n * char_h
                dx, dy = bx - ax, by - ay
                seg_len = math.hypot(dx, dy)
                if seg_len < 1e-4:
                    continue
                ux, uy = dx / seg_len, dy / seg_len
                nx, ny = -uy * hw, ux * hw
                all_polys.append(Polygon([
                    (ax - ux * hw + nx, ay - uy * hw + ny),
                    (bx + ux * hw + nx, by + uy * hw + ny),
                    (bx + ux * hw - nx, by + uy * hw - ny),
                    (ax - ux * hw - nx, ay - uy * hw - ny),
                ]))

    if not all_polys:
        return []

    merged = unary_union(all_polys)
    geoms = list(merged.geoms) if hasattr(merged, "geoms") else [merged]
    solids = []
    for poly in geoms:
        ext_pts = [cq.Vector(float(px), float(py), z0) for px, py in list(poly.exterior.coords)[:-1]]
        ext_wire = cq.Wire.makePolygon(ext_pts, close=True)
        hole_wires = [
            cq.Wire.makePolygon([cq.Vector(float(px), float(py), z0) for px, py in list(ring.coords)[:-1]], close=True)
            for ring in poly.interiors
        ]
        face = cq.Face.makeFromWires(ext_wire, hole_wires)
        solids.append(cq.Solid.extrudeLinear(face, cq.Vector(0.0, 0.0, z1 - z0)))
    return solids


def make_pan_screw_solid(
    cx: float, cy: float, z_under_head: float, shank_d: float, shank_len: float,
    head_d: float, head_h: float, lower_d: float | None = None, upper_len: float = 0.0
) -> cq.Workplane:
    """Build an ASME B18.6.3 Phillips pan-head screw with optional stepped minor diameter for zero visual clashes."""
    head = cylinder_z(cx, cy, z_under_head, z_under_head + head_h, head_d)
    sw = max(0.75, head_d * 0.14)
    sl = head_d * 0.56
    recess_z0 = z_under_head + head_h * 0.45
    head = head.cut(box_at(cx - sl / 2.0, cx + sl / 2.0, cy - sw / 2.0, cy + sw / 2.0, recess_z0, z_under_head + head_h + 0.1))
    head = head.cut(box_at(cx - sw / 2.0, cx + sw / 2.0, cy - sl / 2.0, cy + sl / 2.0, recess_z0, z_under_head + head_h + 0.1))
    if lower_d is not None and 0.0 < upper_len < shank_len:
        s_up = cylinder_z(cx, cy, z_under_head - upper_len, z_under_head, shank_d)
        s_lo = cylinder_z(cx, cy, z_under_head - shank_len, z_under_head - upper_len + 0.05, lower_d)
        shank = s_up.union(s_lo)
    else:
        shank = cylinder_z(cx, cy, z_under_head - shank_len, z_under_head, shank_d)
    return head.union(shank)


def make_hex_bolt_solid(cx: float, cy: float, z_under_head: float, shank_d: float, shank_len: float, af: float, head_h: float) -> cq.Workplane:
    """Build a downward-pointing SAE hex-head mounting stud seated inside a captive base_tray hex pocket."""
    return hex_prism_z(cx, cy, z_under_head, z_under_head + head_h, af).union(cylinder_z(cx, cy, z_under_head - shank_len, z_under_head, shank_d))


def make_washer_solid(cx: float, cy: float, z0: float, od: float, id_: float, thickness: float) -> cq.Workplane:
    """Build an ANSI B18.22.1 flat washer ring from z0 to z0 + thickness."""
    return cylinder_z(cx, cy, z0, z0 + thickness, od).cut(cylinder_z(cx, cy, z0 - 0.1, z0 + thickness + 0.1, id_))


def make_nyloc_solid(cx: float, cy: float, z_seat: float, af: float, height: float, bore_d: float) -> cq.Workplane:
    """Build an ASME B18.16.6 Nyloc locknut seating upward against z_seat (collar downward)."""
    hex_h = height * 0.72
    body = hex_prism_z(cx, cy, z_seat - hex_h, z_seat, af)
    collar = cylinder_z(cx, cy, z_seat - height, z_seat - hex_h + 0.2, af * 0.90)
    bore = cylinder_z(cx, cy, z_seat - height - 0.2, z_seat + 0.2, bore_d)
    return body.union(collar).cut(bore)


# ---------------------------------------------------------------------------------------------------------------------
#  Part 1: Base Tray (`base_tray`) — Printed +Z Up, 0.00 mm2 Overhang
# ---------------------------------------------------------------------------------------------------------------------
def build_base_tray(spec: dict, p: dict, fx) -> tuple[cq.Workplane, dict, float]:
    """
    Construct the PA612-CF15 base tray (Z = 0.0 .. 16.4 mm) featuring:
      - 2.60 mm solid floor + 6.40 mm under-board plenum clearing bottom SOT-23/0603 & 2.0 mm THT pins.
      - 4x integral PA612-CF15 #6-32 PCB standoff bosses at H1..H4 + H1 (+Y) copper CHASSIS_RF lug exit notch.
      - 4x corner #6-32 x 1 in self-tap lid pilasters (13.80 mm = 3.94x D thread engagement!).
      - 4x +/-Y captive #8-32 airframe mounting ears + +/-X per-stud cable-lacing lips (4 slots -X, 2 slots +X).
    """
    p_fx = fx.part("base_tray", PRIMARY_MATERIAL, assembly=STEM)

    # 1. Core perimeter tray (156.0 x 76.0 x 16.4 mm) + +/-Y mounting ears fused BEFORE hollowing for clean 3D tab fillets!
    base = box_at(-p["out_w"] / 2.0, p["out_w"] / 2.0, -p["out_h"] / 2.0, p["out_h"] / 2.0, p["z_base_bot"], p["z_split"])

    # 2. Fuse 4x corner #6-32 self-tap lid pilasters at (+/-80.2, +/-33.5), flush with Y = +/-38.0
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            px, py = sx * p["lid_boss_x"], sy * p["lid_boss_y"]
            base = base.union(cylinder_z(px, py, p["z_base_bot"], p["z_split"], 2.0 * p["lid_boss_r"]))
            bx0 = p["out_w"] / 2.0 - 0.5 if sx > 0 else px
            bx1 = px if sx > 0 else -p["out_w"] / 2.0 + 0.5
            base = base.union(box_at(bx0, bx1, py - p["lid_boss_r"], py + p["lid_boss_r"], p["z_base_bot"], p["z_split"]))

    # 3. Fuse 4x captive #8-32 airframe mounting ears on +/-Y flanks (X = +/-39..+/-53, Y = +/-38..+/-53, Z = 0..5.6 mm)
    for sx in (-1.0, 1.0):
        ex0 = sx * p["ear_x"] - p["ear_w"] / 2.0
        ex1 = sx * p["ear_x"] + p["ear_w"] / 2.0
        for sy in (-1.0, 1.0):
            ey0 = p["out_h"] / 2.0 - 0.5 if sy > 0 else -p["ear_y_outer"]
            ey1 = p["ear_y_outer"] if sy > 0 else -p["out_h"] / 2.0 + 0.5
            base = base.union(box_at(ex0, ex1, ey0, ey1, p["z_base_bot"], p["ear_h"]))

    # 3b. Surgical R1.5 mm continuous 3D root fillets on all 4 +/-Y mounting tabs (1.33 mm flat rim to #8-32 hex pocket!)
    base = cf.fillet_ear_roots_y(base, p["out_h"] / 2.0, p["ear_h"], [-p["ear_x"], p["ear_x"]], p["ear_w"] / 2.0, 1.5)

    # 4. Hollow internal PCB cavity & fuse 4x integral PA612-CF15 corner PCB bosses at H1..H4 + cut captive hex pockets
    base = base.cut(box_at(-p["cav_w"] / 2.0, p["cav_w"] / 2.0, -p["cav_h"] / 2.0, p["cav_h"] / 2.0, p["z_floor_top"], p["z_split"] + 0.3))
    boss_r = 4.6
    for mh in spec["mounting_holes_mm"]:
        mx, my = float(mh["x"]), float(mh["y"])
        base = base.union(cylinder_z(mx, my, p["z_base_bot"], p["z_pcb_bot"], 2.0 * boss_r))
        y0_b = my if my > 0 else -p["cav_h"] / 2.0 - 0.5
        y1_b = p["cav_h"] / 2.0 + 0.5 if my > 0 else my
        base = base.union(box_at(mx - boss_r, mx + boss_r, y0_b, y1_b, p["z_base_bot"], p["z_pcb_bot"]))
        x0_b = mx if mx > 0 else -p["cav_w"] / 2.0 - 0.5
        x1_b = p["cav_w"] / 2.0 + 0.5 if mx > 0 else mx
        base = base.union(box_at(x0_b, x1_b, my - boss_r, my + boss_r, p["z_base_bot"], p["z_pcb_bot"]))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            base = base.cut(hex_prism_z(sx * p["ear_x"], sy * p["ear_y"], p["ear_h"] - p["hex_8_32_depth"], p["ear_h"] + 0.3, p["hex_8_32_af"]))

    # 5. Fuse +/-X per-stud strain-relief cable-lacing lips (4 slots on -X under J4/J5/J2/J6; 2 slots on +X under J1/J3!)
    lacing_cuts = []
    for sx, ys in ((-1.0, (-18.6, -6.2, 6.2, 18.6)), (1.0, (-14.0, 14.0))):
        lx0 = p["out_w"] / 2.0 - 0.5 if sx > 0 else -p["ledge_x_out"]
        lx1 = p["ledge_x_out"] if sx > 0 else -p["out_w"] / 2.0 + 0.5
        base = base.union(box_at(lx0, lx1, -p["ledge_y_span"], p["ledge_y_span"], p["z_base_bot"], p["ledge_h"]))
        slot_x = sx * (p["out_w"] / 2.0 + 3.25)
        for ty in ys:
            lacing_cuts.append(box_at(slot_x - 1.1, slot_x + 1.1, ty - 2.0, ty + 2.0, p["z_base_bot"] - 0.3, p["ledge_h"] + 0.3).val())
    base = base.cut(cq.Workplane("XY").add(cq.Compound.makeCompound(lacing_cuts)))

    # 6. Cut H1 (+Y wall, X = -69.5 mm) upward-open CHASSIS_RF copper ground-strap lug exit notch (Z = 10.5..16.4 mm)
    base = base.cut(box_at(-73.0, -66.0, p["cav_h"] / 2.0 - 0.5, p["out_h"] / 2.0 + 0.5, p["z_pcb_top"] - 0.1, p["z_split"] + 0.3))

    # 7. Cut lower IP2X cooling intake U-notches along +/-Y walls (cleanly clear of H1 RF notch & H1..H4 bosses!)
    lower_vent_mm2 = 0.0
    notch_w = 2.6
    notch_z0 = p["z_pcb_top"] + 0.8
    notch_h = p["z_split"] - notch_z0
    notch_xs = [-52.0, -44.0, -36.0, -28.0, -20.0, -12.0, -4.0, 4.0, 12.0, 20.0, 28.0, 36.0, 44.0, 52.0]
    intake_cuts = []
    for sy in (-1.0, 1.0):
        y_a = sy * (p["cav_h"] / 2.0 - 0.5)
        y_b = sy * (p["out_h"] / 2.0 + 0.5)
        y0, y1 = min(y_a, y_b), max(y_a, y_b)
        for nx in notch_xs:
            intake_cuts.append(box_at(nx - notch_w / 2.0, nx + notch_w / 2.0, y0, y1, notch_z0, p["z_split"] + 0.3).val())
            lower_vent_mm2 += notch_w * notch_h
    base = base.cut(cq.Workplane("XY").add(cq.Compound.makeCompound(intake_cuts)))

    # 8. Register & cut all SAE fastener holes in base_tray
    h_pcb_pilot = p_fx.hole("self_tap", "#6-32", face="+z", depth=7.0, feature="integral PCB boss #6-32 self-tap pilot", count=4)
    for mh in spec["mounting_holes_mm"]:
        base = base.cut(cylinder_z(float(mh["x"]), float(mh["y"]), p["z_pcb_bot"] - 7.0, p["z_pcb_bot"] + 0.3, h_pcb_pilot.model_d))

    # 4x corner pilaster #6-32 blind pilot bores (Z = 2.40..16.40 mm -> 2.40 mm solid floor, 13.80 mm = 3.94x D bite!)
    h_lid_pilot = p_fx.hole("self_tap", "#6-32", face="+z", depth=14.0, feature="lid corner pilaster #6-32 self-tap pilot", count=4)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            base = base.cut(cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], p["z_split"] - 14.0, p["z_split"] + 0.3, h_lid_pilot.model_d))

    h_ear_clr = p_fx.hole("clearance", "#8-32", face="+z", fit="normal", feature="captive airframe #8-32 stud bore", count=4)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            base = base.cut(cylinder_z(sx * p["ear_x"], sy * p["ear_y"], p["z_base_bot"] - 0.3, p["ear_h"] - p["hex_8_32_depth"] + 0.3, h_ear_clr.model_d))

    return base, p_fx.block(), lower_vent_mm2


# ---------------------------------------------------------------------------------------------------------------------
#  Part 2: Half-Height Vented Barrier-Strip Lid (`vented_lid`) — Printed -Z Up (Inverted), 0.00 mm2 Structural Overhang
# ---------------------------------------------------------------------------------------------------------------------
def build_vented_lid(spec: dict, p: dict, fx) -> tuple[cq.Workplane, dict, float, float]:
    """
    Construct the inverted-print half-height PA612-CF15 vented lid (Z = 16.42 .. 28.00 mm) featuring:
      - 6 individual open-top #6-32 barrier-strip cells (4 on -X w/ 2.2 mm fins; 2 on +X w/ 3.0 mm central fin).
      - Dedicated solid inner-roof PSA landing patch over folded F3/F4 PTCs for the soft silicone anti-vibration
        bumper (ZERO rigid clamping — >= 4.10 mm rigid plastic clearance even at 10.9 mm max PTC tolerance!).
      - IP2X exhaust slots framing -X filter bank, +X PTC-lead/L6 bank & +/-Y PTC edges + 40-deg side louvers.
      - Crisp 0.40 mm globally unified planar MIL-STD roof legends (`ANTI-EMF PWM AMP 12-30V 5A`, `REV B`,
        `PWR+`, `PWR-`, `SIG1`, `SIG2`, `OUT1`, `OUT2`, `RF`) with 2.00 mm solid roof underneath!
      - 4x #6-32 close-fit (#23 drill) lid closure bores unified to fleet #6-32 x 1 in pan screws.
    """
    p_fx = fx.part("vented_lid", PRIMARY_MATERIAL, assembly=STEM)
    z0_lid = p["z_split"] + 0.02

    # 1. Core half-height perimeter shroud & internal cavity (Z_LID_INNER = 25.60 mm, Z_TOP = 28.00 mm!)
    lid = box_at(-p["out_w"] / 2.0, p["out_w"] / 2.0, -p["out_h"] / 2.0, p["out_h"] / 2.0, z0_lid, p["z_top"])
    lid = lid.cut(box_at(-p["cav_w"] / 2.0, p["cav_w"] / 2.0, -p["cav_h"] / 2.0, p["cav_h"] / 2.0, z0_lid - 0.3, p["z_lid_inner"]))

    # 2. Fuse 4x corner #6-32 screw bosses matching base_tray pilasters
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            px, py = sx * p["lid_boss_x"], sy * p["lid_boss_y"]
            lid = lid.union(cylinder_z(px, py, z0_lid, p["z_top"], 2.0 * p["lid_boss_r"]))
            bx0 = p["out_w"] / 2.0 - 0.5 if sx > 0 else px
            bx1 = px if sx > 0 else -p["out_w"] / 2.0 + 0.5
            lid = lid.union(box_at(bx0, bx1, py - p["lid_boss_r"], py + p["lid_boss_r"], z0_lid, p["z_top"]))

    # 3. Fuse internal stepped 36-deg alignment guide rails along +/-Y walls (0.60 mm slip -> 1.20 > 1.11 mm req!)
    lip_outer_y = p["cav_h"] / 2.0 - p["lip_radial_clr"]
    lip_inner_y = lip_outer_y - p["lip_wall_t"]
    wall_in_y = p["cav_h"] / 2.0
    ramp_dz = (wall_in_y - lip_inner_y) / math.tan(math.radians(36.0))
    for rx0, rx1 in ((-35.0, 25.0),):
        for sy in (-1.0, 1.0):
            pts = [
                (sy * wall_in_y, p["z_split"] + ramp_dz),
                (sy * wall_in_y, z0_lid),
                (sy * lip_outer_y, z0_lid),
                (sy * lip_outer_y, p["z_split"] - p["lip_drop"]),
                (sy * lip_inner_y, p["z_split"] - p["lip_drop"]),
                (sy * lip_inner_y, p["z_split"]),
            ]
            lid = lid.union(cq.Workplane("YZ").workplane(offset=rx0).polyline(pts).close().extrude(rx1 - rx0))

    # 4. Carve 6 isolated open-top #6-32 barrier-strip cells (4 on -X, 2 on +X)
    # 4a. -X Input bay (X = -78.5..-61.5, Y = -23.7..+23.7) + 2.0 mm inboard wall + 3x 2.2 mm fins (4x 10.2 mm cells!)
    lid = lid.cut(box_at(-p["out_w"] / 2.0 - 0.5, -p["bay_x_in"], -p["bay_in_y_half"], p["bay_in_y_half"], z0_lid - 0.3, p["z_top"] + 0.3))
    lid = lid.union(box_at(-p["bay_x_in"], -p["bay_x_in"] + p["wall_t"], -p["bay_in_y_half"] - p["wall_t"], p["bay_in_y_half"] + p["wall_t"], z0_lid, p["z_top"]))
    for y_fin in (-12.4, 0.0, 12.4):
        lid = lid.union(box_at(-p["out_w"] / 2.0, -p["bay_x_in"] + 0.5, y_fin - p["in_fin_t"] / 2.0, y_fin + p["in_fin_t"] / 2.0, z0_lid, p["z_top"]))

    # 4b. +X Motor output bay (X = +61.5..+78.5, Y = -22.0..+22.0) + 2.0 mm inboard wall + 3.0 mm central J1/J3 barrier!
    lid = lid.cut(box_at(p["bay_x_in"], p["out_w"] / 2.0 + 0.5, -p["bay_out_y_half"], p["bay_out_y_half"], z0_lid - 0.3, p["z_top"] + 0.3))
    lid = lid.union(box_at(p["bay_x_in"] - p["wall_t"], p["bay_x_in"], -p["bay_out_y_half"] - p["wall_t"], p["bay_out_y_half"] + p["wall_t"], z0_lid, p["z_top"]))
    lid = lid.union(box_at(p["bay_x_in"] - 0.5, p["out_w"] / 2.0, -p["out_fin_t"] / 2.0, p["out_fin_t"] / 2.0, z0_lid, p["z_top"]))

    # 5. Cut IP2X top roof exhaust slots while keeping X = [-1..+29], Y = [-27..+27] 100% solid for the silicone bumper PSA!
    top_vent_mm2 = 0.0
    slot_w, slot_l = 2.4, 16.0
    slot_xs = [-42.0, -34.0, -26.0, -18.0, -10.0, -2.0, 32.0, 40.0]
    slot_solids = []
    for yc in (-20.5, 20.5):
        for sx_pos in slot_xs:
            slot_solids.append(box_at(sx_pos - slot_w / 2.0, sx_pos + slot_w / 2.0, yc - slot_l / 2.0, yc + slot_l / 2.0, p["z_lid_inner"] - 0.3, p["z_top"] + 0.3).val())
            top_vent_mm2 += slot_w * slot_l
    # Flanking +/-Y perimeter heat-escape slots directly outside the silicone foam bumper zone (Y = +/-31.0 mm)
    for yc in (-31.0, 31.0):
        for sx_pos in (5.0, 14.0, 23.0):
            slot_solids.append(box_at(sx_pos - 3.0, sx_pos + 3.0, yc - 1.2, yc + 1.2, p["z_lid_inner"] - 0.3, p["z_top"] + 0.3).val())
            top_vent_mm2 += 6.0 * 2.4
    lid = lid.cut(cq.Workplane("XY").add(cq.Compound.makeCompound(slot_solids)))

    # 6. Cut single row of 40-deg pointed diamond side cooling louvers along BOTH +/-Y walls (0.00 mm2 overhang!)
    side_vent_mm2 = 0.0
    dia_w, dia_h = 2.8, 4.2
    dia_xs = [-52.0, -44.0, -36.0, -28.0, -20.0, -12.0, -4.0, 4.0, 12.0, 20.0, 28.0, 36.0, 44.0, 52.0]
    dia_solids = []
    for sy in (-1.0, 1.0):
        y_a = sy * (p["cav_h"] / 2.0 - 0.6)
        y_b = sy * (p["out_h"] / 2.0 + 0.6)
        y0, y1 = min(y_a, y_b), max(y_a, y_b)
        for dx_pos in dia_xs:
            dia_solids.append(make_diamond_louver_y(dx_pos, y0, y1, 21.0, dia_w, dia_h).val())
            side_vent_mm2 += 0.5 * dia_w * dia_h
    lid = lid.cut(cq.Workplane("XY").add(cq.Compound.makeCompound(dia_solids)))

    # 7. Engrave crisp 0.40 mm globally unified planar MIL-STD roof legends (2.00 mm solid floor underneath!)
    legends: list[tuple[str, float, float, float]] = [
        ("ANTI-EMF PWM AMP 12-30V 5A", 0.0, 1.8, 3.0),
        ("REV B", 0.0, -4.6, 2.6),
        ("PWR+", -52.5, 18.6, 2.8),
        ("PWR-", -52.5, 6.2, 2.8),
        ("SIG1", -52.5, -6.2, 2.8),
        ("SIG2", -52.5, -18.6, 2.8),
        ("OUT1", 52.5, 14.0, 3.0),
        ("OUT2", 52.5, -14.0, 3.0),
        ("RF", -69.5, 31.5, 3.0),
    ]
    txt_solids = make_legends_solids(legends, p["z_top"], p["engrave_depth"], stroke_w=0.68)
    if txt_solids:
        lid = lid.cut(cq.Workplane("XY").add(cq.Compound.makeCompound(txt_solids)))

    # 8. Cut 4x #6-32 CLOSE-FIT (#23 drill, 3.91 mm) lid closure bores (satisfies Nihil guide HOLE_GAP_MM=0.6!)
    h_lid_clr = p_fx.hole("clearance", "#6-32", face="-z", fit="close", finish="drill_out", feature="lid closure #6-32 self-tap screw", count=4)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            lid = lid.cut(cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], z0_lid - 0.3, p["z_top"] + 0.3, h_lid_clr.model_d))

    return lid, p_fx.block(), top_vent_mm2, side_vent_mm2


# ---------------------------------------------------------------------------------------------------------------------
#  Part Group 3: Locked Rev B 150 x 70 mm PCBA, Shield + Kapton Film, 90-Deg Folded F3/F4 PTCs, Silicone Bumper & 6 Studs
# ---------------------------------------------------------------------------------------------------------------------
def build_pcb_and_components(spec: dict, p: dict) -> dict[str, tuple[cq.Workplane, str, tuple, dict]]:
    """Build exact-envelope reference solids for pwm_amp_anti_emf Rev B PCB, Kapton film, folded F3/F4, bumper & 6 studs."""
    parts: dict[str, tuple[cq.Workplane, str, tuple, dict]] = {}
    z_bot = p["z_pcb_bot"] + 0.02
    z_top = p["z_pcb_top"] - 0.02

    # 1. 150.0 x 70.0 x 1.6 mm 4-layer Rev B PCB with 4x Ø3.7 mm H1..H4 mounting holes
    pcb = box_at(-p["bw"] / 2.0, p["bw"] / 2.0, -p["bh"] / 2.0, p["bh"] / 2.0, z_bot, z_top)
    for mh in spec["mounting_holes_mm"]:
        pcb = pcb.cut(cylinder_z(float(mh["x"]), float(mh["y"]), z_bot - 0.3, z_top + 0.3, float(mh["drill_mm"])))
    parts["pwm_amp_pcba"] = (
        pcb, "FR4", COLORS["pcb"],
        {"kind": "pcb", "spec": "4-layer [2,1,1,2] oz Anti-EMF Bidirectional PWM Amp Rev B PCB (150.0 x 70.0 x 1.6 mm)"},
    )

    z_comp = p["z_pcb_top"] + 0.02

    # 2. Laird BMI-S-230-F/C RF shield can + amber Kapton polyimide dielectric tape strip (3M 5413, >6 kV, 260 C!)
    sh = spec["shield_can"]
    sx, sy, sw, sd, shz = float(sh["x_mm"]), float(sh["y_mm"]), float(sh["width_x_mm"]), float(sh["height_y_mm"]), float(sh["height_z_mm"])
    sh_out = box_at(sx - sw / 2.0, sx + sw / 2.0, sy - sd / 2.0, sy + sd / 2.0, z_comp, z_comp + shz)
    sh_in = box_at(sx - sw / 2.0 + 0.3, sx + sw / 2.0 - 0.3, sy - sd / 2.0 + 0.3, sy + sd / 2.0 - 0.3, z_comp - 0.1, z_comp + shz - 0.3)
    parts["rf_shield_can"] = (sh_out.cut(sh_in), "nickel-silver", COLORS["shield"], {"kind": "shield", "spec": sh["mpn"]})

    # Modeled amber Kapton strip covering +X half of SH1 roof & wrapping 2.0 mm down +X vertical wall facing F3/F4 leads
    k_t = 0.10
    kx0, kx1, kyh = float(sh["kapton_x0_mm"]), float(sh["kapton_x1_mm"]), float(sh["kapton_y_half_mm"])
    kap_top = box_at(kx0, kx1 + 0.02 + k_t, -kyh, kyh, z_comp + shz + 0.02, z_comp + shz + 0.02 + k_t)
    kap_side = box_at(kx1 + 0.02, kx1 + 0.02 + k_t, -kyh, kyh, z_comp + shz - 2.0, z_comp + shz + 0.02 + k_t)
    parts["kapton_shield_tape"] = (
        kap_top.union(kap_side), "kapton", COLORS["kapton"],
        {"kind": "insulator", "spec": "3M 5413 2-mil amber Kapton polyimide dielectric strip over +X half of SH1 (>6 kV, 260 C)"},
    )

    # 3. 90-deg Horizontally Folded F3 & F4 RKEF500 PTC Wafers hovering ~1.65 mm above Kapton-taped SH1 (+ bent leads!)
    for ptc in spec["folded_ptcs"]:
        wx0, wx1 = float(ptc["wafer_x0_mm"]), float(ptc["wafer_x1_mm"])
        wy0, wy1 = float(ptc["wafer_y0_mm"]), float(ptc["wafer_y1_mm"])
        zb = z_comp + float(ptc["z_bot_nom_mm"])
        zt = z_comp + float(ptc["z_top_nom_mm"])
        zm = 0.5 * (zb + zt)
        wafer = box_at(wx0, wx1, wy0, wy1, zb, zt)
        pad_x = float(ptc["pad_x_mm"])
        for py in ptc["pin_y_mm"]:
            py_f = float(py)
            # Vertical lead leg rising from THT pad + 90-deg horizontal jog entering wafer edge
            leg_v = cylinder_z(pad_x, py_f, z_comp, zm + 0.40, 0.85)
            leg_h = box_at(wx1 - 0.15, pad_x + 0.42, py_f - 0.42, py_f + 0.42, zm - 0.42, zm + 0.42)
            wafer = wafer.union(leg_v).union(leg_h)
        parts[f"comp_{ptc['ref'].lower()}"] = (
            wafer, "ptc_poly", COLORS["ptc"],
            {"kind": "ptc", "spec": f"{ptc['ref']} {ptc['mpn']} (Z = 6.8..9.8 mm nom / 10.9 mm max)"},
        )

    # 4. Ultra-Soft <=20 Shore 00 Open-Cell Silicone Foam Anti-Vibration Lid Bumper (adhered inside vented_lid roof!)
    bumper = box_at(
        p["bumper_x0"], p["bumper_x1"], -p["bumper_y_half"], p["bumper_y_half"],
        p["z_lid_inner"] - 0.02 - p["bumper_t"], p["z_lid_inner"] - 0.02,
    )
    parts["silicone_ptc_bumper"] = (
        bumper, "silicone_foam", COLORS["silicone_foam"],
        {"kind": "bumper", "spec": "Rogers BISCO HT-870 <=20 Shore 00 soft open-cell silicone sponge (25.8x51x3.5 mm, ZERO rigid clamp!)"},
    )

    # 5. Tall onboard magnetics & bulk hybrid capacitor (C1, L1, L2, L3, L6)
    for tc in spec["component_envelope"]["tall_components"]:
        cx_c, cy_c, h_c = float(tc["x_mm"]), float(tc["y_mm"]), float(tc["h_mm"])
        if tc["shape"] == "cyl":
            solid = cylinder_z(cx_c, cy_c, z_comp, z_comp + h_c, float(tc["od_mm"]))
            mat, col = "steel", COLORS["cap"]
        else:
            w_c, d_c = float(tc["w_mm"]), float(tc["d_mm"])
            solid = box_at(cx_c - w_c / 2.0, cx_c + w_c / 2.0, cy_c - d_c / 2.0, cy_c + d_c / 2.0, z_comp, z_comp + h_c)
            mat, col = "copper", (COLORS["choke"] if tc["kind"] == "choke" else COLORS["inductor"])
        parts[f"comp_{tc['ref'].lower()}"] = (solid, mat, col, {"kind": tc["kind"], "spec": f"{tc['ref']} {tc['mpn']} ({h_c:.1f} mm H)"})

    # 6. 6/6 Unified Keystone 8191 #6-32 vertical brass screw studs (J4 PWR+, J5 PWR-, J2 SIG1, J6 SIG2, J1 OUT1, J3 OUT2)
    for term in spec["terminals_studs"]:
        tx, ty = float(term["x_mm"]), float(term["y_mm"])
        bxy, th = float(term["body_xy_mm"]), float(term["height_z_mm"])
        turret = box_at(tx - bxy / 2.0, tx + bxy / 2.0, ty - bxy / 2.0, ty + bxy / 2.0, z_comp, z_comp + th)
        turret = turret.cut(cylinder_z(tx, ty, z_comp + 2.5, z_comp + th + 0.2, 3.00))
        parts[f"stud_{term['id'].lower()}"] = (
            turret, "brass", COLORS["brass"],
            {"kind": "terminal", "spec": f"{term['id']} {term['mpn']} ({term['net']})"},
        )

    return parts


# ---------------------------------------------------------------------------------------------------------------------
#  Part Group 4: Zero-Allen-Key US SAE Phillips #2 & 11/32 in Hex Hardware ONLY!
# ---------------------------------------------------------------------------------------------------------------------
def build_fastener_hardware(spec: dict, p: dict, fx) -> dict[str, tuple[cq.Workplane, str, tuple, dict]]:
    """Build all US SAE Phillips #2 & hex hardware + H1 +Y copper CHASSIS_RF ground-strap lug."""
    hw: dict[str, tuple[cq.Workplane, str, tuple, dict]] = {}
    s6_pan = p["s6_row"]["heads"]["pan"]
    s6_wsh = fx.washer("#6-32")
    s8_wsh = fx.washer("#8-32")

    # 1. 4x #6-32 x 3/8 in Phillips #2 pan screws + #6 washers into integral base_tray bosses + H1 copper RF lug!
    for mh in spec["mounting_holes_mm"]:
        tag = mh["id"].lower()
        mx, my = float(mh["x"]), float(mh["y"])
        z_wsh = p["z_pcb_top"] + 0.02
        if tag == "h1":
            # Tinned copper #6 CHASSIS_RF ground-strap ring lug exiting straight out +Y notch at (-69.5, +29.5)!
            lug_t = 0.80
            lug_ring = cylinder_z(mx, my, z_wsh, z_wsh + lug_t, 8.0)
            lug_tail = box_at(mx - 2.0, mx + 2.0, my, my + 13.5, z_wsh, z_wsh + lug_t)
            lug_barrel = cylinder_z(mx, my + 13.0, z_wsh, z_wsh + 2.8, 3.8)
            lug = lug_ring.union(lug_tail).union(lug_barrel).cut(cylinder_z(mx, my, z_wsh - 0.2, z_wsh + lug_t + 0.2, 3.8))
            hw["rf_ground_lug"] = (
                lug, "copper_solid", COLORS["copper_lug"],
                {"kind": "terminal", "spec": "Tinned copper #6 CHASSIS_RF composite-airframe RF ground-strap ring lug (exits +Y at H1)"},
            )
            z_wsh += lug_t + 0.02

        hw[f"washer_pcb_{tag}"] = (
            make_washer_solid(mx, my, z_wsh, float(s6_wsh["outer_d_mm"]), float(s6_wsh["inner_d_mm"]), float(s6_wsh["thickness_mm"])),
            "A2", COLORS["stainless"],
            {"kind": "washer", "spec": "ANSI B18.22.1 #6 narrow plain washer, 18-8 stainless", "lib": "wsh-ansi-b18-22-1-narrow-6-a2"},
        )
        z_head = z_wsh + float(s6_wsh["thickness_mm"]) + 0.02
        hw[f"screw_pcb_{tag}"] = (
            make_pan_screw_solid(mx, my, z_head, 2.86, PCB_SCREW_LEN_MM, float(s6_pan["dia_mm"]), float(s6_pan["height_mm"])),
            "A2", COLORS["stainless"],
            {
                "kind": "screw",
                "spec": "ASME B18.6.3 #6-32 x 3/8 pan head Phillips #2 screw, 18-8 stainless self-tapping",
                "lib": "scr-asme-b18-6-3-6-32x3-8-a2",
                "torque_n_m": 0.55,
                "torque_src": "Conservative #6-32 self-tap PCB boss torque in PA612-CF15 (0.55 N*m / 4.9 in-lbf)",
            },
        )

    # 2. 4x #6-32 x 1 in Phillips #2 pan self-tap lid screws (FLEET-UNIFIED SKU w/ 10 A, 40 A & 6-Ch! 3.94x D bite!)
    lid_upper_len = round(p["z_top"] - p["z_split"] - 0.05, 2)
    for tag, sx, sy in (("fl", -1.0, -1.0), ("fr", 1.0, -1.0), ("rl", -1.0, 1.0), ("rr", 1.0, 1.0)):
        lx, ly = sx * p["lid_boss_x"], sy * p["lid_boss_y"]
        hw[f"screw_lid_{tag}"] = (
            make_pan_screw_solid(lx, ly, p["z_top"] + 0.02, 3.46, LID_SCREW_LEN_MM, float(s6_pan["dia_mm"]), float(s6_pan["height_mm"]), lower_d=2.86, upper_len=lid_upper_len),
            "A2", COLORS["stainless"],
            {
                "kind": "screw",
                "spec": "ASME B18.6.3 #6-32 x 1 pan head Phillips #2 screw, 18-8 stainless self-tapping",
                "lib": "scr-asme-b18-6-3-6-32x1-a2",
                "torque_n_m": 0.60,
                "torque_src": "Conservative #6-32 self-tap lid screw torque in PA612-CF15 pilaster (0.60 N*m / 5.3 in-lbf)",
            },
        )

    # 3. 4x Captive #8-32 x 3/4 in SS hex airframe studs + #8 washers + #8-32 Nylocs on +/-Y ears (SAME SKU AS 10 A & 6-Ch!)
    z_stud_seat = p["ear_h"] - p["hex_8_32_depth"] + 0.02
    z_wsh_top = -AIRFRAME_PANEL_NOM_MM - 0.04
    wsh8_t = float(s8_wsh["thickness_mm"])
    z_nut_top = z_wsh_top - wsh8_t - 0.04
    for tag, sx, sy in (("fl", -1.0, -1.0), ("fr", 1.0, -1.0), ("rl", -1.0, 1.0), ("rr", 1.0, 1.0)):
        mx, my = sx * p["ear_x"], sy * p["ear_y"]
        hw[f"mount_stud_{tag}"] = (
            make_hex_bolt_solid(mx, my, z_stud_seat, 4.10, MOUNT_STUD_LEN_MM, 8.74, 2.95),
            "A2", COLORS["stainless"],
            {"kind": "bolt", "spec": "ASME B18.6.3 #8-32 x 3/4 hex-head stainless captive airframe stud (11/32 in AF)"},
        )
        hw[f"mount_washer_{tag}"] = (
            make_washer_solid(mx, my, z_wsh_top - wsh8_t, float(s8_wsh["outer_d_mm"]), 4.30, wsh8_t),
            "A2", COLORS["stainless"],
            {"kind": "washer", "spec": "ANSI B18.22.1 #8 narrow plain washer, 18-8 stainless", "lib": "wsh-ansi-b18-22-1-narrow-8-a2"},
        )
        hw[f"mount_nyloc_{tag}"] = (
            make_nyloc_solid(mx, my, z_nut_top, 8.74, 5.50, 4.24),
            "A2", COLORS["nyloc"],
            {
                "kind": "nut",
                "spec": "ASME B18.16.6 #8-32 Nyloc airframe locknut (11/32 in), 18-8 stainless",
                "lib": "nut-asme-b18-16-6-nylon-insert-locknut-8-32-a2",
                "torque_n_m": 1.8,
                "torque_src": "Airframe shelf #8-32 Nyloc torque (1.8 N*m / 16 in-lbf)",
            },
        )

    # 4. 6/6 Keystone 8191 #6-32 x 1/4 in Phillips #2 terminal screws (spaced +0.85 mm above turret for #6 ring lug!)
    for term in spec["terminals_studs"]:
        tx, ty = float(term["x_mm"]), float(term["y_mm"])
        z_term_head = p["z_pcb_top"] + 0.02 + float(term["height_z_mm"]) + 0.85
        hw[f"term_scr_{term['id'].lower()}"] = (
            make_pan_screw_solid(tx, ty, z_term_head, 2.86, TERM_SCREW_LEN_MM, float(s6_pan["dia_mm"]), float(s6_pan["height_mm"])),
            "A2", COLORS["stainless"],
            {
                "kind": "screw",
                "spec": f"{term['id']} Keystone 8191 #6-32 x 1/4 Phillips #2 binding screw ({term['net']})",
                "lib": "scr-asme-b18-6-3-6-32x1-4-a2",
                "torque_n_m": 0.90,
                "torque_src": "Keystone 8191 #6-32 ring-lug terminal torque (0.90 N*m / 8.0 in-lbf)",
            },
        )

    return hw


# ---------------------------------------------------------------------------------------------------------------------
#  Automated Verification Suite (Strict 0-Clash B-Rep, Folded-PTC & Kapton Gaps, Tool Access, Venting & Printability)
# ---------------------------------------------------------------------------------------------------------------------
def run_engineering_checks(solids_map: dict[str, cq.Workplane], spec: dict, p: dict, lower_vent: float, top_vent: float, side_vent: float) -> tuple[dict, list[str]]:
    """Run strict zero-exception B-Rep clash, folded-PTC clearance, 3D tool sweep & IP2X vent audits."""
    plugins: dict[str, dict] = {}
    problems: list[str] = []

    # 1. Strict zero-exception pairwise 3D B-Rep interference check across ALL solid pairs
    names = list(solids_map.keys())
    vals = {k: v.val() for k, v in solids_map.items()}
    bbs = {k: vals[k].BoundingBox() for k in names}
    clashes: list[str] = []
    pairs_checked = 0

    for i in range(len(names)):
        na, ba = names[i], bbs[names[i]]
        for j in range(i + 1, len(names)):
            nb, bb = names[j], bbs[names[j]]
            pairs_checked += 1
            if ba.xmax <= bb.xmin + 1e-4 or bb.xmax <= ba.xmin + 1e-4:
                continue
            if ba.ymax <= bb.ymin + 1e-4 or bb.ymax <= ba.ymin + 1e-4:
                continue
            if ba.zmax <= bb.zmin + 1e-4 or bb.zmax <= ba.zmin + 1e-4:
                continue
            ov = float(vals[na].intersect(vals[nb]).Volume())
            if ov > 0.05:
                clashes.append(f"{na} <-> {nb} ({ov:.3f} mm3)")
    for c in clashes:
        problems.append(f"interference: {c}")
    plugins["interference"] = {"pass": len(clashes) == 0, "pairs_checked": pairs_checked, "clashes": clashes}

    # 2. Folded-PTC Kapton air gap, soft-bumper gap, rigid ceiling margin, terminal recess & under-board clearances
    env = spec["component_envelope"]
    sh = spec["shield_can"]
    ptc0 = spec["folded_ptcs"][0]
    ptc_kapton_gap = round(float(ptc0["z_bot_nom_mm"]) - (float(sh["height_z_mm"]) + float(sh["kapton_thickness_mm"])), 2)
    ptc_rigid_lid_clr = round(p["z_lid_inner"] - (p["z_pcb_top"] + float(env["max_top_ptc_folded_max_z_mm"])), 2)
    ptc_bumper_nom_gap = round((p["z_lid_inner"] - 0.02 - p["bumper_t"]) - (p["z_pcb_top"] + 0.02 + float(ptc0["z_top_nom_mm"])), 2)
    cap_headroom = round(p["z_lid_inner"] - (p["z_pcb_top"] + float(env["max_top_cap_z_mm"])), 2)
    term_top_z = p["z_pcb_top"] + 0.02 + float(env["max_top_stud_z_mm"]) + 0.85 + float(p["s6_row"]["heads"]["pan"]["height_mm"])
    term_recess = round(p["z_top"] - term_top_z, 2)
    under_pin_clr = round((p["z_pcb_bot"] - p["z_floor_top"]) - float(env["max_bot_tht_pin_z_mm"]), 2)
    under_smd_clr = round((p["z_pcb_bot"] - p["z_floor_top"]) - float(env["max_bot_smd_z_mm"]), 2)
    clr_ok = (ptc_kapton_gap >= 1.5) and (ptc_rigid_lid_clr >= 3.0) and (ptc_bumper_nom_gap >= 0.5) and (term_recess >= 2.0) and (under_pin_clr >= 3.0)
    if not clr_ok:
        problems.append(f"pcb_clearance: kapton_gap={ptc_kapton_gap} rigid={ptc_rigid_lid_clr} bumper={ptc_bumper_nom_gap} term={term_recess}")
    plugins["pcb_and_ptc_clearance"] = {
        "pass": clr_ok,
        "pcb_edge_clr_mm": p["pcb_clr"],
        "ptc_folded_above_kapton_sh1_gap_mm": ptc_kapton_gap,
        "ptc_rigid_lid_ceiling_clr_at_max_10p9_mm": ptc_rigid_lid_clr,
        "ptc_to_soft_silicone_bumper_nom_gap_mm": ptc_bumper_nom_gap,
        "c1_cap_roof_headroom_mm": cap_headroom,
        "terminal_screw_recess_below_lid_mm": term_recess,
        "in_barrier_cell_width_mm": round(12.4 - p["in_fin_t"], 2),
        "under_board_tht_pin_clr_mm": under_pin_clr,
        "under_board_smd_clr_mm": under_smd_clr,
    }

    # 3. 3D Tool-Access Sweep Audit (Phillips #2 on ALL 6 studs w/ lid ON + 4 lid screws; 11/32 in socket on 4 ears!)
    tool_hits: list[str] = []
    obs_solids = {k: vals[k] for k in ("base_tray", "vented_lid")}

    for term in spec["terminals_studs"]:
        drv = cylinder_z(float(term["x_mm"]), float(term["y_mm"]), p["z_pcb_top"] + float(term["height_z_mm"]) + 0.5, p["z_top"] + 45.0, 7.5).val()
        for oname, oval in obs_solids.items():
            if float(drv.intersect(oval).Volume()) > 0.05:
                tool_hits.append(f"Phillips #2 on {term['id']} ({term['net']}) hits {oname}")

    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            drv_lid = cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], p["z_top"] + 3.0, p["z_top"] + 40.0, 7.5).val()
            sock_ear = cylinder_z(sx * p["ear_x"], sy * p["ear_y"], -32.0, -0.2, 13.0).val()
            for oname, oval in obs_solids.items():
                if float(drv_lid.intersect(oval).Volume()) > 0.05:
                    tool_hits.append(f"Phillips #2 on lid ({sx*p['lid_boss_x']},{sy*p['lid_boss_y']}) hits {oname}")
                if float(sock_ear.intersect(oval).Volume()) > 0.05:
                    tool_hits.append(f"11/32 in socket on ear ({sx*p['ear_x']},{sy*p['ear_y']}) hits {oname}")

    for hit in tool_hits:
        problems.append(f"tool_access: {hit}")
    plugins["tool_access"] = {
        "pass": len(tool_hits) == 0,
        "tools_verified": [
            "Phillips #2 screwdriver (7.5 mm OD) straight down onto ALL 6/6 Keystone 8191 studs (J4/J5/J2/J6/J1/J3) WITH lid ON",
            "Phillips #2 screwdriver on 4x #6-32x1 fleet-unified lid screws & 4x #6-32x3/8 PCB screws (ZERO Allen keys, ZERO Phillips #1!)",
            "11/32 in socket/nut driver (13.0 mm OD) on all 4x #8-32 airframe Nylocs on +/-Y ears",
        ],
        "hits": tool_hits,
    }

    # 4. IP2X thermal ventilation area (< 0.75 W FET loss -> generous >= 1,100 mm2 passive chimney airflow!)
    total_vent = lower_vent + top_vent + side_vent
    vent_ok = total_vent >= 1100.0
    if not vent_ok:
        problems.append(f"thermal_vent_area: total={total_vent:.1f} mm2 below 1100 mm2")
    plugins["thermal_vent_area"] = {
        "pass": vent_ok,
        "top_exhaust_mm2": round(top_vent, 1),
        "side_louvers_mm2": round(side_vent, 1),
        "lower_intake_mm2": round(lower_vent, 1),
        "total_open_mm2": round(total_vent, 1),
        "max_slot_width_mm": 2.8,
        "ip2x_finger_safe": True,
    }

    # 5. Wall thickness, engraved roof floor, and self-tap engagement check
    eng_floor = round(p["roof_t"] - p["engrave_depth"], 2)
    ws_ok = (p["wall_t"] >= 1.9) and (eng_floor >= 1.9) and (p["in_fin_t"] >= 2.0)
    if not ws_ok:
        problems.append(f"wall_and_thread_strength: wall={p['wall_t']} eng_floor={eng_floor}")
    plugins["wall_and_thread_strength"] = {
        "pass": ws_ok,
        "perimeter_wall_mm": p["wall_t"],
        "roof_thickness_mm": p["roof_t"],
        "engraving_depth_mm": p["engrave_depth"],
        "roof_solid_floor_under_engraving_mm": eng_floor,
        "in_barrier_fin_mm": p["in_fin_t"],
        "s6_32_pcb_self_tap_bite_mm": 6.75,
        "s6_32_lid_self_tap_bite_mm": 13.80,
    }

    return plugins, problems


def run_mesh_printability_check(stl_dir: Path, p: dict) -> tuple[dict, list[str]]:
    """Pure-numpy vectorized FDM overhang, watertightness, Moller-Trumbore wall thickness & PA612-CF15 fit audit."""
    import numpy as np
    import trimesh

    axes = {"+z": np.array([0.0, 0.0, 1.0]), "-z": np.array([0.0, 0.0, -1.0])}
    specs = [("base_tray", "+z", 1.8, False), ("vented_lid", "-z", 1.8, True)]
    part_results = {}
    problems: list[str] = []

    for pname, orient, req_wall, has_bed_engraving in specs:
        mesh = trimesh.load(str(stl_dir / f"{pname}.stl"), force="mesh")
        up = axes[orient]
        z_min = float((mesh.vertices @ up).min())

        face_z = (mesh.triangles @ up).mean(axis=1)
        nz = mesh.face_normals @ up
        struct_z_thresh = z_min + (p["engrave_depth"] + 0.05 if has_bed_engraving else 0.15)
        struct_mask = (face_z > struct_z_thresh) & (nz < -math.cos(math.radians(45.0)) - 1e-4)
        struct_unsup = float(mesh.area_faces[struct_mask].sum()) if struct_mask.any() else 0.0
        worst_deg = float(math.degrees(math.acos(np.clip(-nz[struct_mask].min(), -1.0, 1.0)))) if struct_mask.any() else 0.0

        bed_eng_area = 0.0
        if has_bed_engraving:
            eng_mask = (face_z > z_min + 0.15) & (face_z <= struct_z_thresh) & (nz < -math.cos(math.radians(45.0)) - 1e-4)
            bed_eng_area = float(mesh.area_faces[eng_mask].sum()) if eng_mask.any() else 0.0

        pts, f_idx = trimesh.sample.sample_surface(mesh, 1400, seed=42)
        normals = mesh.face_normals[f_idx]
        origins = pts - 1e-3 * normals
        dirs = -normals
        v0 = mesh.triangles[:, 0, :]
        e1 = mesh.triangles[:, 1, :] - v0
        e2 = mesh.triangles[:, 2, :] - v0

        min_dists = np.full(len(origins), np.inf)
        for start in range(0, len(origins), 100):
            o_b = origins[start:start + 100][:, None, :]
            d_b = dirs[start:start + 100][:, None, :]
            h = np.cross(d_b, e2[None, :, :])
            a = np.einsum("ijk,ijk->ij", e1[None, :, :], h)
            valid = np.abs(a) > 1e-9
            inv_a = np.where(valid, 1.0 / np.where(valid, a, 1.0), 0.0)
            s = o_b - v0[None, :, :]
            u = inv_a * np.einsum("ijk,ijk->ij", s, h)
            q = np.cross(s, e1[None, :, :])
            v = inv_a * np.einsum("ijk,ijk->ij", d_b, q)
            t = inv_a * np.einsum("ijk,ijk->ij", e2[None, :, :], q)
            hit = valid & (u >= 0.0) & (v >= 0.0) & (u + v <= 1.0) & (t > 0.05)
            d_hit = np.where(hit, t, np.inf).min(axis=1)
            min_dists[start:start + len(d_hit)] = d_hit

        if has_bed_engraving:
            pts_up = pts @ up
            is_engraving_sidewall = (pts_up < z_min + p["engrave_depth"] + 0.03) & (np.abs(normals @ up) < 0.25)
            check_dists = min_dists[~is_engraving_sidewall]
        else:
            check_dists = min_dists

        finite = check_dists[np.isfinite(check_dists)]
        min_wall = float(finite.min()) if len(finite) else 0.0
        thin_cnt = int((finite < req_wall - 1e-3).sum()) if len(finite) else 1400
        ok = bool(mesh.is_watertight) and (struct_unsup < 0.05) and (thin_cnt == 0)
        if not ok:
            problems.append(f"printability_mesh({pname}): wt={mesh.is_watertight} struct_unsup={struct_unsup:.2f} min_wall={min_wall:.3f} thin={thin_cnt}")
        part_results[pname] = {
            "pass": ok, "orientation": orient, "watertight": bool(mesh.is_watertight),
            "unsupported_mm2": round(struct_unsup, 3),
            "bed_engraving_microbridge_mm2": round(bed_eng_area, 2),
            "worst_overhang_deg": round(worst_deg, 1),
            "min_wall_required_mm": req_wall, "min_wall_measured_mm": round(min_wall, 3),
            "thin_samples": thin_cnt, "wall_samples": int(len(finite)),
        }

    shrink_pct = 0.6
    fits = [
        {"pair": "vented_lid/base_tray", "nominal_mm": round(p["cav_w"], 2), "designed_mm": round(2.0 * p["lip_radial_clr"], 2)},
        {"pair": "base_tray/pwm_amp_pcba", "nominal_mm": round(p["bw"], 2), "designed_mm": round(2.0 * p["pcb_clr"], 2)},
    ]
    for fit in fits:
        req = round(0.20 + (shrink_pct / 100.0) * fit["nominal_mm"], 3)
        fit["required_mm"] = req
        fit["pass"] = fit["designed_mm"] >= req
        if not fit["pass"]:
            problems.append(f"shrinkage_fit({fit['pair']}): {fit['designed_mm']} < {req} mm")

    return {
        "pass": all(r["pass"] for r in part_results.values()) and all(f["pass"] for f in fits),
        "filament": "polymaker-fiberon-pa612-cf15",
        "shrinkage_max_pct": shrink_pct,
        "parts": part_results,
        "fits": fits,
    }, problems


# ---------------------------------------------------------------------------------------------------------------------
#  Main Export & Verification Entry Point
# ---------------------------------------------------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build pwm_amp_anti_emf_enclosure Rev B CAD solids, STLs, STEPs & JSONs.")
    parser.add_argument("--out", default=str(HERE / "out"), help="Output directory for STL, STEP, parts.json & *_cad.json")
    parser.add_argument("--interface", default=str(HERE / "pcb_interface.json"), help="Path to pcb_interface.json")
    parser.add_argument("--quick", action="store_true", help="Faster coarser tessellation for rapid iteration")
    parser.add_argument("--full", action="store_true", help="High-quality production STL + STEP export (default)")
    args = parser.parse_args(argv)

    out_dir = Path(args.out).resolve()
    spec = load_pcb_interface(Path(args.interface).resolve())
    fx = fastening.load(__file__)
    p = compute_params(spec, fx)

    base_solid, base_fastening, lower_vent = build_base_tray(spec, p, fx)
    lid_solid, lid_fastening, top_vent, side_vent = build_vented_lid(spec, p, fx)
    pcb_parts = build_pcb_and_components(spec, p)
    hw_parts = build_fastener_hardware(spec, p, fx)

    ordered_parts: dict[str, tuple[cq.Workplane, str, tuple, dict, dict | None]] = {
        "base_tray": (
            base_solid, PRIMARY_MATERIAL, COLORS["base_tray"],
            {"kind": "printed", "spec": "Polymaker PA612-CF15 base tray w/ 4x #6-32 PCB bosses, H1 +Y RF notch, +/-X per-stud lacing lips & +/-Y captive #8-32 ears"},
            base_fastening,
        ),
        "vented_lid": (
            lid_solid, PRIMARY_MATERIAL, COLORS["vented_lid"],
            {"kind": "printed", "spec": "Polymaker PA612-CF15 half-height (28.0 mm) inverted-print vented lid w/ 6 #6-32 barrier cells, soft-bumper ceiling pad & engraved roof"},
            lid_fastening,
        ),
    }
    for grp in (pcb_parts, hw_parts):
        for name, (wp, mat, col, meta) in grp.items():
            ordered_parts[name] = (wp, mat, col, meta, None)

    solids_map = {name: entry[0] for name, entry in ordered_parts.items()}
    check_plugins, check_problems = run_engineering_checks(solids_map, spec, p, lower_vent, top_vent, side_vent)

    rows = {}
    for name, (wp, mat, col, meta, fblock) in ordered_parts.items():
        dens = DENSITY_G_CM3.get(mat)
        if dens is None:
            raise KeyError(f"Material {mat!r} on part {name!r} missing from DENSITY_G_CM3")
        mass_g = float(wp.val().Volume()) * (dens / 1000.0)
        extra = {"fastening": fblock} if fblock is not None else {}
        rows[name] = cx.row_from_solid(wp, mass_g, mat, color=col, part=meta, who=name, **extra)

    # Purge orphaned Rev A STLs/STEPs (e.g., removed tb_j2_sig_in!) so out/ matches parts.json 1:1
    valid_names = set(solids_map.keys())
    for sub_name in ("stl", "step"):
        sub_dir = out_dir / sub_name
        if sub_dir.is_dir():
            for stale_f in sub_dir.glob(f"*.{sub_name}"):
                if stale_f.stem not in valid_names:
                    stale_f.unlink()

    tol = 0.08 if args.quick else 0.03
    ang_tol = 0.15 if args.quick else 0.08
    cx.export_solids(str(out_dir), list(solids_map.items()), stl=True, step=not args.quick, tolerance=tol, angular_tolerance=ang_tol)

    mesh_print_report, mesh_print_problems = run_mesh_printability_check(out_dir / "stl", p)
    check_plugins["printability_mesh"] = mesh_print_report
    check_problems.extend(mesh_print_problems)

    doc = cx.write_parts(str(out_dir), rows, frame=FRAME, assembly=ASSEMBLY)
    checks = cx.checks_block(check_plugins, check_problems)

    base_g = round(rows["base_tray"]["mass_g"], 2)
    lid_g = round(rows["vented_lid"]["mass_g"], 2)
    poly_tot_g = round(base_g + lid_g, 2)
    bumper_g = round(rows["silicone_ptc_bumper"]["mass_g"], 2)
    hw_g = round(sum(rows[k]["mass_g"] for k in hw_parts), 2)
    pcba_g = round(sum(rows[k]["mass_g"] for k in pcb_parts if k != "silicone_ptc_bumper"), 2)
    stud_drop = round(MOUNT_STUD_LEN_MM - (p["ear_h"] - p["hex_8_32_depth"]), 2)

    cx.write_cad_json(
        str(out_dir),
        STEM,
        checks,
        assembly=ASSEMBLY,
        pcb_interface_status=spec.get("status", "unknown"),
        material_primary={
            "material": PRIMARY_MATERIAL,
            "catalog_id": "polymaker-fiberon-pa612-cf15",
            "ul94": "HB (@ 1.5 mm, maker TDS)",
            "hdt_1p8_mpa_c": 114.0,
            "hdt_0p45_mpa_c": 175.0,
            "density_g_cm3": DENSITY_G_CM3[PRIMARY_MATERIAL],
            "approved_alternates": ["bambu-lab-bambu-filament-pc-fr", "polymaker-fiberon-pps-gf20"],
        },
        fastener_standard="US SAE Phillips #2 + 11/32 in Nut Driver ONLY (6/6 #6-32 Keystone 8191 studs, 4x #6-32x3/8 PCB, 4x #6-32x1 fleet-unified lid, 4x #8-32x3/4 captive studs — ZERO Allen keys, ZERO Phillips #1, ZERO inserts!)",
        mass_breakdown_g={
            "printed_pa612_cf15_base_tray_g": base_g,
            "printed_pa612_cf15_vented_lid_g": lid_g,
            "printed_pa612_cf15_total_g": poly_tot_g,
            "silicone_ptc_bumper_g": bumper_g,
            "sae_fasteners_and_rf_lug_g": hw_g,
            "housing_and_hardware_subtotal_g": round(poly_tot_g + bumper_g + hw_g, 2),
            "populated_pwm_amp_pcba_g": pcba_g,
            "total_flight_ready_unit_g": doc["totals"]["mass_g"],
        },
        outline_mm={
            "core_shroud_x_mm": p["out_w"],
            "core_shroud_y_mm": p["out_h"],
            "overall_x_with_pilasters_and_ledges_mm": round(2.0 * (p["lid_boss_x"] + p["lid_boss_r"]), 2),
            "overall_y_with_mounting_ears_mm": round(2.0 * p["ear_y_outer"], 2),
            "height_above_shelf_z_mm": p["z_top"],
            "mounting_stud_protrusion_below_z0_mm": stud_drop,
            "total_z_with_studs_mm": round(p["z_top"] + stud_drop, 2),
            "mounting_stud_pattern_x_mm": round(2.0 * p["ear_x"], 2),
            "mounting_stud_pattern_y_mm": round(2.0 * p["ear_y"], 2),
        },
    )

    return cx.print_summary(STEM, doc, checks)


if __name__ == "__main__":
    sys.exit(main())
