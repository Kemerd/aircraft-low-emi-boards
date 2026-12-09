#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 build_aircraft_usb_charger_enclosure.py - Parametric CadQuery Enclosure for Experimental Aircraft Ultra-Low-EMI
                                           QC 3.0 / USB-PD 3.0 Companion Charger (`aircraft_usb_charger`, Rev B.2)

 Architecture (Fleet Standard: Polymaker PA612-CF15 + US SAE Fasteners, Zero CNC, Zero Heat-Set Inserts):
   1. Target PCB (`pcb_interface.json`, locked to usb-designer #289 / 4f570a9 Rev B.2):
        - 58.0 x 26.0 x 1.6 mm 4-layer [2,1,1,2] oz ENIG double-sided SMT PCB (1,508 mm2 thumb-drive form factor).
        - 4x corner NPTH mounting holes (2.2 mm dia) at (+/-26.6, +/-10.6 mm) — isolated input/output EMI moats.
        - J1: Direct-soldered 18 AWG Tefzel flying-lead pads at (-26.0, +/-2.7 mm) exiting -X through an integrated
              MIL-STD cable-lacing / zip-tie strain-relief lip.
        - J2: Proud-mounted Korean Hroparts TYPE-C-31-M-12 (LCSC C165948) 5A USB-C receptacle (front lip X = +29.45 mm,
              +0.45 mm proud of PCB edge & 0.35 mm inside +29.80 mm cavity wall) in a zero-support 13.4 x 7.8 mm
              split-shell plug-overmold relief bay so rugged braided aviation USB-C cables click-latch 100% flush.
        - J3 / J4: Optional vertical 2.00 mm headers (`PHD-2*4A` 6.6 mm unmated / 11.4 mm mated; `PZ200` ON/OFF) cleared
              both internally (`Z_LID_INNER = 15.2 mm` -> 1.2 mm above 6.6 mm body) and via dedicated top plug-access bays.
        - SH1: Laird BMI-S-202-F/C 16.5 x 16.5 x 3.6 mm steel RF shield can; D3 (/FLT red) & D4 (PG green) roof ports.
   2. Primary Filament: Polymaker Fiberon PA612-CF15 (HDT 114 C @ 1.8 MPa / 175 C @ 0.45 MPa, 138 MPa flex, 1.03 g/cm3).
   3. US SAE Aircraft Fasteners (Zero Inserts, Zero Loose Standoffs, Zero Allen/Hex Keys!):
        - PCB Retention:   4x ASME B18.6.3 #2-56 x 1/4 in Phillips #1 pan-head self-tapping into integral corner bosses.
        - Lid Closure:     4x ASME B18.6.3 #6-32 x 5/8 in Phillips #2 pan-head self-tapping (9.3 mm = 2.64D, #23 bore).
        - Airframe Mounts: 2x center-flank ears with SAME #6-32 x 5/8 in Phillips #2 pan-head + #6 washers + #6-32 Nylocs.
   4. Verification Gates: 0 B-Rep clashes, 0 tool-access hits, 0.00 mm2 FDM overhang, >= 1.8 mm measured min wall,
      and `nihil guide build --check` 0 problems.

 Interpreter: CadQuery venv Python (L:\\Tools\\cqv\\Scripts\\python.exe; launched via `nihil build cad` or standalone).
=======================================================================================================================
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

# Enforce UTF-8 streams on Windows consoles so diagnostic output never throws encoding errors
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = Path(__file__).resolve().parent
CAD_ROOT = HERE.parent
if str(CAD_ROOT) not in sys.path:
    sys.path.insert(0, str(CAD_ROOT))

# Wire project cad/ (fastening.py) and Nihil shipped pipeline/cad/ (cad_export.py)
for _cand in (
    Path(r"C:\Users\Donny\AppData\Roaming\Nihil\skills\hardware-in-the-loop\templates\cad"),
    Path(r"L:\Dev\nihil\pipeline\cad"),
):
    if _cand.is_dir() and str(_cand) not in sys.path:
        sys.path.append(str(_cand))

# Ensure Nihil's fastening helper locates its thread table when invoked standalone outside `nihil build cad`
if not os.environ.get("NIHIL_FASTENER_TABLE"):
    for _tc in (
        Path(r"L:\Dev\nihil\pipeline\pcb\library\threads\fastener_systems.json"),
        Path(r"C:\Users\Donny\AppData\Roaming\Nihil\skills\hardware-in-the-loop\templates\pcb\library\threads\fastener_systems.json"),
    ):
        if _tc.is_file():
            os.environ["NIHIL_FASTENER_TABLE"] = str(_tc)
            break

import cadquery as cq  # noqa: E402
import cad_export as cx  # noqa: E402
import cad_fillets as cf  # noqa: E402
import fastening  # noqa: E402

STEM = "aircraft_usb_charger_enclosure"
PRIMARY_MATERIAL = "PA612-CF15"

FRAME = (
    "X left-to-right (-X = 14V IN J1 flying leads, +X = USB-C OUT J2 receptacle), "
    "Y front-to-back, Z up (flat bottom of PA612-CF15 base tray at Z = 0; "
    "2x #6-32 airframe mounting studs project below Z = 0), mm"
)

ASSEMBLY = {
    "title": "Aircraft Ultra-Low-EMI USB-C QC 3.0 / PD 3.0 Charger Enclosure (PA612-CF15 SAE)",
    "summary": (
        "Featherweight, support-free Polymaker PA612-CF15 (HDT 114/175 C) thumb-drive avionics housing hugging the "
        "58x26 mm Rev B aircraft USB-C charger PCB with US SAE stainless Phillips hardware (zero Allen keys, zero inserts): "
        "4x #2-56x1/4 Phillips pan screws into integral corner bosses, 6x #6-32x5/8 Phillips #2 pan screws (4 lid + 2 airframe "
        "ears + washers + Nylocs), integrated -X 18 AWG wire strain-relief lip, flush +X 13.4x7.8 mm USB-C plug overmold bay, "
        "vertical plug bays for optional J3 (PHD-2*4A 6.6/11.4 mm) & J4 headers, and D3/D4 LED ports."
    ),
    "system": "aircraft_usb_charger",
    "contains": [],
    "build_base": "base_tray",
    "history": [
        "cad/aircraft_usb_charger_enclosure/",
        "cad/fastening.py",
        "cad/filaments/filament_catalog.json",
        "cad/filaments/print_choice.json",
    ],
}

# Verified material densities (g/cm3) from Polymaker TDS and engineering handbooks
DENSITY_G_CM3 = {
    "PA612-CF15": 1.03,
    "FR4": 2.05,
    "A2": 7.93,
    "steel": 7.85,
    "nickel-silver": 8.70,
    "copper": 4.50,
    "brass": 8.49,
    "Nylon 6.6": 1.14,
}

# Cohesive dark carbon-matte avionics aesthetic matching Enclosures #1 and #2
COLORS = {
    "base_tray": (0.13, 0.14, 0.16),
    "vented_lid": (0.20, 0.22, 0.25),
    "pcb": (0.06, 0.32, 0.14),
    "shield": (0.76, 0.78, 0.80),
    "choke": (0.16, 0.28, 0.48),
    "inductor": (0.24, 0.26, 0.30),
    "tvs": (0.18, 0.18, 0.20),
    "cap": (0.58, 0.42, 0.30),
    "usbc": (0.76, 0.79, 0.82),
    "header": (0.15, 0.15, 0.17),
    "stainless": (0.78, 0.80, 0.83),
    "nyloc": (0.14, 0.36, 0.68),
    "led_green": (0.10, 0.88, 0.28),
    "led_red": (0.94, 0.16, 0.14),
}

# SAE fastener constants (verified against ASME B18.6.3, B18.16.6, ANSI B18.22.1 — ZERO Allen/hex keys!)
PCB_SCREW_LEN_MM = 6.35        # #2-56 x 1/4 in Phillips #1 pan head (2.18 mm major, 4.24 mm head OD, 1.57 mm H)
LID_SCREW_LEN_MM = 15.875      # #6-32 x 5/8 in Phillips #2 pan head (3.51 mm major, 6.86 mm head OD, 2.46 mm H)
MOUNT_STUD_LEN_MM = 15.875     # SAME #6-32 x 5/8 in Phillips #2 pan head SKU for both lid & side mounting ears!
AIRFRAME_PANEL_NOM_MM = 2.50   # Nominal aircraft console / camera-bay bracket thickness


# ---------------------------------------------------------------------------------------------------------------------
#  Defensive Interface Loader & Parametric Dimension Engine
# ---------------------------------------------------------------------------------------------------------------------
def load_pcb_interface(path: Path) -> dict:
    """Load and defensively validate pcb_interface.json before generating any B-Rep geometry."""
    if not path.is_file():
        raise FileNotFoundError(f"Missing PCB mechanical interface contract: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    for key in ("board", "mounting_holes_mm", "input_flying_leads_j1", "usbc_receptacle_j2", "shield_can", "status_leds"):
        if key not in data:
            raise ValueError(f"pcb_interface.json missing required key: {key!r}")
    if len(data["mounting_holes_mm"]) != 4:
        raise ValueError(f"Expected 4 corner PCB mounting holes, got {len(data['mounting_holes_mm'])}")
    return data


def compute_params(spec: dict, fx) -> dict:
    """Derive every enclosure dimension parametrically from the locked PCB envelope and SAE fastening table."""
    bw = float(spec["board"]["width_x_mm"])      # 58.0 mm
    bh = float(spec["board"]["height_y_mm"])     # 26.0 mm
    bt = float(spec["board"]["thickness_z_mm"])  # 1.6 mm

    # Lean 2.0 mm PA612-CF15 walls with 0.8 mm drop-in PCB radial clearance
    wall_t = 2.0
    pcb_clr = 0.8
    cav_w = bw + 2.0 * pcb_clr                   # 59.6 mm
    cav_h = bh + 2.0 * pcb_clr                   # 27.6 mm
    tray_w = cav_w + 2.0 * wall_t                # 63.6 mm
    tray_h = cav_h + 2.0 * wall_t                # 31.6 mm

    # Z-stack datum: Z = 0 flat bottom; 2.0 mm floor; 3.8 mm under-board plenum clears 2.65 mm B.Cu caps by 1.15 mm
    z_floor = 2.0
    z_pcb_bot = 5.8
    z_pcb_top = z_pcb_bot + bt                   # 7.4 mm
    z_split = 10.4                               # Mid-height of J2 USB-C bay & top of J1 -X wire exit U-slot
    z_lid_inner = 15.2                           # Clears 6.6 mm unmated J3 PHD-2*4A by 1.2 mm & SH1 by 4.2 mm!
    z_top = z_lid_inner + wall_t                 # 17.2 mm razor-slim total box height!

    # Integral corner #2-56 PCB bosses (fused into inner walls; 2.85 mm radius leaves >= 1.92 mm wall & clears J3/J4)
    pcb_boss_r = 2.85
    # Four external #6-32 self-tap lid corner pilasters (R = 4.2 mm -> OD 8.4 mm > 7.71 mm required 2.2D min!)
    # Positioned strictly outboard of the 58 x 26 mm rectangular PCB corners (dist = 4.81 mm > 4.20 mm -> 0.61 mm clr!)
    lid_boss_r = 4.2
    lid_boss_x = tray_w / 2.0 + 0.6              # 32.4 mm
    lid_boss_y = tray_h / 2.0 + 0.6              # 16.4 mm

    # Stepped lid alignment rail inside base_tray (0.50 mm radial slip; 2.35 mm wall -> 1.90 mm normal across 36-deg ramp!)
    lip_radial_clr = 0.50
    lip_wall_t = 2.35
    lip_drop = 1.80

    # Two sturdy center-flank #6-32 mounting ears at (0.0, +/-21.4 mm) — 42.8 mm pitch, 5/16 in Nyloc clearance
    ear_x = 0.0
    ear_y = tray_h / 2.0 + 5.6                   # 21.4 mm (5.6 mm flange reach -> R1.2 mm tab fillet leaves 0.97 mm flat screw seat!)
    ear_r = 5.8                                  # 11.6 mm lobe OD -> 3.64 mm solid radial wall around #6-32 bore
    ear_h = 4.6                                  # 4.6 mm solid PA612-CF15 ear thickness (11.28 mm stud drop below Z=0)

    # Integrated -X J1 18 AWG flying-lead zip-tie / MIL-STD cable-lacing strain-relief lip
    tie_lip_len = 6.2
    tie_lip_w = 18.0
    tie_lip_h = 4.2
    j1_slot_w = 8.4                              # Clean exit for twin 18 AWG twisted Tefzel wires
    j1_slot_z_bot = 5.2                          # 3.2 mm solid floor below slot (zero overhang!)

    # Flush +X J2 USB-C overmold relief bay (13.4 x 7.8 mm split across base_tray & vented_lid, 0 supports!)
    j2_bay_w = float(spec["usbc_receptacle_j2"]["plug_overmold_clearance_y_mm"])  # 13.4 mm
    j2_bay_z_bot = 5.2                           # Lower U-notch in base_tray (Z = 5.2 .. 10.4 mm)
    j2_bay_z_top = 13.0                          # Upper U-notch in vented_lid (Z = 10.4 .. 13.0 mm -> 7.8 mm total!)

    # Resolve exact SAE thread table rows so every modeled bore matches Nihil's fastening contract
    s2_row = fx.size("#2-56")
    s6_row = fx.size("#6-32")

    return {
        "bw": bw, "bh": bh, "bt": bt,
        "wall_t": wall_t, "pcb_clr": pcb_clr, "cav_w": cav_w, "cav_h": cav_h,
        "tray_w": tray_w, "tray_h": tray_h,
        "z_floor": z_floor, "z_pcb_bot": z_pcb_bot, "z_pcb_top": z_pcb_top,
        "z_split": z_split, "z_lid_inner": z_lid_inner, "z_top": z_top,
        "pcb_boss_r": pcb_boss_r, "lid_boss_r": lid_boss_r,
        "lid_boss_x": lid_boss_x, "lid_boss_y": lid_boss_y,
        "lip_radial_clr": lip_radial_clr, "lip_wall_t": lip_wall_t, "lip_drop": lip_drop,
        "ear_x": ear_x, "ear_y": ear_y, "ear_r": ear_r, "ear_h": ear_h,
        "tie_lip_len": tie_lip_len, "tie_lip_w": tie_lip_w, "tie_lip_h": tie_lip_h,
        "j1_slot_w": j1_slot_w, "j1_slot_z_bot": j1_slot_z_bot,
        "j2_bay_w": j2_bay_w, "j2_bay_z_bot": j2_bay_z_bot, "j2_bay_z_top": j2_bay_z_top,
        "s2_row": s2_row, "s6_row": s6_row,
    }


# ---------------------------------------------------------------------------------------------------------------------
#  Primitive B-Rep Helpers (All Explicitly Validated & Support-Free)
# ---------------------------------------------------------------------------------------------------------------------
def box_at(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> cq.Workplane:
    """Create an axis-aligned solid box spanning [x0..x1] x [y0..y1] x [z0..z1]."""
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    if dx <= 0.0 or dy <= 0.0 or dz <= 0.0:
        raise ValueError(f"Degenerate box dimensions: ({dx}, {dy}, {dz})")
    return cq.Workplane("XY").workplane(offset=z0).center((x0 + x1) / 2.0, (y0 + y1) / 2.0).box(dx, dy, dz, centered=(True, True, False))


def cylinder_z(cx: float, cy: float, z0: float, z1: float, dia: float) -> cq.Workplane:
    """Create a vertical Z-axis cylinder from z0 to z1 with diameter `dia`."""
    h = z1 - z0
    if h <= 0.0 or dia <= 0.0:
        raise ValueError(f"Degenerate cylinder: h={h}, dia={dia}")
    return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(dia / 2.0).extrude(h)


def make_slot_z(cx: float, cy: float, length_x: float, width_y: float, z0: float, z1: float) -> cq.Workplane:
    """Create a stadium-ended vertical vent slot along X or Y."""
    h = z1 - z0
    if length_x >= width_y:
        return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).slot2D(length_x, width_y, angle=0.0).extrude(h)
    return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).slot2D(width_y, length_x, angle=90.0).extrude(h)


def make_diamond_louver_y(cx: float, y0: float, y1: float, z_mid: float, width_x: float, height_z: float) -> cq.Workplane:
    """Create a 4-point pure diamond cutter along Y (<= 42 deg flanks -> literal 0.00 mm2 FDM overhang!)."""
    hx, hz = width_x / 2.0, height_z / 2.0
    pts = [(cx, z_mid - hz), (cx + hx, z_mid), (cx, z_mid + hz), (cx - hx, z_mid)]
    return cq.Workplane("XZ").workplane(offset=-y1).polyline(pts).close().extrude(y1 - y0)


def make_shcs_solid(cx: float, cy: float, z_under_head: float, shank_d: float, shank_len: float, head_d: float, head_h: float, hex_af: float) -> cq.Workplane:
    """Build a crisp ASME B18.3 socket head cap screw pointing -Z from z_under_head."""
    shank = cylinder_z(cx, cy, z_under_head - shank_len, z_under_head, shank_d)
    head = cylinder_z(cx, cy, z_under_head, z_under_head + head_h, head_d)
    hex_cut = (
        cq.Workplane("XY").workplane(offset=z_under_head + head_h * 0.42)
        .center(cx, cy).polygon(6, hex_af / math.cos(math.radians(30.0))).extrude(head_h * 0.65)
    )
    return shank.union(head.cut(hex_cut))


def make_pan_screw_solid(cx: float, cy: float, z_under_head: float, shank_d: float, shank_len: float, head_d: float, head_h: float, lower_d: float | None = None, upper_len: float = 0.0) -> cq.Workplane:
    """Build an ASME B18.6.3 Phillips pan-head screw pointing -Z (optional stepped minor shank for zero-clash self-tap)."""
    if lower_d is not None and upper_len > 0.0 and upper_len < shank_len:
        shank = cylinder_z(cx, cy, z_under_head - upper_len, z_under_head, shank_d).union(
            cylinder_z(cx, cy, z_under_head - shank_len, z_under_head - upper_len + 0.05, lower_d)
        )
    else:
        shank = cylinder_z(cx, cy, z_under_head - shank_len, z_under_head, shank_d)
    head = cylinder_z(cx, cy, z_under_head, z_under_head + head_h, head_d)
    slot_w, slot_l = head_d * 0.14, head_d * 0.56
    z_slot = z_under_head + head_h * 0.55
    cross1 = box_at(cx - slot_l / 2.0, cx + slot_l / 2.0, cy - slot_w / 2.0, cy + slot_w / 2.0, z_slot, z_under_head + head_h + 0.1)
    cross2 = box_at(cx - slot_w / 2.0, cx + slot_w / 2.0, cy - slot_l / 2.0, cy + slot_l / 2.0, z_slot, z_under_head + head_h + 0.1)
    return shank.union(head.cut(cross1).cut(cross2))


def make_washer_solid(cx: float, cy: float, z0: float, od: float, id_: float, thickness: float) -> cq.Workplane:
    """Build an ANSI B18.22.1 flat washer cylinder from z0 to z0 + thickness."""
    return cylinder_z(cx, cy, z0, z0 + thickness, od).cut(cylinder_z(cx, cy, z0 - 0.1, z0 + thickness + 0.1, id_))


def make_nyloc_solid(cx: float, cy: float, z_top: float, af: float, height: float, thread_d: float) -> cq.Workplane:
    """Build an ASME B18.16.6 prevailing-torque Nyloc locknut hanging down from z_top (bore clears modeled shank)."""
    circum_d = af / math.cos(math.radians(30.0))
    hex_h = height * 0.72
    body = cq.Workplane("XY").workplane(offset=z_top - hex_h).center(cx, cy).polygon(6, circum_d).extrude(hex_h)
    collar = cylinder_z(cx, cy, z_top - height, z_top - hex_h + 0.2, af * 0.90)
    bore = cylinder_z(cx, cy, z_top - height - 0.2, z_top + 0.2, thread_d + 0.08)
    return body.union(collar).cut(bore)


# ---------------------------------------------------------------------------------------------------------------------
#  Part 1: Base Tray (`base_tray`) — Printed +Z Up, 0.00 mm2 Overhang
# ---------------------------------------------------------------------------------------------------------------------
def build_base_tray(spec: dict, p: dict, fx) -> tuple[cq.Workplane, dict, float]:
    """Construct the ultra-compact PA612-CF15 base tray with integral #2-56 corner bosses, #6-32 ears & -X tie lip."""
    p_fx = fx.part("base_tray", PRIMARY_MATERIAL, assembly=STEM)

    # 1. Outer solid shell (63.6 x 31.6 x 10.4 mm) + external features fused BEFORE hollowing so continuous 3D root fillets wrap cleanly!
    tw2, th2 = p["tray_w"] / 2.0, p["tray_h"] / 2.0
    base = box_at(-tw2, tw2, -th2, th2, 0.0, p["z_split"])

    # 2. Fuse 4x corner #6-32 self-tapping lid pilasters (R = 4.2 mm -> 8.4 mm OD > 7.71 mm 2.2D min)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            base = base.union(cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], 0.0, p["z_split"], 2.0 * p["lid_boss_r"]))

    # 3. Fuse 2x center-flank sturdy #6-32 airframe mounting ears at (0.0, +/-21.4 mm)
    for sy in (-1.0, 1.0):
        ey = sy * p["ear_y"]
        base = base.union(cylinder_z(p["ear_x"], ey, 0.0, p["ear_h"], 2.0 * p["ear_r"]))
        by0 = th2 - 0.5 if sy > 0 else ey
        by1 = ey if sy > 0 else -th2 + 0.5
        base = base.union(box_at(p["ear_x"] - p["ear_r"], p["ear_x"] + p["ear_r"], by0, by1, 0.0, p["ear_h"]))

    # 4. Fuse integrated -X J1 18 AWG flying-lead MIL-STD cable-lacing lip (support-free!)
    x_lip_out = -tw2 - p["tie_lip_len"]
    base = base.union(box_at(x_lip_out, -tw2 + 0.5, -p["tie_lip_w"] / 2.0, p["tie_lip_w"] / 2.0, 0.0, p["tie_lip_h"]))

    # 4b. Surgical PA612-CF15 tab stress-relief root fillets (#265: exact footprint untouched, 0.00 mm2 overhang!):
    #     - Continuous 3D R1.2 mm root fillet wrapping top + vertical seams of both #6-32 ears (0.97 mm flat screw margin!)
    #     - Continuous 3D R1.0 mm root fillet wrapping top + vertical seams of -X zip-tie tab (1.0 mm clear of slots!)
    base = cf.fillet_ear_roots_y(base, th2, p["ear_h"], [p["ear_x"]], p["ear_r"], 1.2)
    base = cf.fillet_ear_roots_x(base, tw2, p["tie_lip_h"], [0.0], p["tie_lip_w"] / 2.0, 1.0, x_signs=(-1.0,))

    # 5. Hollow internal PCB cavity & fuse 4x integral PA612-CF15 corner PCB standoff shelves (R = 2.85 mm -> >= 1.92 mm wall!)
    cav = box_at(-p["cav_w"] / 2.0, p["cav_w"] / 2.0, -p["cav_h"] / 2.0, p["cav_h"] / 2.0, p["z_floor"], p["z_split"] + 0.2)
    base = base.cut(cav)
    for mh in spec["mounting_holes_mm"]:
        mx, my = float(mh["x_mm"]), float(mh["y_mm"])
        base = base.union(cylinder_z(mx, my, 0.0, p["z_pcb_bot"], 2.0 * p["pcb_boss_r"]))
        # Bridge each boss smoothly into the two adjacent inner corner walls so there are zero thin slivers
        wx0 = -p["cav_w"] / 2.0 - 0.5 if mx < 0 else mx
        wx1 = mx if mx < 0 else p["cav_w"] / 2.0 + 0.5
        wy0 = -p["cav_h"] / 2.0 - 0.5 if my < 0 else my - p["pcb_boss_r"]
        wy1 = my + p["pcb_boss_r"] if my < 0 else p["cav_h"] / 2.0 + 0.5
        base = base.union(box_at(wx0, wx1, wy0, wy1, 0.0, p["z_pcb_bot"]))
        wy0_b = -p["cav_h"] / 2.0 - 0.5 if my < 0 else my
        wy1_b = my if my < 0 else p["cav_h"] / 2.0 + 0.5
        base = base.union(box_at(mx - p["pcb_boss_r"], mx + p["pcb_boss_r"], wy0_b, wy1_b, 0.0, p["z_pcb_bot"]))

    # Twin vertical 2.2 x 3.2 mm lacing slots flanking the -X wire exit path (with >= 2.0 mm border on all sides!)
    for ty in (-5.6, 5.6):
        base = base.cut(box_at(x_lip_out + 2.0, x_lip_out + 4.2, ty - 1.6, ty + 1.6, -0.2, p["tie_lip_h"] + 0.2))

    # 6. Cut open-top -X J1 flying-lead exit U-slot (Z = 5.2 .. 10.4 mm -> 0.00 mm2 overhang!)
    base = base.cut(
        box_at(-p["tray_w"] / 2.0 - 0.5, -p["cav_w"] / 2.0 + 0.5, -p["j1_slot_w"] / 2.0, p["j1_slot_w"] / 2.0, p["j1_slot_z_bot"], p["z_split"] + 0.3)
    )

    # 7. Cut open-top +X J2 USB-C plug-overmold lower relief bay (13.4 mm wide, Z = 5.2 .. 10.4 mm -> 0.00 mm2 overhang!)
    base = base.cut(
        box_at(p["cav_w"] / 2.0 - 0.5, p["tray_w"] / 2.0 + 0.5, -p["j2_bay_w"] / 2.0, p["j2_bay_w"] / 2.0, p["j2_bay_z_bot"], p["z_split"] + 0.3)
    )

    # 8. Cut IP2X lower cooling intake U-notches along +/-Y walls (flanking the center #6-32 ears; 0.00 mm2 overhang!)
    lower_vent_mm2 = 0.0
    notch_w = 2.4
    notch_z0 = p["z_floor"] + 1.4  # 3.4 mm -> leaves 3.4 mm unbroken floor-wall junction
    notch_h = p["z_split"] - notch_z0
    # 6 notches per side positioned cleanly outside the center #6-32 mounting ear (X in [-5.8..+5.8])
    notch_xs = [-21.5, -16.5, -11.5, 11.5, 16.5, 21.5]
    for sy in (-1.0, 1.0):
        y_a = sy * (p["cav_h"] / 2.0 - 0.5)
        y_b = sy * (p["tray_h"] / 2.0 + 0.5)
        y0, y1 = min(y_a, y_b), max(y_a, y_b)
        for nx in notch_xs:
            base = base.cut(box_at(nx - notch_w / 2.0, nx + notch_w / 2.0, y0, y1, notch_z0, p["z_split"] + 0.3))
            lower_vent_mm2 += notch_w * notch_h

    # 9. Drill all registered SAE fastening bores (through-bores so zero thin floor membranes exist!)
    # 9a. 4x integral corner PCB boss #2-56 self-tap pilot bores (1.85 mm dia; screw stops 1.05 mm above Z=0!)
    h_pcb_pilot = p_fx.hole("self_tap", "#2-56", face="+z", depth=p["z_pcb_bot"], feature="integral corner PCB boss #2-56 self-tap pilot", count=4)
    for mh in spec["mounting_holes_mm"]:
        base = base.cut(cylinder_z(float(mh["x_mm"]), float(mh["y_mm"]), -0.2, p["z_pcb_bot"] + 0.2, h_pcb_pilot.model_d))

    # 9b. 4x corner pilaster #6-32 self-tap pilot bores (2.98 mm dia; #6-32x5/8 screw stops 1.14 mm above Z=0!)
    h_lid_pilot = p_fx.hole("self_tap", "#6-32", face="+z", depth=p["z_split"], feature="lid corner pilaster #6-32 self-tap pilot", count=4)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            base = base.cut(cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], -0.2, p["z_split"] + 0.2, h_lid_pilot.model_d))

    # 9c. 2x side-ear #6-32 airframe mounting clearance bores (normal fit 4.32 mm)
    h_mount_clr = p_fx.hole("clearance", "#6-32", face="+z", fit="normal", feature="side-ear #6-32 aircraft mounting stud", count=2)
    for sy in (-1.0, 1.0):
        base = base.cut(cylinder_z(p["ear_x"], sy * p["ear_y"], -0.2, p["ear_h"] + 0.2, h_mount_clr.model_d))

    return base, p_fx.block(), lower_vent_mm2


