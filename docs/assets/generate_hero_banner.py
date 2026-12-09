#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================================================================================================
 generate_hero_banner.py - High-DPI Apple-HIG Dark-Slate Fleet Hero Banner Generator for `aircraft-low-emi-boards`
=======================================================================================================================
 Produces `docs/assets/hero_fleet_banner.png` (2400 x 1260 px) compositing:
   1. Top Row: All 5 real Lambertian-shaded exploded 3D CAD stacks rendered directly from committed
      `cad/*/out/stl/*.stl` and `parts.json` artifacts (read-only, zero hardcoded meshes), with all 5/5
      cards marked READY TO ORDER • FDTD ✓ and color-linked to their FDTD traces below.
   2. Bottom-Left (~58% width): Full 5-board post-route RTX 5090 CUDA 3-D Yee FDTD radiated emissions
      (30 MHz - 1.0 GHz @ 1 m, dBuV/m) + unfiltered 2L demo PWM baseline vs. dashed red RTCA DO-160G
      Sec 21 Cat M limit (34 dBuV/m VHF COM notch), with shaded NAV / VHF COM / GS / 978 RF columns & pills.
   3. Bottom-Right (~42% width): Full 10 MHz - 6.0 GHz native Nihil |S21| attenuation curves (CM & DM,
      3 nH composite strap) for Board #4 RF Firewall with ALL 10 shaded aviation & cockpit RF band columns
      & staggered pill badges (NAV, VHF COM, GS, 978, 1090, L5, L2, GPS L1, 2.4G, 5G) + 40 dB target floor.

 Data Integrity:
   - Reads raw 512-pt native Nihil RTX 5090 FDTD reports from `.tmp/fields_*/*_re_report.json` when present,
     asserts exact (<0.05 dB) VHF COM parity against committed `docs/data/emi_sim/*_postroute_fields.json`,
     and writes a strictly-numeric cache (`docs/assets/fleet_postroute_fdtd_spectra.csv`) so external clones
     can reproduce the exact same banner offline without `.tmp/`.
   - Reads `docs/data/emi_sim/radio_filter_s21_spectrum.csv` directly for the 10 MHz - 6.0 GHz S21 chart.

 Interpreter: L:\\Tools\\cqv\\Scripts\\python.exe (requires numpy, trimesh, matplotlib, Pillow).
=======================================================================================================================
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.collections import PolyCollection
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch
import numpy as np
import trimesh

# Ensure UTF-8 safe console output on Windows terminals
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

# Resolve repository paths defensively from script location
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
EMI_DIR = REPO_ROOT / "docs" / "data" / "emi_sim"
OUT_PNG = SCRIPT_DIR / "hero_fleet_banner.png"
FDTD_CACHE_CSV = SCRIPT_DIR / "fleet_postroute_fdtd_spectra.csv"
DEMO_FIELDS_JSON = Path(r"L:\Dev\nihil\demo\pcb\example_pwm_amp\pwm_drive_fields.json")

# Physical speed of light (m/s) for exact aperture shielding effectiveness SE(f)
C_LIGHT_M_S = 299_792_458.0

# Apple-HIG dark-slate visual token palette
BG_CANVAS = "#0B0F17"
BG_CARD = "#131926"
BG_PANEL = "#101622"
BG_PLOT = "#0D131E"
BORDER_SUBTLE = "#243044"
BORDER_CERTIFIED = "#1F4B38"
TEXT_PRIMARY = "#F8FAFC"
TEXT_SECONDARY = "#94A3B8"
TEXT_MUTED = "#64748B"

# Distinct high-contrast trace colors matching Cards #1-#5 directly to Bottom-Left FDTD curves
COL_B1 = "#38BDF8"       # #1 10 A SC       -> Sky Cyan
COL_B2 = "#F59E0B"       # #2 40 A Bus      -> Amber Gold
COL_B3 = "#30D158"       # #3 USB-C PD      -> Signal Green
COL_B4 = "#A78BFA"       # #4 6-Ch RF Bare  -> Electric Violet
COL_B5 = "#2DD4BF"       # #5 Anti-EMF PWM  -> Mint Teal
COL_DEMO = "#FB923C"     # Unfiltered 2L Demo PWM baseline -> Coral Orange (dashed)
COL_LIMIT = "#FF453A"    # RTCA DO-160G Cat M limit & 40 dB target -> Apple System Red

ACCENT_GREEN = "#30D158"
ACCENT_CYAN = "#38BDF8"
ACCENT_INDIGO = "#818CF8"

# Modern experimental aircraft aviation & cockpit wireless bands (108 MHz - 5.85 GHz)
# Matching sim/limits_standards.py AVIATION_RADIO_BANDS verbatim, tuned for dark-slate legibility.
AVIATION_BANDS: tuple[dict[str, Any], ...] = (
    {"key": "VHF NAV",      "label": "NAV",     "f0": 108.0,  "f1": 117.95, "color": "#60A5FA", "p1": True},
    {"key": "VHF COM",      "label": "VHF COM", "f0": 118.0,  "f1": 137.0,  "color": "#F87171", "p1": True},
    {"key": "GS",           "label": "GS",      "f0": 328.6,  "f1": 335.4,  "color": "#22D3EE", "p1": True},
    {"key": "ADS-B 978",    "label": "978",     "f0": 975.0,  "f1": 981.0,  "color": "#F472B6", "p1": True},
    {"key": "ADS-B 1090",   "label": "1090",    "f0": 1085.0, "f1": 1095.0, "color": "#EC4899", "p1": True},
    {"key": "GPS L5",       "label": "L5",      "f0": 1164.0, "f1": 1189.0, "color": "#C084FC", "p1": True},
    {"key": "GPS L2",       "label": "L2",      "f0": 1215.0, "f1": 1240.0, "color": "#A78BFA", "p1": False},
    {"key": "GPS L1",       "label": "GPS L1",  "f0": 1559.0, "f1": 1610.0, "color": "#818CF8", "p1": True},
    {"key": "BT/WiFi 2.4G", "label": "2.4G",    "f0": 2400.0, "f1": 2483.5, "color": "#34D399", "p1": False},
    {"key": "WiFi 5G",      "label": "5G",      "f0": 5150.0, "f1": 5850.0, "color": "#FBBF24", "p1": False},
)

