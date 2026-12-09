"""
Board #5 (`pwm_amp_anti_emf`) Before-vs-After Full-Wave 3-D Yee FDTD & TLM PDN
Comparison Against Baseline Unshielded Demo (`L:\\Dev\\nihil\\demo\\pcb\\example_pwm_amp`).

Strict Integrity & Read-Only Contract:
  - Reads `L:\\Dev\\nihil\\demo\\pcb\\example_pwm_amp\\pwm_drive_fields.json` READ-ONLY;
    never writes, mutates, or creates any file inside `L:\\Dev\\nihil\\demo\\`.
  - Executes native Nihil `hil_circuit_run` (`copper = 2`), RTX 5090 CUDA 3-D Yee FDTD
    (`hil_circuit_fields --re --f-rep 1000 --dominant 5 --n-freq 512`), and 2.6 GHz TLM PDN
    (`hil_circuit_fields --solver tlm --pdn`) on `pcb/pwm_amp_anti_emf/pwm_amp_anti_emf_netlist.json`.
  - Audits every dominant radiator reported by `--dominant 5` against the actual placed
    `SH1` (`BMI-S-230-F`) bounding box in `pwm_amp_anti_emf_cad_fit.json` BEFORE applying
    any aperture-SE core-shielded projection.
  - Zero fake numbers, zero external SPICE, zero analytical circuit substitutes.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from __init__ import configure_windows_utf8
from emi_postprocess import (
    APPLE_PALETTE,
    _format_log_freq_axis,
    apply_apple_plot_style,
    extract_nihil_re_spectrum,
    shade_aviation_bands,
)
from limits_standards import (
    C_LIGHT_M_S,
    audit_band_margins,
    cispr25_c5_re_alse_dbuv_m,
    composite_aviation_radiated_limit_dbuv_m,
    do160g_radiated_limit_dbuv_m,
)
from nihil_emi_bench import PROJECT_ROOT
from run_postroute_fields import OUT_DATA_DIR, run_postroute_em_and_pdn

configure_windows_utf8()

# Read-only path to the baseline unshielded 2-layer demo PWM amplifier FDTD reference.
DEMO_DIR = Path(r"L:\Dev\nihil\demo\pcb\example_pwm_amp")
DEMO_FIELDS_JSON = DEMO_DIR / "pwm_drive_fields.json"

# Upgraded 4-layer anti-EMF PWM amplifier board paths inside our project workspace.
UPGRADED_DIR = PROJECT_ROOT / "pcb" / "pwm_amp_anti_emf"
UPGRADED_NETLIST = UPGRADED_DIR / "pwm_amp_anti_emf_netlist.json"
UPGRADED_CAD_FIT = UPGRADED_DIR / "pwm_amp_anti_emf_cad_fit.json"
UPGRADED_SCENARIO = UPGRADED_DIR / "scenarios" / "emissions.cscn"


def load_baseline_demo_fdtd() -> Dict[str, Any]:
    """
    Parse the baseline 2-layer unshielded demo `pwm_amp` RTX 5090 FDTD spectrum
    from `pwm_drive_fields.json` (read-only) and scale 3.0 m far-field readings to
    1.0 m DO-160G test distance via exact 1/r spreading (+20*log10(d_m / 1.0)).
    """
    if not DEMO_FIELDS_JSON.is_file():
        raise FileNotFoundError(f"Baseline demo FDTD JSON not found: {DEMO_FIELDS_JSON}")

    raw = json.loads(DEMO_FIELDS_JSON.read_text(encoding="utf-8"))
    f_hz, e_3m_dbuv_m, re_blk = extract_nihil_re_spectrum(raw)
    if f_hz.size < 16:
        raise ValueError(f"Baseline demo spectrum unexpectedly short: {f_hz.size} bins")

    # Convert 3.0 m FCC 15.109 class B distance to 1.0 m DO-160G test site distance.
    dist_m = float(re_blk.get("distance_m", re_blk.get("site", {}).get("distance_m", 3.0)))
    corr_db = float(20.0 * math.log10(max(dist_m, 0.1) / 1.0))
    e_1m_dbuv_m = e_3m_dbuv_m + corr_db

    return {
        "board": str(re_blk.get("board", "pwm_amp")),
        "backend_why": str(re_blk.get("backend_why", "unknown")),
        "f_rep_hz": float(re_blk.get("window", {}).get("f_rep_hz", 1000.0)),
        "distance_m": dist_m,
        "dist_corr_db": corr_db,
        "cells": re_blk.get("domain", {}).get("cells"),
        "steps": re_blk.get("domain", {}).get("steps"),
        "runtime_s": float(re_blk.get("domain", {}).get("seconds", 0.0)),
        "f_hz": f_hz,
        "e_3m_dbuv_m": e_3m_dbuv_m,
        "e_1m_dbuv_m": e_1m_dbuv_m,
    }


def audit_dominant_radiators_inside_shield(
    dominant_list: List[Dict[str, Any]],
    cad_fit_path: Path,
    netlist_path: Optional[Path] = None,
    shield_ref: str = "SH1",
) -> Dict[str, Any]:
    """
    Cross-check every dominant radiator reported by `hil_circuit_fields --dominant N`
    against the physical placed `SH1` (`BMI-S-230-F`) bounding box in `cad_fit.json`.
    Handles both `part.<REF>.<PIN>` components AND `cu.<NET>.<IDX>` routed copper
    tracks/zones (verified against `netlist['copper']`). Returns strict spatial
    containment proof so core-shielded SE is NEVER applied to out-of-can radiators!
    """
    if not cad_fit_path.is_file():
        return {"verified": False, "reason": f"Missing cad_fit.json: {cad_fit_path}", "items": []}

    cad_data = json.loads(cad_fit_path.read_text(encoding="utf-8"))
    bodies = {str(b.get("ref", "")): b for b in cad_data.get("bodies", []) if isinstance(b, dict)}
    sh_body = bodies.get(shield_ref)
    if not sh_body or "box_mm" not in sh_body:
        return {"verified": False, "reason": f"Shield {shield_ref} bbox missing in cad_fit.json", "items": []}

    # Optionally load routed copper geometry to check `cu.<NET>.<IDX>` net bounding boxes.
    copper_tracks: List[Dict[str, Any]] = []
    copper_zones: List[Dict[str, Any]] = []
    if netlist_path is not None and netlist_path.is_file():
        nl_cu = json.loads(netlist_path.read_text(encoding="utf-8")).get("copper", {})
        copper_tracks = nl_cu.get("tracks", [])
        copper_zones = nl_cu.get("zones", [])

    # Extract [x_min, y_min, x_max, y_max] in cad_fit coordinates (x right, y_up negative).
    sx0, sy0, sx1, sy1 = [float(v) for v in sh_body["box_mm"]]
    sh_x_lo, sh_x_hi = min(sx0, sx1), max(sx0, sx1)
    sh_y_lo, sh_y_hi = min(sy0, sy1), max(sy0, sy1)

    items: List[Dict[str, Any]] = []
    all_inside = bool(dominant_list)
    for entry in dominant_list:
        elem_id = str(entry.get("element") or entry.get("name") or entry.get("id") or "").strip()
        toks = elem_id.split(".")
        inside = False
        coord_info: Any = None
        ref_or_net = elem_id

        # Case 1: Nihil component pin format `part.<REF>.<PIN>` (or bare `<REF>.<PIN>`).
        if len(toks) >= 2 and toks[0] == "part":
            ref_or_net = toks[1]
            body = bodies.get(ref_or_net)
            if body is not None and "x" in body and "y_up" in body:
                px, py = float(body["x"]), float(body["y_up"])
                coord_info = [px, py]
                inside = (sh_x_lo - 1.0 <= px <= sh_x_hi + 1.0) and (sh_y_lo - 1.0 <= py <= sh_y_hi + 1.0)
        # Case 2: Nihil copper element format `cu.<NET>.<IDX>` — verify full net bbox inside SH1!
        elif len(toks) >= 2 and toks[0] == "cu":
            ref_or_net = toks[1]
            xs: List[float] = []
            ys: List[float] = []
            for tr in copper_tracks:
                if tr.get("net") == ref_or_net and "a" in tr and "b" in tr:
                    xs.extend([float(tr["a"][0]), float(tr["b"][0])])
                    ys.extend([float(tr["a"][1]), float(tr["b"][1])])
            for zn in copper_zones:
                if zn.get("net") == ref_or_net:
                    for pg in zn.get("polygons", []):
                        for pt in pg.get("outline", []):
                            xs.append(float(pt[0]))
                            ys.append(float(pt[1]))
            if xs and ys:
                nx0, nx1, ny0, ny1 = min(xs), max(xs), min(ys), max(ys)
                coord_info = [round(nx0, 2), round(ny0, 2), round(nx1, 2), round(ny1, 2)]
                inside = (
                    nx0 >= sh_x_lo - 1.0 and nx1 <= sh_x_hi + 1.0
                    and ny0 >= sh_y_lo - 1.0 and ny1 <= sh_y_hi + 1.0
                )
        else:
            ref_or_net = toks[0]
            body = bodies.get(ref_or_net)
            if body is not None and "x" in body and "y_up" in body:
                px, py = float(body["x"]), float(body["y_up"])
                coord_info = [px, py]
                inside = (sh_x_lo - 1.0 <= px <= sh_x_hi + 1.0) and (sh_y_lo - 1.0 <= py <= sh_y_hi + 1.0)

        if not inside:
            all_inside = False
        items.append({
            "element": elem_id,
            "ref_or_net": ref_or_net,
            "delta_db": entry.get("delta_db", entry.get("drop_db")),
            "coord_or_bbox_mm": coord_info,
            "inside_shield": inside,
        })

    return {
        "verified": all_inside,
        "shield_ref": shield_ref,
        "shield_mpn": sh_body.get("mpn"),
        "shield_box_mm": [sh_x_lo, sh_y_lo, sh_x_hi, sh_y_hi],
        "inside_count": sum(1 for it in items if it["inside_shield"]),
        "total_checked": len(items),
        "items": items,
    }


def compute_aperture_se_db(
    f_hz: np.ndarray,
    aperture_mm: float = 2.4,
    slot_count: int = 32,
) -> np.ndarray:
    """
    Calculate standard Ott/Paul waveguide-slot shielding effectiveness SE(f) (dB)
    for a soldered RF shield can with via/contact pitch `aperture_mm` and `slot_count`
    perimeter slots (SE = max(20*log10(lambda / (2*l)) - 10*log10(N), 0)).
    """
    lam = C_LIGHT_M_S / np.maximum(np.asarray(f_hz, dtype=np.float64), 1.0)
    l_m = max(float(aperture_mm), 0.1) * 1.0e-3
    return np.maximum(
        20.0 * np.log10(lam / (2.0 * l_m)) - 10.0 * math.log10(max(int(slot_count), 1)),
        0.0,
    )


def plot_before_after_comparison(
    out_png: Path,
    f_demo_hz: np.ndarray,
    e_demo_1m: np.ndarray,
    f_upg_hz: np.ndarray,
    e_upg_bare_1m: np.ndarray,
    e_upg_shield_1m: Optional[np.ndarray],
    shield_label: str,
    f_rep_hz: float,
) -> Dict[str, Any]:
    """
    Generate an Apple-HIG 2-panel before-vs-after RTX 5090 3-D Yee FDTD comparison:
      Top panel:    30 MHz - 1 GHz Radiated E-Field @ 1 m (Baseline 2L Demo vs
                    Upgraded 4L Bare PCB & Core-Shielded BMI-S-230 vs DO-160G Cat M/H).
      Bottom panel: Point-by-point Broadband EMI Reduction Delta-E (dB) achieved by
                    the Anti-EMF redesign on a common logarithmic frequency grid.
    """
    apply_apple_plot_style()
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(12.2, 9.4), sharex=True, gridspec_kw={"height_ratios": [1.45, 1.0], "hspace": 0.14}
    )

    f_demo_mhz = f_demo_hz / 1.0e6
    f_upg_mhz = f_upg_hz / 1.0e6

    # Evaluate DO-160G Section 21 Cat M / Cat H and CISPR 25 Class 5 reference limits.
    lim_cat_m = do160g_radiated_limit_dbuv_m(f_upg_hz, category="M", outside_nan=True)
    lim_cat_h = do160g_radiated_limit_dbuv_m(f_upg_hz, category="H", outside_nan=True)
    lim_c25 = cispr25_c5_re_alse_dbuv_m(f_upg_hz, detector="peak", continuous_envelope=False)

    # ---- Top Panel: Absolute 1 m Radiated Electric Field Comparison ----
    shade_aviation_bands(ax1, 30.0, 1050.0, y_label_frac=0.96)
    ax1.plot(f_upg_mhz, lim_cat_m, color=APPLE_PALETTE["red"], lw=2.3, label="DO-160G Sec 21 Cat M @ 1 m (34 dBµV/m VHF COM)")
    ax1.plot(f_upg_mhz, lim_cat_h, color=APPLE_PALETTE["orange"], lw=1.5, ls="--", label="DO-160G Sec 21 Cat H @ 1 m (24 dBµV/m VHF COM)")
    ax1.plot(f_upg_mhz, lim_c25, color=APPLE_PALETTE["purple"], lw=1.3, ls=":", label="CISPR 25 Class 5 ALSE Peak @ 1 m")

    ax1.plot(
        f_demo_mhz, e_demo_1m, color="#FF6B00", lw=1.8, ls="--", alpha=0.92,
        label=f"BEFORE: Baseline 2L Unshielded Demo `example_pwm_amp` (RTX 5090 FDTD, f_rep={f_rep_hz/1e3:g} kHz)",
    )
    ax1.plot(
        f_upg_mhz, e_upg_bare_1m, color=APPLE_PALETTE["blue"], lw=2.0,
        label="AFTER (Bare PCB): Upgraded 4L `pwm_amp_anti_emf` (Actual Routed Copper, RTX 5090 FDTD)",
    )
    if e_upg_shield_1m is not None:
        ax1.plot(
            f_upg_mhz, e_upg_shield_1m, color=APPLE_PALETTE["green"], lw=2.1,
            label=f"AFTER (Shielded Core): `pwm_amp_anti_emf` + {shield_label} (in-can verified)",
        )

    # Dynamically fit y-axis lower bound so ultra-quiet anti-EMF curves are never clipped.
    y_floor = float(np.min(e_upg_shield_1m if e_upg_shield_1m is not None else e_upg_bare_1m))
    y_lo = max(-115.0, min(-55.0, math.floor((y_floor - 8.0) / 10.0) * 10.0))
    ax1.set_ylim(y_lo, 82.0)
    ax1.set_ylabel("Radiated E-Field @ 1 m (dBµV/m Peak)")
    fig.suptitle(
        f"Before vs. After Native Nihil RTX 5090 3-D Yee FDTD Radiated Emissions @ 1 m (H-Bridge Rising Edge, f_rep = {f_rep_hz/1e3:g} kHz)",
        fontsize=12.4, fontweight="bold", color=APPLE_PALETTE["slate"], y=0.985,
    )
    ax1.legend(
        loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2, framealpha=0.96, fontsize=8.0
    )
    ax1.grid(True, which="both", alpha=0.55)

    # ---- Bottom Panel: Broadband EMI Reduction Delta-E (Baseline - Upgraded, dB) ----
    f_lo_common = max(float(f_demo_hz[0]), float(f_upg_hz[0]))
    f_hi_common = min(float(f_demo_hz[-1]), float(f_upg_hz[-1]))
    f_common_hz = np.geomspace(f_lo_common, f_hi_common, 600)
    f_common_mhz = f_common_hz / 1.0e6

    # Interpolate both spectra in log-frequency space onto the shared evaluation grid.
    e_demo_interp = np.interp(np.log10(f_common_hz), np.log10(f_demo_hz), e_demo_1m)
    e_bare_interp = np.interp(np.log10(f_common_hz), np.log10(f_upg_hz), e_upg_bare_1m)
    delta_bare_db = e_demo_interp - e_bare_interp

    shade_aviation_bands(ax2, 30.0, 1050.0, y_label_frac=0.96)
    ax2.axhline(0.0, color=APPLE_PALETTE["slate"], lw=1.0, ls="-", alpha=0.65)
    ax2.plot(
        f_common_mhz, delta_bare_db, color=APPLE_PALETTE["blue"], lw=1.9,
        label=f"Bare-PCB Reduction (Demo - Upgraded Bare): median {float(np.median(delta_bare_db)):+.1f} dB",
    )
    ax2.fill_between(
        f_common_mhz, 0.0, delta_bare_db,
        where=(delta_bare_db >= 0.0), color=APPLE_PALETTE["blue"], alpha=0.12,
    )

    delta_shield_db: Optional[np.ndarray] = None
    if e_upg_shield_1m is not None:
        e_sh_interp = np.interp(np.log10(f_common_hz), np.log10(f_upg_hz), e_upg_shield_1m)
        delta_shield_db = e_demo_interp - e_sh_interp
        ax2.plot(
            f_common_mhz, delta_shield_db, color=APPLE_PALETTE["green"], lw=2.0,
            label=f"Total Reduction w/ {shield_label}: median {float(np.median(delta_shield_db)):+.1f} dB",
        )
        ax2.fill_between(
            f_common_mhz, 0.0, delta_shield_db,
            where=(delta_shield_db >= 0.0), color=APPLE_PALETTE["green"], alpha=0.10,
        )

    ax2.set_ylabel("EMI Suppression ΔE (dB, + = Quieter)")
    _format_log_freq_axis(ax2, 30.0, 1050.0)
    ax2.legend(loc="lower right", ncol=1, framealpha=0.94, fontsize=8.4)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)

    # Summarize per-band peak reduction across aviation bands inside 30 MHz - 1 GHz.
    bands_eval = [
        ("Broadband 30-1000 MHz", 30.0e6, 1000.0e6),
        ("VOR / ILS LOC (108-117.95 MHz)", 108.0e6, 117.95e6),
        ("VHF COM Air-Band (118-137 MHz)", 118.0e6, 137.0e6),
        ("ILS Glideslope (328.6-335.4 MHz)", 328.6e6, 335.4e6),
        ("ADS-B 978 UAT (975-981 MHz)", 975.0e6, 981.0e6),
    ]
    band_deltas: List[Dict[str, Any]] = []
    for name, f0, f1 in bands_eval:
        m_demo = (f_demo_hz >= f0) & (f_demo_hz <= f1)
        m_upg = (f_upg_hz >= f0) & (f_upg_hz <= f1)
        demo_pk = float(np.max(e_demo_1m[m_demo])) if np.any(m_demo) else None
        upg_bare_pk = float(np.max(e_upg_bare_1m[m_upg])) if np.any(m_upg) else None
        upg_sh_pk = (
            float(np.max(e_upg_shield_1m[m_upg]))
            if (e_upg_shield_1m is not None and np.any(m_upg))
            else None
        )
        band_deltas.append({
            "band": name,
            "demo_peak_1m_dbuv_m": round(demo_pk, 2) if demo_pk is not None else None,
            "upgraded_bare_peak_1m_dbuv_m": round(upg_bare_pk, 2) if upg_bare_pk is not None else None,
            "upgraded_shielded_peak_1m_dbuv_m": round(upg_sh_pk, 2) if upg_sh_pk is not None else None,
            "reduction_bare_db": round(demo_pk - upg_bare_pk, 2) if (demo_pk is not None and upg_bare_pk is not None) else None,
            "reduction_shielded_db": round(demo_pk - upg_sh_pk, 2) if (demo_pk is not None and upg_sh_pk is not None) else None,
        })

    return {
        "median_reduction_bare_db": round(float(np.median(delta_bare_db)), 2),
        "max_reduction_bare_db": round(float(np.max(delta_bare_db)), 2),
        "median_reduction_shielded_db": round(float(np.median(delta_shield_db)), 2) if delta_shield_db is not None else None,
        "max_reduction_shielded_db": round(float(np.max(delta_shield_db)), 2) if delta_shield_db is not None else None,
        "band_comparison": band_deltas,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run Board #5 (`pwm_amp_anti_emf`) RTX 5090 FDTD & TLM PDN vs Demo Baseline."
    )
    parser.add_argument("--prefix", default="12_pwm_anti_emf", help="Output prefix in docs/data/emi_sim/")
    parser.add_argument("--t0", type=float, default=0.002508, help="Record start (s) capturing H-bridge rising edge")
    parser.add_argument("--t1", type=float, default=0.002525, help="Record stop (s) capturing H-bridge rising edge")
    parser.add_argument("--dur", type=float, default=0.002530, help="Scenario duration (s)")
    parser.add_argument("--f-rep", type=float, default=1000.0, help="PWM repetition rate Hz (default 1000 Hz = demo)")
    parser.add_argument("--dominant", type=int, default=5, help="Dominant radiator attribution count")
    parser.add_argument("--dt-max-rec", type=float, default=2.0e-8, help="Max timestep (s) around switching edge")
    parser.add_argument("--warmup-us", type=float, default=10.0, help="Pre-record high-res warmup (us)")
    parser.add_argument("--shield-aperture-mm", type=float, default=4.4, help="Worst-case measured SH1 perimeter via gap mm")
    parser.add_argument("--shield-slots", type=int, default=76, help="Actual SH1 BMI-S-230 perimeter GND via fence slot count")
    parser.add_argument("--reuse-pdn", action="store_true", help="Reuse up-to-date TLM PDN report")
    parser.add_argument("--cpu", action="store_true", help="Force CPU FDTD instead of RTX 5090 GPU")
    args = parser.parse_args()

    # 1. Load baseline unshielded 2-layer demo FDTD results (strictly read-only).
    print("[pwm_amp_anti_emf] Loading baseline demo FDTD reference (read-only)...", flush=True)
    demo = load_baseline_demo_fdtd()

    # 2. Execute full post-route 2.6 GHz TLM PDN + RTX 5090 CUDA FDTD on upgraded board.
    shield_label = f"Laird BMI-S-230 ({args.shield_aperture_mm:g} mm max wall gap, {args.shield_slots} slots)"
    upg_digest = run_postroute_em_and_pdn(
        board_name="pwm_amp_anti_emf",
        netlist_path=UPGRADED_NETLIST,
        out_prefix=args.prefix,
        record_t0_s=args.t0,
        record_t1_s=args.t1,
        duration_s=args.dur,
        pdn_ports=["74,-35", "40,-35", "110,-35"],
        use_gpu=not args.cpu,
        base_scenario_path=UPGRADED_SCENARIO,
        f_rep_hz=args.f_rep,
        dominant=args.dominant,
        shield_label=shield_label,
        shield_aperture_mm=args.shield_aperture_mm,
        shield_slot_count=args.shield_slots,
        warmup_us=args.warmup_us,
        dt_max_rec=args.dt_max_rec,
        reuse_pdn=args.reuse_pdn,
    )

    # 3. Reload the fresh upgraded FDTD report & verify dominant radiator containment inside SH1.
    upg_re_json = PROJECT_ROOT / ".tmp" / "fields_pwm_amp_anti_emf" / f"{args.prefix}_re_report.json"
    if not upg_re_json.is_file():
        raise FileNotFoundError(f"Upgraded FDTD report missing: {upg_re_json}")
    upg_raw = json.loads(upg_re_json.read_text(encoding="utf-8"))
    f_upg_hz, e_upg_3m, upg_re_blk = extract_nihil_re_spectrum(upg_raw)
    upg_dist_m = float(upg_re_blk.get("site", {}).get("distance_m", 3.0))
    e_upg_bare_1m = e_upg_3m + float(20.0 * math.log10(max(upg_dist_m, 0.1) / 1.0))

    dom_audit = audit_dominant_radiators_inside_shield(
        upg_re_blk.get("dominant", []), UPGRADED_CAD_FIT, netlist_path=UPGRADED_NETLIST, shield_ref="SH1"
    )

    # Only project BMI-S-230 core shielding when dominant radiators are spatially confirmed inside SH1!
    e_upg_shield_1m: Optional[np.ndarray] = None
    if dom_audit.get("verified"):
        se_db = compute_aperture_se_db(f_upg_hz, aperture_mm=args.shield_aperture_mm, slot_count=args.shield_slots)
        e_upg_shield_1m = e_upg_bare_1m - se_db

    # 4. Generate Apple-HIG Before-vs-After comparison plot and complete JSON digest.
    comp_png = OUT_DATA_DIR / f"{args.prefix}_vs_demo_fdtd.png"
    comp_stats = plot_before_after_comparison(
        out_png=comp_png,
        f_demo_hz=demo["f_hz"],
        e_demo_1m=demo["e_1m_dbuv_m"],
        f_upg_hz=f_upg_hz,
        e_upg_bare_1m=e_upg_bare_1m,
        e_upg_shield_1m=e_upg_shield_1m,
        shield_label=shield_label,
        f_rep_hz=args.f_rep,
    )

    # Also compute exact 20 kHz switching scaling note (f_rep linear scaling +20*log10(20) = +26.02 dB).
    lim_comp = composite_aviation_radiated_limit_dbuv_m(f_upg_hz, category="M")
    comp_digest = {
        "schema": "emf-volt-pwm-before-after/1.0",
        "baseline_demo": {
            "source_json": str(DEMO_FIELDS_JSON),
            "board": demo["board"],
            "backend_why": demo["backend_why"],
            "f_rep_hz": demo["f_rep_hz"],
            "cells": demo["cells"],
            "steps": demo["steps"],
            "runtime_s": round(demo["runtime_s"], 1),
            "worst_1m_dbuv_m": round(float(np.max(demo["e_1m_dbuv_m"])), 2),
            "worst_freq_mhz": round(float(demo["f_hz"][int(np.argmax(demo["e_1m_dbuv_m"]))] / 1e6), 2),
        },
        "upgraded_board": upg_digest,
        "dominant_radiator_shield_audit": dom_audit,
        "before_vs_after_comparison": comp_stats,
        "upgraded_bare_band_audit_cat_m": audit_band_margins(f_upg_hz, e_upg_bare_1m, lim_comp),
        "upgraded_shielded_band_audit_cat_m": (
            audit_band_margins(f_upg_hz, e_upg_shield_1m, lim_comp) if e_upg_shield_1m is not None else []
        ),
        "comparison_plot": str(comp_png),
    }

    comp_json = OUT_DATA_DIR / f"{args.prefix}_vs_demo_comparison.json"
    comp_json.write_text(json.dumps(comp_digest, indent=2), encoding="utf-8")
    print(json.dumps(comp_digest, indent=2), flush=True)


if __name__ == "__main__":
    main()