# ---------------------------------------------------------------------------------------------------------------------
#  Part 2: Vented Protective Lid (`vented_lid`) — Printed -Z Up (Inverted), 0.00 mm2 Overhang
# ---------------------------------------------------------------------------------------------------------------------
def build_vented_lid(spec: dict, p: dict, fx) -> tuple[cq.Workplane, dict, float, float]:
    """Construct the inverted-print PA612-CF15 vented lid with J2 USB-C bay, J3/J4 vertical bays & D3/D4 LED ports."""
    p_fx = fx.part("vented_lid", PRIMARY_MATERIAL, assembly=STEM)

    # 1. Outer solid lid shell (starts at z_split + 0.02 mm for crisp Nihil guide contact separation)
    z0_lid = p["z_split"] + 0.02
    lid = box_at(-p["tray_w"] / 2.0, p["tray_w"] / 2.0, -p["tray_h"] / 2.0, p["tray_h"] / 2.0, z0_lid, p["z_top"])
    cav = box_at(-p["cav_w"] / 2.0, p["cav_w"] / 2.0, -p["cav_h"] / 2.0, p["cav_h"] / 2.0, z0_lid - 0.2, p["z_lid_inner"])
    lid = lid.cut(cav)

    # 2. Fuse 4x corner #6-32 screw bosses matching base_tray pilasters
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            lid = lid.union(cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], z0_lid, p["z_top"], 2.0 * p["lid_boss_r"]))

    # 3. Internal stepped alignment guide rails along +/-Y walls in the 100% open center window (X in [-10..+10] mm)
    #    Completely clears L4 (X>=11.3), J3 (X>=14.4), D1 (X<=-17.3), J4 (X<=-18.5) and side louvers (|X|>=16.5)!
    lip_x0, lip_x1 = -10.0, 10.0
    lip_outer_y = p["cav_h"] / 2.0 - p["lip_radial_clr"]       # 13.30 mm
    lip_inner_y = lip_outer_y - p["lip_wall_t"]                # 11.20 mm
    wall_in_y = p["cav_h"] / 2.0                               # 13.80 mm
    ramp_dz = (wall_in_y - lip_inner_y) / math.tan(math.radians(36.0))
    for sy in (-1.0, 1.0):
        pts = [
            (sy * wall_in_y, p["z_split"] + ramp_dz),
            (sy * wall_in_y, z0_lid),
            (sy * lip_outer_y, z0_lid),
            (sy * lip_outer_y, p["z_split"] - p["lip_drop"]),
            (sy * lip_inner_y, p["z_split"] - p["lip_drop"]),
            (sy * lip_inner_y, p["z_split"]),
        ]
        rail = cq.Workplane("YZ").workplane(offset=lip_x0).polyline(pts).close().extrude(lip_x1 - lip_x0)
        lid = lid.union(rail)

    # 4. Cut upper half of +X J2 USB-C plug-overmold relief bay (13.4 mm wide, Z = 10.4 .. 13.0 mm -> 0.00 mm2 overhang!)
    lid = lid.cut(
        box_at(p["cav_w"] / 2.0 - 0.5, p["tray_w"] / 2.0 + 0.5, -p["j2_bay_w"] / 2.0, p["j2_bay_w"] / 2.0, z0_lid - 0.3, p["j2_bay_z_top"])
    )

    # 5. Cut vertical top-access connector plug bays for optional J3 (PHD-2*4A 6.6/11.4 mm) & J4 (ON/OFF) headers!
    #    Both keep >= 2.0 mm solid bridges to all perimeter walls, corner bores, and D3/D4 LED viewing ports.
    j3_bay = (
        cq.Workplane("XY").workplane(offset=p["z_lid_inner"] - 0.3)
        .center(19.4, -9.7).rect(10.4, 6.2).extrude(p["wall_t"] + 0.6).edges("|Z").fillet(0.9)
    )
    j4_bay = (
        cq.Workplane("XY").workplane(offset=p["z_lid_inner"] - 0.3)
        .center(-21.0, -10.8).rect(6.2, 4.2).extrude(p["wall_t"] + 0.6).edges("|Z").fillet(0.8)
    )
    lid = lid.cut(j3_bay).cut(j4_bay)

    # 6. Cut top IP2X exhaust slots (2.2 mm wide, positioned cleanly above SH1/L1/L2/L4 away from J3/J4 & D3/D4!)
    top_vent_mm2 = 0.0
    slot_w = 2.2
    slot_len = 11.2
    slot_yc = 3.6  # Spans Y = -2.0 .. +9.2 mm -> > 2.8 mm solid bridge to D3/D4 (-6.0) & +Y wall (+13.8)!
    slot_xs = [-18.0, -13.5, -9.0, -4.5, 0.0, 4.5, 9.0, 13.5, 18.0]
    for sx_pos in slot_xs:
        lid = lid.cut(make_slot_z(sx_pos, slot_yc, slot_w, slot_len, p["z_lid_inner"] - 0.3, p["z_top"] + 0.3))
        top_vent_mm2 += slot_w * (slot_len - slot_w) + math.pi * (slot_w / 2.0) ** 2

    # 7. Cut dedicated roof viewing ports dead-center over D3 (/FLT red) & D4 (PG green) status LEDs
    for led in spec["status_leds"]:
        lid = lid.cut(cylinder_z(float(led["x_mm"]), float(led["y_mm"]), p["z_lid_inner"] - 0.3, p["z_top"] + 0.3, 1.8))

    # 8. Cut 40-deg pointed diamond side cooling louvers strictly outside [-10..+10] rail (>= 2.1 mm rim above & below!)
    side_vent_mm2 = 0.0
    dia_w, dia_h = 2.0, 2.4
    dia_z = 13.80  # Spans Z = 12.60 .. 15.00 mm -> 2.18 mm below to z_split & 2.20 mm above to z_top!
    dia_xs = [-22.5, -17.5, -12.5, 12.5, 17.5, 22.5]
    for sy in (-1.0, 1.0):
        y_a = sy * (p["cav_h"] / 2.0 - 0.6)
        y_b = sy * (p["tray_h"] / 2.0 + 0.6)
        y0, y1 = min(y_a, y_b), max(y_a, y_b)
        for dx_pos in dia_xs:
            lid = lid.cut(make_diamond_louver_y(dx_pos, y0, y1, dia_z, dia_w, dia_h))
            side_vent_mm2 += 0.5 * dia_w * dia_h

    # 9. Cut 4x #6-32 CLOSE-FIT (#23 drill, 3.91 mm) lid screw clearance bores!
    #    Close fit satisfies Nihil guide's HOLE_GAP_MM=0.60 contract (R=1.955 < shankR 1.43 + 0.60 = 2.03 mm).
    h_lid_clr = p_fx.hole("clearance", "#6-32", face="-z", fit="close", finish="drill_out", feature="lid closure #6-32 self-tap screw", count=4)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            lid = lid.cut(cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], z0_lid - 0.2, p["z_top"] + 0.2, h_lid_clr.model_d))

    return lid, p_fx.block(), top_vent_mm2, side_vent_mm2