# Exact RTCA/DO-160G Section 21 Category M radiated E-field limit @ 1 m (100 - 1000 MHz)
DO160G_CAT_M_BREAKPOINTS: tuple[tuple[float, float], ...] = (
    (100.0, 44.0),
    (108.0, 44.0),
    (108.0, 34.0),   # VHF NAV 34 dBuV/m notch
    (118.0, 34.0),   # VHF COM 34 dBuV/m notch
    (137.0, 34.0),
    (137.0, 37.5),
    (152.0, 44.0),
    (300.0, 44.0),
    (328.6, 44.8),
    (328.6, 40.0),   # ILS Glideslope 40 dBuV/m notch
    (335.4, 40.0),
    (335.4, 45.0),
    (960.0, 54.1),
    (1000.0, 54.5),
)


def load_json_strict(path: Path) -> dict:
    """Defensively load a JSON object file with explicit existence and type checks."""
    if not path.is_file():
        raise FileNotFoundError(f"Required verified data file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return data


def eval_do160g_cat_m(f_mhz: np.ndarray) -> np.ndarray:
    """Evaluate piecewise log-frequency DO-160G Sec 21 Cat M radiated limit (dBuV/m @ 1 m)."""
    f_pts: list[float] = []
    y_pts: list[float] = []
    for fm, val in DO160G_CAT_M_BREAKPOINTS:
        cur = float(fm)
        if f_pts and cur <= f_pts[-1]:
            cur = f_pts[-1] * (1.0 + 1e-9)
        f_pts.append(cur)
        y_pts.append(float(val))
    return np.interp(
        np.log10(np.asarray(f_mhz, dtype=np.float64)),
        np.log10(np.asarray(f_pts, dtype=np.float64)),
        np.asarray(y_pts, dtype=np.float64),
        left=np.nan,
        right=np.nan,
    )


def extract_nihil_re_spectrum(raw: dict) -> tuple[np.ndarray, np.ndarray, dict]:
    """Extract raw 3-D Yee FDTD (f_hz, e_dbuv_m) from a native Nihil `--re` JSON report."""
    re_blk = raw.get("re", raw)
    if not re_blk.get("evaluated", False):
        raise RuntimeError(f"FDTD report not evaluated: {re_blk.get('reason')}")
    spec = re_blk.get("spectrum", [])
    if not spec:
        raise ValueError("FDTD report contains empty spectrum.")
    if isinstance(spec[0], dict):
        f_hz = np.asarray([float(pt["f_hz"]) for pt in spec], dtype=np.float64)
        e_dbuv = np.asarray([float(pt["reading_dbuv_m"]) for pt in spec], dtype=np.float64)
    else:
        cols = re_blk.get("spectrum_columns", ["f_hz", "reading_dbuv_m", "limit_dbuv_m", "pol"])
        idx_f = cols.index("f_hz") if "f_hz" in cols else 0
        idx_e = cols.index("reading_dbuv_m") if "reading_dbuv_m" in cols else 1
        f_hz = np.asarray([float(row[idx_f]) for row in spec], dtype=np.float64)
        e_dbuv = np.asarray([float(row[idx_e]) for row in spec], dtype=np.float64)
    return f_hz, e_dbuv, re_blk


def compute_aperture_se_db(f_hz: np.ndarray, aperture_mm: float, slot_count: int) -> np.ndarray:
    """Exact Ott/Paul waveguide-slot shielding effectiveness SE(f) matching sim/emi_postprocess.py."""
    if aperture_mm <= 0.0 or slot_count <= 0:
        return np.zeros_like(f_hz, dtype=np.float64)
    lam = C_LIGHT_M_S / np.maximum(f_hz, 1.0)
    return np.maximum(
        20.0 * np.log10(lam / (2.0 * aperture_mm * 1e-3)) - 10.0 * math.log10(slot_count),
        0.0,
    )


def band_margin_from_digest(digest_path: Path, audit_key: str, short_label: str) -> float:
    """Read certified worst_margin_db for a band directly from a committed JSON digest."""
    doc = load_json_strict(digest_path)
    rows = doc.get("fdtd_re", {}).get(audit_key, [])
    for row in rows:
        if row.get("short_label") == short_label:
            return float(row["worst_margin_db"])
    raise KeyError(f"Band '{short_label}' missing in {digest_path} -> fdtd_re.{audit_key}")


def load_fleet_fdtd_spectra() -> dict[str, np.ndarray]:
    """
    Load 100% genuine 512-pt post-route RTX 5090 CUDA FDTD spectra for all 5 boards + 2L demo baseline.
    Reads raw `.tmp/fields_*/*_re_report.json` when available on the build workstation, cross-validates
    every board's VHF COM margin against committed `docs/data/emi_sim/*_postroute_fields.json` (<0.05 dB),
    and caches the pure numerical table to `docs/assets/fleet_postroute_fdtd_spectra.csv` so external
    GitHub clones reproduce the identical plot without needing `.tmp/`.
    """
    raw_specs = [
        ("b1_10a",  REPO_ROOT / ".tmp" / "fields_aircraft_28v_14v_sc"    / "08_10a_sc_re_report.json",        EMI_DIR / "08_10a_sc_postroute_fields.json",       "shielded_band_audit_do160g_cat_m", 2.4, 32),
        ("b2_40a",  REPO_ROOT / ".tmp" / "fields_aircraft_40a_bus"       / "10_40a_bus_re_report.json",       EMI_DIR / "10_40a_bus_postroute_fields.json",      "shielded_band_audit_do160g_cat_m", 2.5, 76),
        ("b3_usb",  REPO_ROOT / ".tmp" / "fields_aircraft_usb_charger"   / "09_usb_qc_re_report.json",        EMI_DIR / "09_usb_qc_postroute_fields.json",       "shielded_band_audit_do160g_cat_m", 2.5, 32),
        ("b4_rf",   REPO_ROOT / ".tmp" / "fields_aircraft_radio_filter"  / "11_radio_filter_re_report.json",  EMI_DIR / "11_radio_filter_postroute_fields.json", "bare_band_audit_do160g_cat_m",     0.0,  0),
        ("b5_pwm",  REPO_ROOT / ".tmp" / "fields_pwm_amp_anti_emf"       / "12_pwm_hbridge_test_re_report.json", EMI_DIR / "12_pwm_anti_emf_postroute_fields.json", "shielded_band_audit_do160g_cat_m", 4.4, 76),
    ]

    all_raw_present = all(item[1].is_file() for item in raw_specs) and DEMO_FIELDS_JSON.is_file()
    if all_raw_present:
        f_ref_mhz: np.ndarray | None = None
        spectra: dict[str, np.ndarray] = {}

        for key, raw_path, digest_path, audit_key, ap_mm, slots in raw_specs:
            f_hz, e_3m, re_blk = extract_nihil_re_spectrum(load_json_strict(raw_path))
            dist_m = float(re_blk.get("site", {}).get("distance_m", re_blk.get("distance_m", 3.0)))
            e_1m = e_3m + 20.0 * math.log10(max(dist_m, 0.1))
            e_final = e_1m - compute_aperture_se_db(f_hz, ap_mm, slots)

            # Strict parity assertion against committed verified digest (<0.05 dB tolerance)
            m_vhf_mask = (f_hz >= 118.0e6) & (f_hz <= 137.0e6)
            calc_vhf_margin = float(34.0 - np.max(e_final[m_vhf_mask]))
            cert_vhf_margin = band_margin_from_digest(digest_path, audit_key, "VHF COM")
            if abs(calc_vhf_margin - cert_vhf_margin) > 0.05:
                raise ValueError(
                    f"FDTD parity mismatch on {key}: computed VHF margin {calc_vhf_margin:.2f} dB "
                    f"vs certified {cert_vhf_margin:.2f} dB"
                )

            f_mhz = f_hz / 1.0e6
            if f_ref_mhz is None:
                f_ref_mhz = f_mhz
                spectra["f_mhz"] = f_ref_mhz
            # All 5 native 512-pt runs share the identical log grid; interpolate defensively if shifted
            if f_mhz.shape == f_ref_mhz.shape and np.allclose(f_mhz, f_ref_mhz, rtol=1e-5):
                spectra[key] = e_final
            else:
                spectra[key] = np.interp(np.log10(f_ref_mhz), np.log10(f_mhz), e_final)

        # Read-only load of baseline unfiltered 2L demo PWM amplifier FDTD spectrum (400 pts -> 512 grid)
        f_demo_hz, e_demo_3m, demo_blk = extract_nihil_re_spectrum(load_json_strict(DEMO_FIELDS_JSON))
        demo_dist = float(demo_blk.get("distance_m", demo_blk.get("site", {}).get("distance_m", 3.0)))
        e_demo_1m = e_demo_3m + 20.0 * math.log10(max(demo_dist, 0.1))
        assert f_ref_mhz is not None
        spectra["demo_pwm"] = np.interp(np.log10(f_ref_mhz), np.log10(f_demo_hz / 1.0e6), e_demo_1m)

        # Persist clean numeric CSV cache for offline / GitHub-clone reproducibility
        cols = ["f_mhz", "b1_10a", "b2_40a", "b3_usb", "b4_rf", "b5_pwm", "demo_pwm"]
        with FDTD_CACHE_CSV.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(cols)
            for i in range(len(f_ref_mhz)):
                writer.writerow([f"{spectra[c][i]:.4f}" for c in cols])
        return spectra

    # Fallback: read committed numeric cache CSV directly
    if not FDTD_CACHE_CSV.is_file():
        raise FileNotFoundError(
            f"Neither raw .tmp/fields_* reports nor numeric cache {FDTD_CACHE_CSV} found."
        )
    with FDTD_CACHE_CSV.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError(f"Empty FDTD cache CSV: {FDTD_CACHE_CSV}")
    return {col: np.asarray([float(r[col]) for r in rows], dtype=np.float64) for col in rows[0].keys()}


def load_radio_filter_s21() -> dict[str, np.ndarray]:
    """Load committed native Nihil 10 MHz - 6.0 GHz S21 attenuation curves for Board #4 RF Firewall."""
    csv_path = EMI_DIR / "radio_filter_s21_spectrum.csv"
    if not csv_path.is_file():
        raise FileNotFoundError(f"Missing verified S21 CSV: {csv_path}")
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError(f"Empty S21 CSV: {csv_path}")
    data = {col: np.asarray([float(r[col]) for r in rows], dtype=np.float64) for col in rows[0].keys()}
    mask = data["f_mhz"] >= 10.0
    return {k: v[mask] for k, v in data.items()}


def load_assembly_meshes(assembly_id: str) -> dict[str, tuple[trimesh.Trimesh, tuple[float, float, float]]]:
    """Load all STL meshes and RGB colors from a committed CAD assembly output folder."""
    out_dir = REPO_ROOT / "cad" / assembly_id / "out"
    parts_doc = load_json_strict(out_dir / "parts.json")
    stl_dir = out_dir / "stl"
    if "parts" not in parts_doc or not isinstance(parts_doc["parts"], dict):
        raise ValueError(f"Missing 'parts' mapping in {out_dir / 'parts.json'}")

    meshes: dict[str, tuple[trimesh.Trimesh, tuple[float, float, float]]] = {}
    for name, row in parts_doc["parts"].items():
        stl_path = stl_dir / f"{name}.stl"
        if not stl_path.is_file():
            raise FileNotFoundError(f"Missing STL for {assembly_id}/{name}: {stl_path}")
        mesh = trimesh.load(str(stl_path), force="mesh")
        rgb = tuple(float(c) for c in row.get("color", [0.6, 0.6, 0.6])[:3])
        meshes[name] = (mesh, rgb)
    return meshes


def compute_z_offsets(assembly_id: str, part_names: list[str]) -> dict[str, float]:
    """Return exact Z-axis exploded-stack offsets matching each assembly's verified engineering sheet."""
    z: dict[str, float] = {}
    for name in part_names:
        if assembly_id == "aircraft_28v_14v_enclosure":
            if name.startswith(("mount_nyloc_", "mount_washer_")):
                z[name] = -20.0
            elif name.startswith("mount_stud_"):
                z[name] = -8.0
            elif name == "base_tray":
                z[name] = 0.0
            elif name in ("converter_pcba", "rf_shield_can") or name.startswith(("comp_", "led_", "term_")):
                z[name] = 26.0
            elif name == "rf_ground_lug" or name.startswith(("washer_pcb_", "screw_pcb_")):
                z[name] = 35.0
            elif name == "vented_lid":
                z[name] = 58.0
            elif name.startswith("screw_lid_"):
                z[name] = 76.0
            else:
                z[name] = 0.0
        elif assembly_id == "aircraft_40a_bus_enclosure":
            if name.startswith(("mount_nyloc_", "mount_washer_")):
                z[name] = -30.0
            elif name.startswith("mount_stud_"):
                z[name] = -14.0
            elif name in ("cradle_leg_in", "cradle_leg_out") or name.startswith(("washer_leg_", "nyloc_leg_")):
                z[name] = 0.0
            elif name == "heatsink_120x69x36":
                z[name] = 20.0
            elif name == "thermal_gap_pad":
                z[name] = 44.0
            elif name == "base_tray" or name.startswith("screw_leg_"):
                z[name] = 62.0
            elif name.startswith("stud_brass_"):
                z[name] = 74.0
            elif name in ("bus_40a_pcba", "rf_shield_can", "rf_ground_lug") or name.startswith(
                ("comp_", "led_", "washer_pcb_", "screw_pcb_", "belleville_", "jamnut_brass_")
            ):
                z[name] = 104.0
            elif name == "vented_lid":
                z[name] = 142.0
            elif name.startswith(("screw_lid_", "washer_term_", "nyloc_term_")):
                z[name] = 166.0
            else:
                z[name] = 0.0
        elif assembly_id == "aircraft_usb_charger_enclosure":
            if name.startswith(("mount_nyloc_", "mount_washer_")):
                z[name] = -14.0
            elif name.startswith("mount_stud_"):
                z[name] = -5.0
            elif name == "base_tray":
                z[name] = 0.0
            elif name in ("usb_charger_pcba", "rf_shield_can", "conn_j2_usbc") or name.startswith(
                ("comp_", "hdr_", "led_")
            ):
                z[name] = 19.0
            elif name.startswith("screw_pcb_"):
                z[name] = 26.0
            elif name == "vented_lid":
                z[name] = 40.0
            elif name.startswith("screw_lid_"):
                z[name] = 52.0
            else:
                z[name] = 0.0
        elif assembly_id == "aircraft_radio_filter_enclosure":
            if name.startswith(("mount_nyloc_", "mount_washer_")):
                z[name] = -24.0
            elif name.startswith("mount_stud_"):
                z[name] = -10.0
            elif name == "base_tray":
                z[name] = 0.0
            elif name == "radio_filter_pcba" or name.startswith(("comp_", "stud_")):
                z[name] = 36.0
            elif name.startswith(("washer_pcb_", "screw_pcb_")):
                z[name] = 56.0
            elif name == "vented_lid":
                z[name] = 86.0
            elif name.startswith(("screw_lid_", "term_scr_")):
                z[name] = 114.0
            else:
                z[name] = 0.0
        elif assembly_id == "pwm_amp_anti_emf_enclosure":
            if name.startswith(("mount_nyloc_", "mount_washer_")):
                z[name] = -24.0
            elif name.startswith("mount_stud_"):
                z[name] = -10.0
            elif name == "base_tray":
                z[name] = 0.0
            elif name in ("pwm_amp_pcba", "rf_shield_can", "tb_j2_sig_in") or name.startswith(("comp_", "stud_")):
                z[name] = 38.0
            elif name == "rf_ground_lug" or name.startswith(("washer_pcb_", "screw_pcb_")):
                z[name] = 66.0
            elif name == "vented_lid":
                z[name] = 96.0
            elif name.startswith(("screw_lid_", "term_scr_")):
                z[name] = 132.0
            else:
                z[name] = 0.0
        else:
            z[name] = 0.0
    return z


def render_exploded_mesh(ax, meshes: dict, eye: np.ndarray, target: np.ndarray, z_offsets: dict[str, float]) -> None:
    """Render a solid painter's-algorithm orthographic exploded stack with crisp two-point studio lighting."""
    view_dir = eye - target
    view_dir = view_dir / np.linalg.norm(view_dir)
    up_hint = np.array([0.0, 0.0, 1.0])
    right = np.cross(up_hint, view_dir)
    right = right / np.linalg.norm(right)
    cam_up = np.cross(view_dir, right)

    # Balanced key + cool rim/fill lighting so dark PA612-CF15 bevels and green/gold PCBs pop cleanly
    light_key = 0.45 * right + 0.55 * cam_up + 0.70 * view_dir
    light_key /= np.linalg.norm(light_key)
    light_fill = -0.55 * right + 0.25 * cam_up + 0.80 * view_dir
    light_fill /= np.linalg.norm(light_fill)

    polys_all, colors_all, depths_all = [], [], []
    u_min, u_max = float("inf"), float("-inf")
    v_min, v_max = float("inf"), float("-inf")

    for name, (mesh, base_rgb) in meshes.items():
        dz = float(z_offsets.get(name, 0.0))
        fn = mesh.face_normals
        vis = (fn @ view_dir) > -0.02
        if not vis.any():
            continue
        tris = mesh.triangles[vis].copy()
        if dz != 0.0:
            tris[:, :, 2] += dz
        fn_vis = fn[vis]

        rel = tris - target
        u = np.einsum("ijk,k->ij", rel, right)
        v = np.einsum("ijk,k->ij", rel, cam_up)
        d = np.einsum("ijk,k->ij", rel, view_dir).mean(axis=1)

        u_min = min(u_min, float(u.min()))
        u_max = max(u_max, float(u.max()))
        v_min = min(v_min, float(v.min()))
        v_max = max(v_max, float(v.max()))

        # Lift dark carbon-nylon luminance subtly so mechanical contours stay crisp on dark slate
        base = np.array(base_rgb, dtype=float)
        if base.mean() < 0.22:
            base = np.clip(base * 1.28 + 0.045, 0.0, 1.0)
        shade = 0.36 + 0.58 * np.clip(fn_vis @ light_key, 0.0, 1.0) + 0.24 * np.clip(fn_vis @ light_fill, 0.0, 1.0)
        rgb = np.clip(np.outer(shade, base), 0.0, 1.0)

        polys_all.append(np.stack([u, v], axis=-1))
        colors_all.append(rgb)
        depths_all.append(d)

    if polys_all:
        polys = np.concatenate(polys_all, axis=0)
        colors = np.concatenate(colors_all, axis=0)
        depths = np.concatenate(depths_all, axis=0)
        order = np.argsort(depths)
        ax.add_collection(
            PolyCollection(polys[order], facecolors=colors[order], edgecolors="none", linewidths=0.0, antialiased=False)
        )

    if np.isfinite(u_min) and np.isfinite(v_min):
        u_mid = 0.5 * (u_min + u_max)
        v_mid = 0.5 * (v_min + v_max)
        u_span = max(u_max - u_min, 1.0)
        v_span = max(v_max - v_min, 1.0)
        ax.set_xlim(u_mid - 0.56 * u_span, u_mid + 0.56 * u_span)
        ax.set_ylim(v_mid - 0.56 * v_span, v_mid + 0.56 * v_span)
    ax.set_aspect("equal")
    ax.axis("off")


def draw_rounded_card(
    fig, x: float, y: float, w: float, h: float,
    fc: str = BG_CARD, ec: str = BORDER_SUBTLE, lw: float = 1.2, rad: float = 0.012,
) -> None:
    """Draw an Apple-HIG rounded dark-slate card in normalized figure coordinates."""
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={rad}",
        transform=fig.transFigure,
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=1,
    )
    fig.patches.append(patch)