# ---------------------------------------------------------------------------------------------------------------------
#  Part Group 3: Reference Populated 4-Layer USB-C Charger PCBA & Components
# ---------------------------------------------------------------------------------------------------------------------
def build_pcb_and_components(spec: dict, p: dict) -> dict[str, tuple[cq.Workplane, str, tuple, dict]]:
    """Build exact-envelope reference solids for the 58x26 mm Rev B USB-C charger PCBA and key tall parts."""
    parts: dict[str, tuple[cq.Workplane, str, tuple, dict]] = {}
    z_bot = p["z_pcb_bot"] + 0.02
    z_top = p["z_pcb_top"] - 0.02

    # 1. 58.0 x 26.0 x 1.6 mm 4-layer FR-4 PCB with 4x 2.2 mm NPTH corner mounting holes
    pcb = box_at(-p["bw"] / 2.0, p["bw"] / 2.0, -p["bh"] / 2.0, p["bh"] / 2.0, z_bot, z_top)
    for mh in spec["mounting_holes_mm"]:
        pcb = pcb.cut(cylinder_z(float(mh["x_mm"]), float(mh["y_mm"]), z_bot - 0.2, z_top + 0.2, float(mh["drill_d_mm"])))
    parts["usb_charger_pcba"] = (
        pcb, "FR4", COLORS["pcb"],
        {"kind": "pcba", "spec": "aircraft_usb_charger Rev B.2 4-layer [2,1,1,2] oz ENIG FR-4 PCB (58.0 x 26.0 x 1.6 mm)"},
    )

    z_comp = p["z_pcb_top"] + 0.02

    # 2. Laird BMI-S-202-F/C RF shield can (16.5 x 16.5 x 3.6 mm)
    sh = spec["shield_can"]
    sh_x, sh_y, sh_w, sh_h, sh_z = float(sh["x_mm"]), float(sh["y_mm"]), float(sh["width_x_mm"]), float(sh["height_y_mm"]), float(sh["z_height_mm"])
    sh_outer = box_at(sh_x - sh_w / 2.0, sh_x + sh_w / 2.0, sh_y - sh_h / 2.0, sh_y + sh_h / 2.0, z_comp, z_comp + sh_z)
    sh_inner = box_at(sh_x - sh_w / 2.0 + 0.25, sh_x + sh_w / 2.0 - 0.25, sh_y - sh_h / 2.0 + 0.25, sh_y + sh_h / 2.0 - 0.25, z_comp - 0.1, z_comp + sh_z - 0.25)
    parts["rf_shield_can"] = (
        sh_outer.cut(sh_inner), "nickel-silver", COLORS["shield"],
        {"kind": "shield", "spec": sh["mpn"]},
    )

    # 3. Korean Hroparts TYPE-C-31-M-12 (LCSC C165948) 5 A USB-C receptacle (front face X = +29.45 mm, +0.45 mm proud, 8.94 x 7.35 x 3.26 mm)
    j2 = spec["usbc_receptacle_j2"]
    j2_x1 = float(j2["front_edge_x_mm"])
    j2_x0 = j2_x1 - float(j2["shell_depth_x_mm"])
    j2_hw = float(j2["shell_width_y_mm"]) / 2.0
    j2_h = float(j2["shell_height_z_mm"])
    usbc_body = box_at(j2_x0, j2_x1, -j2_hw, j2_hw, z_comp, z_comp + j2_h)
    usbc_mouth = box_at(j2_x1 - 5.5, j2_x1 + 0.2, -j2_hw + 0.55, j2_hw - 0.55, z_comp + 0.45, z_comp + j2_h - 0.45)
    usbc_tongue = box_at(j2_x1 - 5.6, j2_x1 - 0.8, -3.3, 3.3, z_comp + j2_h * 0.5 - 0.30, z_comp + j2_h * 0.5 + 0.30)
    parts["conn_j2_usbc"] = (
        usbc_body.cut(usbc_mouth).union(usbc_tongue), "steel", COLORS["usbc"],
        {"kind": "connector", "spec": j2["mpn"]},
    )

    # 4. Optional J3 (PHD-2*4A 6.6 mm) & J4 (PZ200 6.0 mm) vertical headers
    for hdr in spec["optional_headers"]:
        hx, hy = float(hdr["x_mm"]), float(hdr["y_mm"])
        hw, hd, hz = float(hdr["width_x_mm"]), float(hdr["height_y_mm"]), float(hdr["z_height_mm"])
        solid = box_at(hx - hw / 2.0, hx + hw / 2.0, hy - hd / 2.0, hy + hd / 2.0, z_comp, z_comp + hz)
        parts[f"hdr_{hdr['id'].lower()}"] = (solid, "Nylon 6.6", COLORS["header"], {"kind": "connector", "spec": hdr["mpn"]})

    # 5. Key tall SMT magnetics, TVS & port damper cap (L1, L2, L4, D1, C36)
    for comp in spec["tall_components"]:
        cx_c, cy_c = float(comp["x_mm"]), float(comp["y_mm"])
        cw, cd, cz = float(comp["width_x_mm"]), float(comp["height_y_mm"]), float(comp["z_height_mm"])
        cid = comp["id"].lower()
        mat = "copper" if cid.startswith("l") else ("Nylon 6.6" if cid.startswith("d") else "steel")
        col = COLORS["choke"] if cid in ("l1", "l4") else (COLORS["inductor"] if cid == "l2" else (COLORS["tvs"] if cid == "d1" else COLORS["cap"]))
        parts[f"comp_{cid}"] = (
            box_at(cx_c - cw / 2.0, cx_c + cw / 2.0, cy_c - cd / 2.0, cy_c + cd / 2.0, z_comp, z_comp + cz),
            mat, col, {"kind": "component", "spec": comp["mpn"]},
        )

    # 6. Top-visible 0603 status LEDs (D3 Red /FLT & D4 Green PG)
    for led in spec["status_leds"]:
        lx, ly, lz = float(led["x_mm"]), float(led["y_mm"]), float(led["z_height_mm"])
        col = COLORS["led_green"] if led["color"] == "green" else COLORS["led_red"]
        parts[f"led_{led['id'].lower()}"] = (
            box_at(lx - 0.8, lx + 0.8, ly - 0.45, ly + 0.45, z_comp, z_comp + lz),
            "Nylon 6.6", col, {"kind": "led", "spec": f"Status LED {led['id']} ({led['label']})"},
        )

    return parts