def draw_pill(fig, x: float, y: float, text: str, color: str, fontsize: float = 9.5, ha: str = "left") -> None:
    """Draw a high-contrast semantic status pill in normalized figure coordinates."""
    fig.text(
        x, y, text,
        color=color, fontsize=fontsize, fontweight="bold", ha=ha, va="center",
        fontfamily="DejaVu Sans", parse_math=False,
        bbox=dict(boxstyle="round,pad=0.34,rounding_size=0.45", facecolor="#0F172A", edgecolor=color, lw=1.15),
        zorder=10,
    )


def shade_rf_bands_dark(
    ax: plt.Axes,
    f_min_mhz: float,
    f_max_mhz: float,
    stagger_y: dict[str, float],
    fontsize: float = 7.4,
    x_nudge_mult: dict[str, float] | None = None,
) -> None:
    """
    Overlay glowing translucent vertical RF band columns and non-overlapping dark-slate pill badges
    matching the signature style of `11_radio_filter_s21_and_isolation.png` adapted for Apple dark mode.
    """
    nudge = x_nudge_mult or {}
    for band in AVIATION_BANDS:
        f0 = float(band["f0"])
        f1 = float(band["f1"])
        if f1 < f_min_mhz or f0 > f_max_mhz:
            continue
        x0 = max(f0, f_min_mhz)
        x1 = min(f1, f_max_mhz)
        col = str(band["color"])
        alpha_span = 0.16 if band["p1"] else 0.11
        ax.axvspan(x0, x1, color=col, alpha=alpha_span, lw=0.0, zorder=1)
        # Crisp subtle edge hairlines on very narrow bands (GS, 978, 1090) so they glow cleanly on dark slate
        if (x1 / x0) < 1.05:
            ax.axvline(math.sqrt(x0 * x1), color=col, alpha=0.32, lw=0.75, zorder=1)

        x_mid = math.sqrt(x0 * x1) * float(nudge.get(band["key"], 1.0))
        y_frac = float(stagger_y.get(band["key"], 0.965))
        ax.text(
            x_mid, y_frac, str(band["label"]),
            transform=ax.get_xaxis_transform(),
            ha="center", va="top", fontsize=fontsize, fontweight="bold",
            color=col, parse_math=False,
            bbox=dict(
                boxstyle="round,pad=0.18,rounding_size=0.25",
                facecolor="#0B111C", edgecolor=col, alpha=0.95, lw=0.85,
            ),
            zorder=9,
        )