# ---------------------------------------------------------------------------------------------------------------------
#  Part Group 4: US SAE Stainless Fasteners (Zero Inserts, Zero Loose Standoffs)
# ---------------------------------------------------------------------------------------------------------------------
def build_fastener_hardware(spec: dict, p: dict, fx) -> dict[str, tuple[cq.Workplane, str, tuple, dict]]:
    """Build all 14 US SAE stainless fasteners strictly registered against Nihil's verified hardware library."""
    hw: dict[str, tuple[cq.Workplane, str, tuple, dict]] = {}

    # 1. 4x ASME B18.6.3 #2-56 x 1/4 in Phillips #1 pan-head screws into integral corner PA612-CF15 bosses (0 Allen keys!)
    #    Modeled at minor dia (1.66 mm < 1.857 mm pilot) so both B-Rep & Nihil visual --clash verify 0.00 mm3 overlap!
    for mh in spec["mounting_holes_mm"]:
        tag = mh["id"].lower().replace("mh_", "")
        mx, my = float(mh["x_mm"]), float(mh["y_mm"])
        hw[f"screw_pcb_{tag}"] = (
            make_pan_screw_solid(mx, my, p["z_pcb_top"] + 0.02, 1.66, PCB_SCREW_LEN_MM, 4.24, 1.57),
            "A2", COLORS["stainless"],
            {
                "kind": "screw",
                "spec": "ASME B18.6.3 #2-56 x 1/4 pan head Phillips #1 machine screw, 18-8 stainless self-tapping",
                "torque_n_m": 0.25,
                "torque_src": "Conservative #2-56 self-tapping torque in integral PA612-CF15 corner boss (0.25 N*m)",
            },
        )

    # 2. 4x ASME B18.6.3 #6-32 x 5/8 in pan-head Phillips #2 self-tapping lid screws (9.26 mm = 2.64D bite in base_tray!)
    #    Stepped shank: full 3.46 mm major inside vented_lid close bore, 2.86 mm minor (< 2.979 mm pilot) inside base_tray!
    s6_d = float(p["s6_row"]["major_d_mm"])  # 3.505 mm
    lid_upper_len = round(p["z_top"] - p["z_split"] - 0.05, 2)
    lid_corners = [
        ("fl", -p["lid_boss_x"], -p["lid_boss_y"]),
        ("fr",  p["lid_boss_x"], -p["lid_boss_y"]),
        ("rl", -p["lid_boss_x"],  p["lid_boss_y"]),
        ("rr",  p["lid_boss_x"],  p["lid_boss_y"]),
    ]
    for tag, lx, ly in lid_corners:
        hw[f"screw_lid_{tag}"] = (
            make_pan_screw_solid(lx, ly, p["z_top"] + 0.02, 3.46, LID_SCREW_LEN_MM, 6.86, 2.46, lower_d=2.86, upper_len=lid_upper_len),
            "A2", COLORS["stainless"],
            {
                "kind": "screw",
                "spec": "ASME B18.6.3 #6-32 x 5/8 pan head screw, 18-8 stainless Type F / Plastite self-tapping",
                "lib": "scr-asme-b18-6-3-6-32x5-8-a2",
                "torque_n_m": 0.55,
                "torque_src": "Conservative #6-32 thread-forming lid screw torque in PA612-CF15 pilot bore (0.55 N*m)",
            },
        )

    # 3. 2x ASME B18.6.3 #6-32 x 5/8 in Phillips #2 pan-head studs (SAME SKU as lid!) + #6 washers + #6-32 Nylocs
    z_wsh_top = -AIRFRAME_PANEL_NOM_MM
    wsh6_t = 0.81
    z_nut_top = z_wsh_top - wsh6_t - 0.04
    for tag, sy in (("front", -1.0), ("rear", 1.0)):
        ey = sy * p["ear_y"]
        hw[f"mount_stud_{tag}"] = (
            make_pan_screw_solid(p["ear_x"], ey, p["ear_h"] + 0.02, s6_d, MOUNT_STUD_LEN_MM, 6.86, 2.46),
            "A2", COLORS["stainless"],
            {
                "kind": "screw",
                "spec": "ASME B18.6.3 #6-32 x 5/8 pan head Phillips #2 screw, 18-8 stainless (airframe mounting stud)",
                "lib": "scr-asme-b18-6-3-6-32x5-8-a2",
            },
        )
        hw[f"mount_washer_{tag}"] = (
            make_washer_solid(p["ear_x"], ey, z_wsh_top - wsh6_t, 9.53, 3.96, wsh6_t),
            "A2", COLORS["stainless"],
            {
                "kind": "washer",
                "spec": "ANSI B18.22.1 #6 narrow plain washer, 18-8 stainless",
                "lib": "wsh-ansi-b18-22-1-narrow-6-a2",
            },
        )
        hw[f"mount_nyloc_{tag}"] = (
            make_nyloc_solid(p["ear_x"], ey, z_nut_top, 7.94, 4.37, s6_d),
            "A2", COLORS["nyloc"],
            {
                "kind": "nut",
                "spec": "ASME B18.16.6 #6-32 prevailing-torque Nyloc locknut (5/16 in), 18-8 stainless",
                "lib": "nut-asme-b18-16-6-nylon-insert-locknut-6-32-a2",
                "torque_n_m": 1.1,
                "torque_src": "Conservative #6-32 stainless Nyloc preload on 4.6 mm PA612-CF15 mounting ear (1.1 N*m)",
            },
        )

    return hw


# ---------------------------------------------------------------------------------------------------------------------
#  Automated Engineering Checks (B-Rep Interference, Clearances, Tool Access, Venting, Wall Strength, Printability)
# ---------------------------------------------------------------------------------------------------------------------
def run_engineering_checks(solids_map: dict[str, cq.Workplane], spec: dict, p: dict, lower_vent_mm2: float, top_vent_mm2: float, side_vent_mm2: float) -> tuple[dict, list[str]]:
    """Run exhaustive B-Rep interference, USB-C plug sweep, tool access, thermal vent & structural audits."""
    plugins: dict[str, dict] = {}
    problems: list[str] = []

    # 1. Strict zero-exception pairwise 3D B-Rep interference check across ALL 378 solid pairs!
    names = list(solids_map.keys())
    vals = {k: v.val() for k, v in solids_map.items()}
    bbs = {k: vals[k].BoundingBox() for k in names}
    clashes: list[str] = []
    pairs_checked = 0

    for i in range(len(names)):
        na = names[i]
        ba = bbs[na]
        for j in range(i + 1, len(names)):
            nb = names[j]
            bb = bbs[nb]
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

    # 2. Internal PCB, B.Cu, SH1, J3 (PHD-2*4A 6.6 mm), and proud J2 USB-C inner-cavity clearances
    j2_front_x = float(spec["usbc_receptacle_j2"]["front_edge_x_mm"])
    j2_cav_clr = round(p["cav_w"] / 2.0 - j2_front_x, 2)
    bot_clr = round((p["z_pcb_bot"] - p["z_floor"]) - float(spec["component_envelope"]["max_bot_comp_z_mm"]), 2)
    sh_clr = round(p["z_lid_inner"] - (p["z_pcb_top"] + float(spec["shield_can"]["z_height_mm"])), 2)
    j3_unmated_clr = round(p["z_lid_inner"] - (p["z_pcb_top"] + 6.6), 2)
    clr_ok = (p["pcb_clr"] >= 0.7) and (j2_cav_clr >= 0.25) and (bot_clr >= 1.0) and (sh_clr >= 2.0) and (j3_unmated_clr >= 1.0)
    if not clr_ok:
        problems.append(f"pcb_clearance: edge={p['pcb_clr']} j2_cav={j2_cav_clr} bot={bot_clr} sh={sh_clr} j3={j3_unmated_clr}")
    plugins["pcb_clearance"] = {
        "pass": clr_ok,
        "pcb_edge_clr_mm": p["pcb_clr"],
        "j2_front_to_cavity_wall_clr_mm": j2_cav_clr,
        "bot_comp_clr_mm": bot_clr,
        "shield_top_clr_mm": sh_clr,
        "j3_unmated_6p6_clr_mm": j3_unmated_clr,
        "usbc_plug_bay_mm": f"{p['j2_bay_w']:.1f} x {p['j2_bay_z_top'] - p['j2_bay_z_bot']:.1f}",
    }

    # 3. 3D Tool-Access & Connector Insertion Sweep Check (0 hits allowed!)
    tool_hits: list[str] = []
    base_val, lid_val = vals["base_tray"], vals["vented_lid"]

    # 3a. USB-C rugged plug overmold (12.6 x 7.0 mm) inserting straight along -X right up to J2's proud metal lip (X = +29.45 mm!)
    plug_sweep = box_at(j2_front_x + 0.05, p["tray_w"] / 2.0 + 18.0, -6.3, 6.3, 5.6, 12.6).val()
    for sh_name, sh_val in (("base_tray", base_val), ("vented_lid", lid_val)):
        if float(plug_sweep.intersect(sh_val).Volume()) > 0.05:
            tool_hits.append(f"USB-C 12.6x7.0 mm plug overmold hits {sh_name}")

    # 3b. Phillips #2 driver (7.5 mm OD) straight down onto all 4x #6-32 lid screws
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            drv = cylinder_z(sx * p["lid_boss_x"], sy * p["lid_boss_y"], p["z_top"] + 2.6, p["z_top"] + 35.0, 7.5).val()
            for sh_name, sh_val in (("base_tray", base_val), ("vented_lid", lid_val)):
                if float(drv.intersect(sh_val).Volume()) > 0.05:
                    tool_hits.append(f"Phillips #2 on lid ({sx*p['lid_boss_x']},{sy*p['lid_boss_y']}) hits {sh_name}")

    # 3c. Phillips #2 screwdriver top (7.5 mm OD) & 5/16 in socket bottom (11.5 mm OD) on both #6-32 mounting ears
    for sy in (-1.0, 1.0):
        ey = sy * p["ear_y"]
        drv_top = cylinder_z(p["ear_x"], ey, p["ear_h"] + 2.6, p["z_top"] + 30.0, 7.5).val()
        sock_bot = cylinder_z(p["ear_x"], ey, -30.0, -0.2, 11.5).val()
        for sh_name, sh_val in (("base_tray", base_val), ("vented_lid", lid_val)):
            if float(drv_top.intersect(sh_val).Volume()) > 0.05:
                tool_hits.append(f"Phillips #2 driver on ear ({p['ear_x']},{ey}) hits {sh_name}")
            if float(sock_bot.intersect(sh_val).Volume()) > 0.05:
                tool_hits.append(f"5/16 in socket under ear ({p['ear_x']},{ey}) hits {sh_name}")

    # 3d. Mated J3 (PHD-2*4A 10.0 x 5.8 x 11.4 mm) & J4 (5.0 x 3.0 x 11.0 mm) vertical plug insertion sweeps!
    j3_plug = box_at(14.5, 24.3, -12.5, -6.9, p["z_pcb_top"] + 6.6, p["z_top"] + 25.0).val()
    j4_plug = box_at(-23.5, -18.5, -12.3, -9.3, p["z_pcb_top"] + 6.0, p["z_top"] + 25.0).val()
    if float(j3_plug.intersect(lid_val).Volume()) > 0.05:
        tool_hits.append("J3 PHD-2*4A mated connector housing hits vented_lid bay")
    if float(j4_plug.intersect(lid_val).Volume()) > 0.05:
        tool_hits.append("J4 ON/OFF mated connector housing hits vented_lid bay")

    for hit in tool_hits:
        problems.append(f"tool_access: {hit}")
    plugins["tool_access"] = {
        "pass": len(tool_hits) == 0,
        "tools_verified": [
            f"USB-C 12.6 x 7.0 mm rugged cable overmold seats flush to proud J2 lip (X = +{j2_front_x:.2f} mm) with lid installed",
            "J3 PHD-2*4A (11.4 mm mated) & J4 remote ON/OFF vertical plugs clear top access bays cleanly",
            "Phillips #2 on all 6x #6-32x5/8 pan screws (4 lid + 2 ears), Phillips #1 on #2-56 PCB, 5/16 in nut driver (0 Allen keys!)",
        ],
        "hits": tool_hits,
    }

    # 4. Thermal ventilation area & IP2X probe safety (2.1 W dissipation)
    total_vent = lower_vent_mm2 + top_vent_mm2 + side_vent_mm2
    vent_ok = total_vent >= 350.0
    if not vent_ok:
        problems.append(f"thermal_vent_area: total={total_vent:.1f} mm2 below 350 mm2")
    plugins["thermal_vent_area"] = {
        "pass": vent_ok,
        "top_exhaust_mm2": round(top_vent_mm2, 1),
        "side_louvers_mm2": round(side_vent_mm2, 1),
        "lower_intake_mm2": round(lower_vent_mm2, 1),
        "total_open_mm2": round(total_vent, 1),
        "max_slot_width_mm": 2.4,
        "ip2x_finger_safe": True,
    }

    # 5. Structural wall & self-tap boss strength audit
    lid_boss_od = 2.0 * p["lid_boss_r"]
    req_lid_boss_od = 2.2 * float(p["s6_row"]["major_d_mm"])
    ear_radial_wall = p["ear_r"] - float(p["s6_row"]["clearance_mm"]["normal"]) / 2.0
    pcb_boss_wall = p["pcb_boss_r"] - 0.85 * float(p["s2_row"]["major_d_mm"]) / 2.0
    wall_ok = (p["wall_t"] >= 1.9) and (lid_boss_od >= req_lid_boss_od) and (ear_radial_wall >= 3.0) and (pcb_boss_wall >= 1.85)
    if not wall_ok:
        problems.append(f"wall_and_stud_strength: wall={p['wall_t']} lid_od={lid_boss_od:.2f} ear_w={ear_radial_wall:.2f} pcb_w={pcb_boss_wall:.2f}")
    plugins["wall_and_stud_strength"] = {
        "pass": wall_ok,
        "base_floor_mm": p["z_floor"],
        "perimeter_wall_mm": p["wall_t"],
        "mounting_ear_flange_mm": p["ear_h"],
        "mounting_ear_radial_wall_mm": round(ear_radial_wall, 2),
        "integral_pcb_boss_radial_wall_mm": round(pcb_boss_wall, 2),
        "lid_6_32_boss_od_mm": round(lid_boss_od, 2),
        "lid_6_32_boss_min_required_mm": round(req_lid_boss_od, 2),
    }

    return plugins, problems