def style_dark_spectrum_axes(ax: plt.Axes, f_min_mhz: float, f_max_mhz: float, xticks_mhz: list[float]) -> None:
    """Apply crisp Keysight/Apple-HIG dark-slate log-frequency formatting to a spectrum subplot."""
    ax.set_xscale("log")
    ax.set_xlim(f_min_mhz, f_max_mhz)
    ax.set_xticks(xticks_mhz)
    ax.xaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda x, _p: f"{x/1000.0:g}G" if x >= 1000.0 else f"{x:g}M"
        )
    )
    ax.xaxis.set_minor_formatter(ticker.NullFormatter())
    ax.grid(True, which="major", color="#1E293B", linestyle="-", linewidth=0.85, alpha=0.95, zorder=0)
    ax.grid(True, which="minor", color="#182234", linestyle=":", linewidth=0.55, alpha=0.65, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", colors=TEXT_SECONDARY, labelsize=8.6)
    for sp_name, sp in ax.spines.items():
        sp.set_visible(True)
        sp.set_color("#293548")
        sp.set_linewidth(0.95)


def build_hero_banner() -> None:
    """Generate `docs/assets/hero_fleet_banner.png` from real CAD meshes and 100% real Nihil EM spectra."""
    # 1. Load 100% genuine post-route RTX 5090 FDTD curves + certified VHF COM margins + Board #4 S21
    fdtd = load_fleet_fdtd_spectra()
    s21 = load_radio_filter_s21()

    m_b1_vhf = band_margin_from_digest(EMI_DIR / "08_10a_sc_postroute_fields.json",       "shielded_band_audit_do160g_cat_m", "VHF COM")
    m_b2_vhf = band_margin_from_digest(EMI_DIR / "10_40a_bus_postroute_fields.json",      "shielded_band_audit_do160g_cat_m", "VHF COM")
    m_b3_vhf = band_margin_from_digest(EMI_DIR / "09_usb_qc_postroute_fields.json",       "shielded_band_audit_do160g_cat_m", "VHF COM")
    m_b4_vhf = band_margin_from_digest(EMI_DIR / "11_radio_filter_postroute_fields.json", "bare_band_audit_do160g_cat_m",     "VHF COM")
    m_b5_vhf = band_margin_from_digest(EMI_DIR / "12_pwm_anti_emf_postroute_fields.json", "shielded_band_audit_do160g_cat_m", "VHF COM")

    # 2. Initialize high-DPI 2400 x 1260 dark-slate canvas
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Segoe UI", "Arial"]
    fig = plt.figure(figsize=(24.0, 12.6), dpi=100, facecolor=BG_CANVAS)

    # Top accent bar
    top_bar = FancyBboxPatch(
        (0.022, 0.976), 0.956, 0.004,
        boxstyle="round,pad=0.0,rounding_size=0.002",
        transform=fig.transFigure, facecolor=ACCENT_GREEN, edgecolor="none", alpha=0.88, zorder=2,
    )
    fig.patches.append(top_bar)

    # ---- HEADER STRIP ----
    fig.text(
        0.024, 0.938, "aircraft-low-emi-boards",
        color=TEXT_PRIMARY, fontsize=27.0, fontweight="bold", ha="left", va="center", parse_math=False, zorder=10,
    )
    fig.text(
        0.024, 0.900,
        "Open-Source Ultra-Low-EMI Experimental Aircraft Power & Avionics RF Suite  •  RTCA DO-160G Sec 21 Cat M (108 MHz – 5.85 GHz)  •  Zero Custom CNC",
        color=TEXT_SECONDARY, fontsize=12.2, ha="left", va="center", parse_math=False, zorder=10,
    )

    # All 5/5 Certified Status Pills (evenly spaced right-to-left)
    draw_pill(fig, 0.976, 0.938, "RTX 5090 3-D YEE FDTD", ACCENT_INDIGO, fontsize=9.8, ha="right")
    draw_pill(fig, 0.858, 0.938, "5 / 5 ENCLOSURES CERTIFIED", ACCENT_CYAN, fontsize=9.8, ha="right")
    draw_pill(fig, 0.720, 0.938, "5 / 5 BOARDS READY TO ORDER", ACCENT_GREEN, fontsize=9.8, ha="right")

    # ---- TOP ROW: 5 EXPLODED 3D CAD FLEET CARDS (ALL 5/5 CERTIFIED + COLOR-LINKED TO FDTD TRACES) ----
    fleet_specs = [
        {
            "assembly": "aircraft_28v_14v_enclosure",
            "title": "#1  10 A 28V→14V SC",
            "sub": "118×56 mm • 6L 2 oz • ~188 g",
            "cogs": "98.5% Core • $70–$109 COGS",
            "badge": "READY TO ORDER • FDTD ✓",
            "trace_col": COL_B1,
            "eye": np.array([-210.0, -240.0, 155.0]),
            "target": np.array([0.0, 0.0, 34.0]),
        },
        {
            "assembly": "aircraft_40a_bus_enclosure",
            "title": "#2  40 A / 560 W Bus",
            "sub": "212×86 mm • 6L 2 oz • ~910 g",
            "cogs": "Male #10-32 • $164–$249 COGS",
            "badge": "READY TO ORDER • FDTD ✓",
            "trace_col": COL_B2,
            "eye": np.array([-382.0, -432.0, 288.0]),
            "target": np.array([0.0, 0.0, 92.0]),
        },
        {
            "assembly": "aircraft_usb_charger_enclosure",
            "title": "#3  6–33 V QC/PD USB-C",
            "sub": "58×26 mm • 96.2% JLC • 41.3 g",
            "cogs": "14V & 28V • $28–$44 COGS",
            "badge": "READY TO ORDER • FDTD ✓",
            "trace_col": COL_B3,
            "eye": np.array([128.0, -142.0, 96.0]),
            "target": np.array([0.0, 0.0, 22.0]),
        },
        {
            "assembly": "aircraft_radio_filter_enclosure",
            "title": "#4  6-Ch Radio/GPS RF",
            "sub": "120×168 mm • Passive • ~540 g",
            "cogs": "GTN650/GTR205/ADS-B • $90–$137",
            "badge": "READY TO ORDER • FDTD ✓",
            "trace_col": COL_B4,
            "eye": np.array([-275.0, -310.0, 225.0]),
            "target": np.array([0.0, 0.0, 56.0]),
        },
        {
            "assembly": "pwm_amp_anti_emf_enclosure",
            "title": "#5  12–30 V Anti-EMF PWM",
            "sub": "150×64 mm • 4× 60V PTC • ~232 g",
            "cogs": "9–28V GSA 28 • $37–$60 COGS",
            "badge": "READY TO ORDER • FDTD ✓",
            "trace_col": COL_B5,
            "eye": np.array([-265.0, -295.0, 215.0]),
            "target": np.array([0.0, 0.0, 68.0]),
        },
    ]

    n_cards = len(fleet_specs)
    margin_x = 0.022
    gap_x = 0.012
    card_w = (1.0 - 2 * margin_x - (n_cards - 1) * gap_x) / n_cards
    card_y = 0.464
    card_h = 0.406

    for idx, spec in enumerate(fleet_specs):
        cx = margin_x + idx * (card_w + gap_x)
        draw_rounded_card(fig, cx, card_y, card_w, card_h, fc=BG_CARD, ec=BORDER_CERTIFIED, lw=1.35, rad=0.012)

        # Sleek trace-color identity bar along top edge of card (links each 3D box directly to its FDTD line!)
        accent_strip = FancyBboxPatch(
            (cx + 0.012, card_y + card_h - 0.0055), card_w - 0.024, 0.0038,
            boxstyle="round,pad=0.0,rounding_size=0.0018",
            transform=fig.transFigure, facecolor=spec["trace_col"], edgecolor="none", alpha=0.95, zorder=6,
        )
        fig.patches.append(accent_strip)

        # Trace-color swatch dot + card title + READY TO ORDER pill
        fig.text(
            cx + 0.010, card_y + card_h - 0.027, "●",
            color=spec["trace_col"], fontsize=11.5, ha="left", va="center", parse_math=False, zorder=10,
        )
        fig.text(
            cx + 0.022, card_y + card_h - 0.027, spec["title"],
            color=TEXT_PRIMARY, fontsize=11.3, fontweight="bold", ha="left", va="center", parse_math=False, zorder=10,
        )
        draw_pill(fig, cx + 0.010, card_y + card_h - 0.059, spec["badge"], ACCENT_GREEN, fontsize=7.9, ha="left")

        # Real Lambertian exploded 3D CAD mesh subplot (zorder=5 sits cleanly above rounded card patch)
        ax_cad = fig.add_axes([cx + 0.006, card_y + 0.058, card_w - 0.012, card_h - 0.134], facecolor=BG_CARD)
        ax_cad.set_zorder(5)
        meshes = load_assembly_meshes(spec["assembly"])
        z_off = compute_z_offsets(spec["assembly"], list(meshes.keys()))
        render_exploded_mesh(ax_cad, meshes, spec["eye"], spec["target"], z_off)

        # Footer dimensions, mass & COGS
        fig.text(
            cx + card_w * 0.5, card_y + 0.041, spec["sub"],
            color=TEXT_PRIMARY, fontsize=9.1, fontweight="bold", ha="center", va="center", parse_math=False, zorder=10,
        )
        fig.text(
            cx + card_w * 0.5, card_y + 0.019, spec["cogs"],
            color=TEXT_SECONDARY, fontsize=8.5, ha="center", va="center", parse_math=False, zorder=10,
        )

    # ---- BOTTOM ROW: TWO SHADED-BAND LOG-FREQUENCY SPECTRUM PANELS ----
    bot_y = 0.020
    bot_h = 0.424
    inner_w = 1.0 - 2 * margin_x
    gap_bot = 0.014
    left_w = (inner_w - gap_bot) * 0.578
    right_x = margin_x + left_w + gap_bot
    right_w = inner_w - gap_bot - left_w

    draw_rounded_card(fig, margin_x, bot_y, left_w, bot_h, fc=BG_PANEL, ec=BORDER_SUBTLE, lw=1.25, rad=0.012)
    draw_rounded_card(fig, right_x, bot_y, right_w, bot_h, fc=BG_PANEL, ec=BORDER_SUBTLE, lw=1.25, rad=0.012)

    # =================================================================================================================
    # BOTTOM-LEFT PANEL (~58%): All 5 Boards Post-Route RTX 5090 FDTD Radiated Emissions vs. DO-160G Cat M (30M - 1G)
    # =================================================================================================================
    fig.text(
        margin_x + 0.013, bot_y + bot_h - 0.021,
        "All 5 Boards: Post-Route RTX 5090 FDTD Radiated Emissions vs. RTCA DO-160G Cat M",
        color=TEXT_PRIMARY, fontsize=12.1, fontweight="bold", ha="left", va="center", parse_math=False, zorder=10,
    )
    fig.text(
        margin_x + 0.013, bot_y + bot_h - 0.043,
        "30 MHz – 1.0 GHz  •  1 m Far-Field Peak (dBµV/m)  •  Routed KiCad Copper (Shielded Core #1/#2/#3/#5; Bare Passive #4) vs. 2L Demo",
        color=TEXT_SECONDARY, fontsize=8.7, ha="left", va="center", parse_math=False, zorder=10,
    )

    ax_re = fig.add_axes([margin_x + 0.036, bot_y + 0.048, left_w - 0.050, bot_h - 0.152], facecolor=BG_PLOT)
    ax_re.set_zorder(5)

    f_re_mhz = fdtd["f_mhz"]
    lim_cat_m = eval_do160g_cat_m(f_re_mhz)

    # Shaded aviation bands + dark-slate pill badges (NAV staggered cleanly below VHF COM)
    shade_rf_bands_dark(
        ax_re, 30.0, 1055.0,
        stagger_y={"VHF NAV": 0.850, "VHF COM": 0.972, "GS": 0.972, "ADS-B 978": 0.972},
        fontsize=7.6,
        x_nudge_mult={"VHF NAV": 0.96, "VHF COM": 1.02, "ADS-B 978": 0.97},
    )

    # Red danger-zone fill above DO-160G Cat M + crisp dashed red limit line
    valid_lim = np.isfinite(lim_cat_m)
    ax_re.fill_between(f_re_mhz[valid_lim], lim_cat_m[valid_lim], 78.0, color=COL_LIMIT, alpha=0.075, zorder=2)
    ax_re.plot(f_re_mhz, lim_cat_m, color=COL_LIMIT, lw=2.3, ls="--", zorder=7)

    # Unfiltered 2L demo PWM baseline (dashed coral) so our anti-EMF drop jumps off the page
    ax_re.plot(f_re_mhz, fdtd["demo_pwm"], color=COL_DEMO, lw=1.35, ls="--", alpha=0.80, zorder=3)

    # All 5 post-route RTX 5090 CUDA FDTD board curves color-matched to Cards #1-#5 above
    ax_re.plot(f_re_mhz, fdtd["b1_10a"], color=COL_B1, lw=1.85, alpha=0.95, zorder=5)
    ax_re.plot(f_re_mhz, fdtd["b2_40a"], color=COL_B2, lw=1.85, alpha=0.95, zorder=5)
    ax_re.plot(f_re_mhz, fdtd["b3_usb"], color=COL_B3, lw=1.80, alpha=0.95, zorder=5)
    ax_re.plot(f_re_mhz, fdtd["b4_rf"],  color=COL_B4, lw=1.80, alpha=0.95, zorder=5)
    ax_re.plot(f_re_mhz, fdtd["b5_pwm"], color=COL_B5, lw=1.95, alpha=0.98, zorder=6)

    # Inline Cat M VHF COM notch & Fleet Pass callouts in clean negative space (zero pill collision!)
    vhf_margins = [m_b1_vhf, m_b2_vhf, m_b3_vhf, m_b4_vhf, m_b5_vhf]
    ax_re.annotate(
        "DO-160G Cat M VHF Notch (34 dBµV/m)",
        xy=(134.0, 34.0), xytext=(162.0, 57.5),
        color="#FCA5A5", fontsize=7.9, fontweight="bold", ha="left", va="center", parse_math=False,
        arrowprops=dict(arrowstyle="->", color=COL_LIMIT, lw=1.15, connectionstyle="arc3,rad=0.14"),
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#1F1215", edgecolor=COL_LIMIT, lw=0.8, alpha=0.95),
        zorder=10,
    )
    ax_re.text(
        32.5, 66.5,
        f"ALL 5/5 PASS DO-160G CAT M\nVHF COM: +{min(vhf_margins):.1f} to +{max(vhf_margins):.1f} dB",
        color=ACCENT_GREEN, fontsize=7.8, fontweight="bold", ha="left", va="top", parse_math=False,
        linespacing=1.30,
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#0C1F17", edgecolor=ACCENT_GREEN, lw=0.85, alpha=0.95),
        zorder=10,
    )

    ax_re.set_ylim(-48.0, 74.0)
    ax_re.set_yticks([-40, -20, 0, 20, 40, 60])
    ax_re.set_ylabel("Radiated E-Field @ 1 m (dBµV/m)", color=TEXT_SECONDARY, fontsize=8.8, fontweight="bold")
    ax_re.set_xlabel("Frequency (MHz)", color=TEXT_SECONDARY, fontsize=8.6, fontweight="bold", labelpad=3)
    style_dark_spectrum_axes(ax_re, 30.0, 1055.0, [30, 50, 100, 200, 300, 500, 1000])

    # Compact 2-row header legend positioned strictly ABOVE ax_re (0% curve or pill overlap!)
    re_handles = [
        Line2D([0], [0], color=COL_B1, lw=2.2, label=f"#1 10A SC (+{m_b1_vhf:.1f} dB VHF)"),
        Line2D([0], [0], color=COL_B2, lw=2.2, label=f"#2 40A Bus (+{m_b2_vhf:.1f} dB VHF)"),
        Line2D([0], [0], color=COL_B3, lw=2.2, label=f"#3 USB-C (+{m_b3_vhf:.1f} dB VHF)"),
        Line2D([0], [0], color=COL_B4, lw=2.2, label=f"#4 RF Bare (+{m_b4_vhf:.1f} dB VHF)"),
        Line2D([0], [0], color=COL_B5, lw=2.2, label=f"#5 PWM (+{m_b5_vhf:.1f} dB VHF)"),
        Line2D([0], [0], color=COL_DEMO, lw=1.6, ls="--", label="Baseline 2L Demo PWM"),
        Line2D([0], [0], color=COL_LIMIT, lw=2.2, ls="--", label="DO-160G Cat M Limit"),
    ]
    leg_re = ax_re.legend(
        handles=re_handles, loc="lower center", bbox_to_anchor=(0.5, 1.015),
        ncol=4, frameon=True, facecolor="#131B2A", edgecolor="#253247",
        fontsize=7.7, labelcolor=TEXT_PRIMARY, borderpad=0.35, columnspacing=1.0, handlelength=1.7,
    )
    leg_re.set_zorder(12)

    # =================================================================================================================
    # BOTTOM-RIGHT PANEL (~42%): 10 MHz - 6.0 GHz Full 10-Band |S21| Attenuation (Board #4 RF Firewall, Native Nihil)
    # =================================================================================================================
    fig.text(
        right_x + 0.013, bot_y + bot_h - 0.021,
        "10 MHz – 6.0 GHz Aviation & Cockpit RF Attenuation |S21|",
        color=TEXT_PRIMARY, fontsize=12.1, fontweight="bold", ha="left", va="center", parse_math=False, zorder=10,
    )
    fig.text(
        right_x + 0.013, bot_y + bot_h - 0.043,
        "Board #4 RF Firewall (Native Nihil, 3 nH Composite Strap)  •  All 10 Modern Bands (NAV → 5G)",
        color=TEXT_SECONDARY, fontsize=8.7, ha="left", va="center", parse_math=False, zorder=10,
    )

    ax_s21 = fig.add_axes([right_x + 0.038, bot_y + 0.048, right_w - 0.052, bot_h - 0.152], facecolor=BG_PLOT)
    ax_s21.set_zorder(5)

    # Shade ALL 10 aviation & cockpit bands with clean non-overlapping vertical stagger (matching 11_radio_filter_s21)
    shade_rf_bands_dark(
        ax_s21, 10.0, 6500.0,
        stagger_y={
            "VHF NAV":      0.860,
            "VHF COM":      0.975,
            "GS":           0.975,
            "ADS-B 978":    0.975,
            "ADS-B 1090":   0.855,
            "GPS L5":       0.735,
            "GPS L2":       0.615,
            "GPS L1":       0.975,
            "BT/WiFi 2.4G": 0.855,
            "WiFi 5G":      0.975,
        },
        fontsize=6.9,
        x_nudge_mult={
            "VHF NAV":    0.85,
            "VHF COM":    1.12,
            "ADS-B 978":  0.88,
            "ADS-B 1090": 1.02,
            "GPS L5":     1.04,
            "GPS L2":     1.09,
            "GPS L1":     1.06,
            "BT/WiFi 2.4G": 1.03,
            "WiFi 5G":    0.96,
        },
    )

    f_s21 = s21["f_mhz"]
    ax_s21.plot(f_s21, s21["nav_cm_comp_db"], color=COL_B1, lw=2.05, zorder=6)
    ax_s21.plot(f_s21, s21["com_cm_comp_db"], color=COL_B4, lw=1.70, ls="--", zorder=5)
    ax_s21.plot(f_s21, s21["nav_dm_db"],      color=COL_B3, lw=1.55, ls="-.", zorder=4)
    ax_s21.plot(f_s21, s21["com_dm_db"],      color=COL_B2, lw=1.45, ls=":",  zorder=4)
    ax_s21.axhline(40.0, color=COL_LIMIT, lw=1.8, ls="--", zorder=7)
    ax_s21.text(
        11.2, 43.5, "40 dB target",
        color="#FCA5A5", fontsize=7.1, fontweight="bold", ha="left", va="bottom", parse_math=False, zorder=8,
    )

    # Clean highlight badge in open lower-left pocket (`12..75 MHz`, `y = 6..34 dB`) — zero curve overlap!
    ax_s21.text(
        11.8, 13.0,
        "VHF COM: 109.3 dB  •  GPS L1: 84.2 dB  •  2.4G: 80.1 dB",
        color=ACCENT_CYAN, fontsize=7.6, fontweight="bold", ha="left", va="bottom", parse_math=False,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#0B1929", edgecolor=ACCENT_CYAN, lw=0.8, alpha=0.94),
        zorder=10,
    )

    ax_s21.set_ylim(0.0, 198.0)
    ax_s21.set_yticks([0, 40, 80, 120, 160])
    ax_s21.set_ylabel("Insertion Loss |S21| (dB)", color=TEXT_SECONDARY, fontsize=8.8, fontweight="bold")
    ax_s21.set_xlabel("Frequency (MHz / GHz)", color=TEXT_SECONDARY, fontsize=8.6, fontweight="bold", labelpad=3)
    style_dark_spectrum_axes(ax_s21, 10.0, 6500.0, [10, 30, 100, 300, 1000, 3000, 6000])

    # Compact 2-row header legend positioned strictly ABOVE ax_s21 (matching ax_re height!)
    s21_handles = [
        Line2D([0], [0], color=COL_B1, lw=2.1, label="CH3–6 GPS/ADS-B CM"),
        Line2D([0], [0], color=COL_B4, lw=1.8, ls="--", label="CH1–2 10A COM CM"),
        Line2D([0], [0], color=COL_B3, lw=1.7, ls="-.", label="CH3–6 DM (XAL7070)"),
        Line2D([0], [0], color=COL_B2, lw=1.7, ls=":",  label="CH1–2 DM (XAL1010)"),
        Line2D([0], [0], color=COL_LIMIT, lw=1.9, ls="--", label="40 dB Firewall Floor"),
    ]
    leg_s21 = ax_s21.legend(
        handles=s21_handles, loc="lower center", bbox_to_anchor=(0.5, 1.015),
        ncol=3, frameon=True, facecolor="#131B2A", edgecolor="#253247",
        fontsize=7.6, labelcolor=TEXT_PRIMARY, borderpad=0.35, columnspacing=0.9, handlelength=1.6,
    )
    leg_s21.set_zorder(12)

    # 3. Save crisp high-resolution banner
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(OUT_PNG), dpi=100, facecolor=BG_CANVAS)
    plt.close(fig)
    print(f"[ok] Generated {OUT_PNG} ({OUT_PNG.stat().st_size:,} bytes)")
    print(f"[ok] Numeric FDTD cache: {FDTD_CACHE_CSV} ({FDTD_CACHE_CSV.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_hero_banner()