def run_mesh_printability_check(stl_dir: Path, p: dict) -> tuple[dict, list[str]]:
    """Pure-numpy vectorized FDM overhang, watertightness, Moller-Trumbore wall thickness & PA612-CF15 fit audit."""
    import numpy as np
    import trimesh

    axes = {"+z": np.array([0.0, 0.0, 1.0]), "-z": np.array([0.0, 0.0, -1.0])}
    part_results = {}
    problems: list[str] = []

    for pname, orient, req_wall in (("base_tray", "+z", 1.8), ("vented_lid", "-z", 1.8)):
        mesh = trimesh.load(str(stl_dir / f"{pname}.stl"), force="mesh")
        up = axes[orient]
        z_proj = mesh.vertices @ up
        z_min = float(z_proj.min())

        # Overhang area strictly above build plate (z > z_min + 0.15 mm) exceeding 45 deg
        face_z = (mesh.triangles @ up).mean(axis=1)
        nz = mesh.face_normals @ up
        overhang_mask = (face_z > z_min + 0.15) & (nz < -math.cos(math.radians(45.0)) - 1e-4)
        unsup_area = float(mesh.area_faces[overhang_mask].sum()) if overhang_mask.any() else 0.0
        worst_deg = float(math.degrees(math.acos(np.clip(-nz[overhang_mask].min(), -1.0, 1.0)))) if overhang_mask.any() else 0.0

        # Vectorized inward Moller-Trumbore ray cast across 1,200 seeded surface points
        rng = np.random.default_rng(42)
        pts, f_idx = trimesh.sample.sample_surface(mesh, 1200, seed=42)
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

        finite = min_dists[np.isfinite(min_dists)]
        min_wall = float(finite.min()) if len(finite) else 0.0
        thin_cnt = int((finite < req_wall - 1e-3).sum()) if len(finite) else 1200
        ok = bool(mesh.is_watertight) and (unsup_area < 0.05) and (thin_cnt == 0)
        if not ok:
            problems.append(f"printability_mesh({pname}): wt={mesh.is_watertight} unsup={unsup_area:.2f} min_wall={min_wall:.3f} thin={thin_cnt}")
        part_results[pname] = {
            "pass": ok,
            "orientation": orient,
            "watertight": bool(mesh.is_watertight),
            "unsupported_mm2": round(unsup_area, 3),
            "worst_overhang_deg": round(worst_deg, 1),
            "min_wall_required_mm": req_wall,
            "min_wall_measured_mm": round(min_wall, 3),
            "thin_samples": thin_cnt,
            "wall_samples": 1200,
        }

    # PA612-CF15 0.6% max shrinkage fit verification
    shrink_pct = 0.6
    req_fit = round(0.20 + (shrink_pct / 100.0) * p["cav_h"], 3)
    des_fit = round(2.0 * p["lip_radial_clr"], 2)
    fit_ok = des_fit + 1e-9 >= req_fit
    if not fit_ok:
        problems.append(f"printability_mesh: fit vented_lid/base_tray {des_fit} mm < required {req_fit} mm")
    fits = [{"pair": "vented_lid/base_tray", "nominal_mm": round(p["cav_h"], 2), "designed_mm": des_fit, "required_mm": req_fit, "pass": fit_ok}]

    return {"pass": len(problems) == 0, "filament": "polymaker-fiberon-pa612-cf15", "shrinkage_max_pct": shrink_pct, "parts": part_results, "fits": fits}, problems


# ---------------------------------------------------------------------------------------------------------------------
#  Main Build Entry Point
# ---------------------------------------------------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build aircraft_usb_charger_enclosure PA612-CF15 SAE assembly.")
    parser.add_argument("--out", default=str(HERE / "out"), help="Output directory for STL, STEP, parts.json & *_cad.json")
    parser.add_argument("--interface", default=str(HERE / "pcb_interface.json"), help="Path to pcb_interface.json")
    parser.add_argument("--quick", action="store_true", help="Coarser tessellation for rapid iteration")
    parser.add_argument("--full", action="store_true", help="High-quality production STL + STEP export (default)")
    args = parser.parse_args(argv)

    out_dir = Path(args.out).resolve()
    spec = load_pcb_interface(Path(args.interface).resolve())
    fx = fastening.load(__file__)
    p = compute_params(spec, fx)

    base_solid, base_fastening, lower_vent_mm2 = build_base_tray(spec, p, fx)
    lid_solid, lid_fastening, top_vent_mm2, side_vent_mm2 = build_vented_lid(spec, p, fx)
    pcb_parts = build_pcb_and_components(spec, p)
    hw_parts = build_fastener_hardware(spec, p, fx)

    ordered_parts: dict[str, tuple[cq.Workplane, str, tuple, dict, dict | None]] = {
        "base_tray": (
            base_solid, PRIMARY_MATERIAL, COLORS["base_tray"],
            {"kind": "printed", "spec": "Polymaker PA612-CF15 (HDT 114/175 C) thumb-drive base tray w/ integral #2-56 PCB bosses, #6-32 ears & -X tie lip"},
            base_fastening,
        ),
        "vented_lid": (
            lid_solid, PRIMARY_MATERIAL, COLORS["vented_lid"],
            {"kind": "printed", "spec": "Polymaker PA612-CF15 (HDT 114/175 C) inverted-print vented lid w/ USB-C plug bay, J3/J4 bays & D3/D4 LED ports"},
            lid_fastening,
        ),
    }
    for name, (wp, mat, col, meta) in pcb_parts.items():
        ordered_parts[name] = (wp, mat, col, meta, None)
    for name, (wp, mat, col, meta) in hw_parts.items():
        ordered_parts[name] = (wp, mat, col, meta, None)

    solids_map = {name: entry[0] for name, entry in ordered_parts.items()}
    check_plugins, check_problems = run_engineering_checks(solids_map, spec, p, lower_vent_mm2, top_vent_mm2, side_vent_mm2)

    rows = {}
    for name, (wp, mat, col, meta, fblock) in ordered_parts.items():
        dens = DENSITY_G_CM3.get(mat)
        if dens is None:
            raise KeyError(f"Material {mat!r} on part {name!r} missing from DENSITY_G_CM3")
        mass_g = float(wp.val().Volume()) * (dens / 1000.0)
        extra = {"fastening": fblock} if fblock is not None else {}
        rows[name] = cx.row_from_solid(wp, mass_g, mat, color=col, part=meta, who=name, **extra)

    # Purge orphaned STL/STEP exports so output folders always match parts.json 1:1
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

    overall_x = round(p["tray_w"] + p["tie_lip_len"] + 0.8 + p["lid_boss_r"] - p["wall_t"], 2)
    # Exact bounding envelope directly from base_tray & vented_lid solids
    b_bb = solids_map["base_tray"].val().BoundingBox()
    overall_x = round(b_bb.xmax - b_bb.xmin, 2)
    overall_y = round(b_bb.ymax - b_bb.ymin, 2)
    stud_protrusion = round(MOUNT_STUD_LEN_MM - p["ear_h"], 2)
    printed_g = round(rows["base_tray"]["mass_g"] + rows["vented_lid"]["mass_g"], 2)
    enclosure_plus_hw_g = round(printed_g + sum(rows[k]["mass_g"] for k in hw_parts), 2)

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
            "approved_alternates": ["bambu-lab-bambu-filament-pc-fr", "polymaker-fiberon-pps-gf20", "sunlu-abs-fr"],
        },
        fastener_standard="US SAE Phillips Only (#2-56x1/4 pan PCB, #6-32x5/8 pan lid & side ears + Nylocs — ZERO Allen keys, ZERO inserts!)",
        mass_breakdown_g={
            "printed_polymer_g": printed_g,
            "enclosure_plus_mounting_hardware_g": enclosure_plus_hw_g,
            "total_with_populated_pcba_g": doc["totals"]["mass_g"],
        },
        outline_mm={
            "enclosure_x_mm": overall_x,
            "enclosure_y_mm": overall_y,
            "enclosure_z_box_mm": round(p["z_top"], 2),
            "enclosure_z_with_studs_mm": round(p["z_top"] + stud_protrusion, 2),
            "core_tray_x_mm": round(p["tray_w"], 2),
            "core_tray_y_mm": round(p["tray_h"], 2),
            "mounting_stud_pattern_y_mm": round(2.0 * p["ear_y"], 2),
            "mounting_stud_protrusion_below_base_mm": stud_protrusion,
        },
    )

    return cx.print_summary(STEM, doc, checks)


if __name__ == "__main__":
    sys.exit(main())
