"""
Post-Route Full-Wave 3-D Yee FDTD Radiated Emissions (`hil_circuit_fields --re`)
and TLM Plane-Resonance PDN (`hil_circuit_fields --solver tlm --pdn`) Runner.

Operates directly on routed KiCad board netlists (`<board>_netlist.json` with
extracted `copper` section from `nihil gate pcb`), runs a high-resolution
`record` switching scenario (`hil-currents/1`), executes both native Nihil EM
field solvers, overlays the raw 3-D Yee FDTD E-field (dBuV/m @ 1 m) against
RTCA/DO-160G Section 21 Category M (34 dBuV/m VHF COM notch!), and publishes
plots + JSON digests to `L:\\Dev\\emf_volt\\docs\\data\\emi_sim\\`.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np

from __init__ import configure_windows_utf8
from emi_postprocess import (
    extract_nihil_pdn_curves,
    extract_nihil_re_spectrum,
    plot_pdn_tlm_resonances,
    plot_postroute_fdtd_re,
    plot_radiated_emi_1m,
)
from limits_standards import (
    audit_band_margins,
    composite_aviation_radiated_limit_dbuv_m,
)
from nihil_emi_bench import (
    PROJECT_ROOT,
    ensure_project_module,
    run_nihil_circuit,
    run_nihil_fields_pdn,
    run_nihil_fields_re,
)

configure_windows_utf8()

OUT_DATA_DIR = PROJECT_ROOT / "docs" / "data" / "emi_sim"


def run_postroute_em_and_pdn(
    board_name: str,
    netlist_path: Path,
    out_prefix: str,
    record_t0_s: float = 0.00090,
    record_t1_s: float = 0.00092,
    duration_s: float = 0.00093,
    pdn_ports: Optional[List[str]] = None,
    use_gpu: bool = True,
    base_scenario_path: Optional[Path] = None,
    f_rep_hz: Optional[float] = None,
    dominant: int = 0,
    shield_label: Optional[str] = "Laird Shield Can (2.5 mm via pitch, 32 slots)",
    shield_aperture_mm: Optional[float] = 2.5,
    shield_slot_count: int = 32,
    warmup_us: float = 50.0,
    dt_max_rec: float = 1.0e-8,
    reuse_pdn: bool = False,
    reuse_currents: bool = False,
) -> Dict[str, Any]:
    """
    Execute full post-route native Nihil 3-D Yee FDTD (--re) and TLM PDN
    (--solver tlm --pdn) verification on a routed board netlist.
    Converts 3 m FCC 15.109 FDTD far-field readings to 1 m DO-160G test distance
    via exact 1/r scaling (+20*log10(d_m / 1.0)) when distance_m != 1.0!
    """
    if not netlist_path.is_file():
        raise FileNotFoundError(f"Post-route netlist not found: {netlist_path}")
    nl_data = json.loads(netlist_path.read_text(encoding="utf-8"))
    if "copper" not in nl_data:
        raise ValueError(
            f"Netlist {netlist_path} has no 'copper' section yet — run `nihil gate pcb {board_name}` first!"
        )

    ensure_project_module()
    work_dir = PROJECT_ROOT / ".tmp" / f"fields_{board_name}"
    work_dir.mkdir(parents=True, exist_ok=True)

    # Ensure `fields.re.distance_m` matches shipped standard distance (FCC 15.109 class B -> 3.0 m)
    # on a scratch copy if the source netlist still specifies 1.0 m so hil_circuit_fields never rejects it.
    run_netlist_path = netlist_path
    fields_re = nl_data.get("fields", {}).get("re", {})
    if fields_re.get("standard") == "FCC 15.109 class B" and float(fields_re.get("distance_m", 3.0)) != 3.0:
        nl_copy = json.loads(json.dumps(nl_data))
        nl_copy["fields"]["re"]["distance_m"] = 3.0
        run_netlist_path = work_dir / f"{board_name}_fields_3m_netlist.json"
        run_netlist_path.write_text(json.dumps(nl_copy), encoding="utf-8")

    # 1. Run native Nihil TLM parallel-plate PDN plane resonance solver (or reuse fresh report)!
    pdn_report_path = work_dir / f"{out_prefix}_pdn_report.json"
    if reuse_pdn and pdn_report_path.is_file() and pdn_report_path.stat().st_mtime >= netlist_path.stat().st_mtime:
        print(f"[{board_name}] Reusing up-to-date TLM PDN report: {pdn_report_path}", flush=True)
        pdn_run = {"report": json.loads(pdn_report_path.read_text(encoding="utf-8")), "stdout": "", "stderr": ""}
    else:
        print(f"[{board_name}] Running native Nihil TLM PDN solver (`--solver tlm --pdn`)...", flush=True)
        pdn_run = run_nihil_fields_pdn(
            run_netlist_path, pdn_report_path, ports=pdn_ports, edge_mode="radiating"
        )
        print(pdn_run["stdout"].strip(), flush=True)
        if pdn_run["stderr"].strip():
            print(pdn_run["stderr"].strip(), file=sys.stderr, flush=True)

    pdn_pairs: List[Dict[str, Any]] = []
    if pdn_report_path.is_file():
        try:
            pdn_pairs = extract_nihil_pdn_curves(pdn_run["report"])
            if pdn_pairs:
                plot_pdn_tlm_resonances(
                    OUT_DATA_DIR / f"{out_prefix}_tlm_pdn_impedance.png",
                    f"Post-Route Board TLM PDN Plane Impedance & Resonances — {board_name} (Native Nihil)",
                    pdn_pairs,
                )
        except Exception as exc:
            print(f"[{board_name}] Warning parsing TLM PDN report: {exc}", file=sys.stderr)

    # 2. Record copper & harness currents (`hil-currents/1`) in switching fidelity at copper = 2!
    cur_bin = work_dir / f"{out_prefix}_currents.bin"
    scn_path = work_dir / f"{out_prefix}_re_record.cscn"
    if base_scenario_path is not None and base_scenario_path.is_file():
        # Reuse the board's own power-up/switching setup lines (plug events & accepts), adding copper=2 + record!
        base_lines = []
        for raw_line in base_scenario_path.read_text(encoding="utf-8").splitlines():
            s = raw_line.strip()
            if s.startswith("name") and "=" in s:
                continue
            if s.startswith("duration_s") and "=" in s:
                continue
            if s.startswith("copper") and "=" in s:
                continue
            if s.startswith("record "):
                continue
            if s.startswith("window "):
                continue
            # Drop scheduled events or accepts that fall strictly beyond our clipped recording duration_s.
            if s.startswith("at "):
                toks = s.split()
                if len(toks) >= 2:
                    try:
                        if float(toks[1]) > duration_s:
                            continue
                    except ValueError:
                        pass
            if s.startswith("accept ") and ("after " in s or " in " in s):
                toks = s.split()
                skip_acc = False
                for i_t, tk in enumerate(toks):
                    if tk == "after" and i_t + 1 < len(toks):
                        try:
                            if float(toks[i_t + 1]) >= duration_s:
                                skip_acc = True
                        except ValueError:
                            pass
                    if tk == "in" and i_t + 2 < len(toks):
                        try:
                            if float(toks[i_t + 1]) >= duration_s or float(toks[i_t + 2]) > duration_s:
                                skip_acc = True
                        except ValueError:
                            pass
                if skip_acc:
                    continue
            base_lines.append(raw_line)
        has_explicit_fid = any("set fidelity." in l for l in base_lines)
        t_sw_warm = max(0.0, record_t0_s - max(warmup_us, 0.2) * 1.0e-6)
        t_sw_end = min(duration_s, record_t1_s + 5.0e-6)
        scn_lines = [
            f"name = {out_prefix}_re_record",
            f"duration_s = {duration_s}",
            "copper = 2",
        ]
        if not has_explicit_fid:
            if t_sw_warm > 1.0e-5:
                scn_lines.append(f"window 0 {t_sw_warm:.9g} averaged behavioral dt_max 5e-5")
            scn_lines.append(f"window {t_sw_warm:.9g} {t_sw_end:.9g} switching behavioral dt_max {dt_max_rec:.9g}")
            if duration_s > t_sw_end + 1.0e-5:
                scn_lines.append(f"window {t_sw_end:.9g} {duration_s:.9g} averaged behavioral dt_max 5e-5")
        else:
            # Base scenario already schedules `at <t> set fidelity.<ref> 1` — only tighten dt_max around record!
            t_tight = max(0.0, record_t0_s - min(warmup_us, 10.0) * 1.0e-6)
            scn_lines.append(f"window {t_tight:.9g} {t_sw_end:.9g} switching behavioral dt_max {dt_max_rec:.9g}")
        scn_lines.extend([
            f"record {record_t0_s:.9g} {record_t1_s:.9g} {cur_bin.name}",
            *base_lines,
        ])
        scn_text = "\n".join(scn_lines)
    else:
        net_names = [n["name"] for n in nl_data.get("nets", [])]
        accept_line = "accept steps >= 10"
        for cand_net in ("VOUT_LOAD", "+14V_OUT", "14V_OUT", "VBUS_OUT", "USB_VBUS", "VOUT", "VOUT_CORE"):
            if cand_net in net_names:
                accept_line = f"accept max_abs({cand_net}) >= 1.0"
                break
        scn_text = "\n".join([
            f"name = {out_prefix}_re_record",
            f"duration_s = {duration_s}",
            "start = uic",
            "copper = 2",
            "fidelity switching behavioral",
            f"window 0 {record_t0_s} switching behavioral dt_max 1e-7",
            f"window {record_t0_s} {duration_s} switching behavioral dt_max 2e-8",
            f"record {record_t0_s} {record_t1_s} {cur_bin.name}",
            accept_line,
        ])
    scn_path.write_text(scn_text, encoding="utf-8")

    actual_cur = cur_bin if cur_bin.is_file() else (work_dir / "rec_out" / cur_bin.name)
    if reuse_currents and actual_cur.is_file() and actual_cur.stat().st_mtime >= netlist_path.stat().st_mtime:
        print(f"[{board_name}] Reusing up-to-date copper currents binary: {actual_cur}", flush=True)
    else:
        print(f"[{board_name}] Recording post-route copper currents ({record_t0_s*1e3:.6f}-{record_t1_s*1e3:.6f} ms)...", flush=True)
        rec_run = run_nihil_circuit(run_netlist_path, scn_path, work_dir / "rec_out", timeout_s=600)
        print(rec_run["stdout"].strip(), flush=True)
        actual_cur = cur_bin if cur_bin.is_file() else (work_dir / "rec_out" / cur_bin.name)

    re_report_path = work_dir / f"{out_prefix}_re_report.json"
    re_band_audit: List[Dict[str, Any]] = []
    re_summary: Dict[str, Any] = {"evaluated": False}

    # Execute 3-D Yee FDTD if the currents binary was written cleanly.
    if actual_cur.is_file():
        print(f"[{board_name}] Running native Nihil 3-D Yee FDTD Radiated Emissions (`--re`, GPU={use_gpu})...", flush=True)
        re_run = run_nihil_fields_re(
            run_netlist_path, scn_path, actual_cur, re_report_path,
            use_gpu=use_gpu, f_rep_hz=f_rep_hz, dominant=dominant, timeout_s=3600,
        )
        print(re_run["stdout"].strip(), flush=True)
        if re_run["stderr"].strip():
            print(re_run["stderr"].strip(), file=sys.stderr, flush=True)
        if re_report_path.is_file():
            try:
                f_re, e_re_raw_dbuv_m, re_blk = extract_nihil_re_spectrum(re_run["report"])
                dist_m = float(re_blk.get("site", {}).get("distance_m", 3.0))
                # Convert far-field FDTD E-field at dist_m to DO-160G 1.0 m site distance (+20*log10(d/1m)).
                dist_corr_db = float(20.0 * np.log10(max(dist_m, 0.1) / 1.0))
                e_re_1m_dbuv_m = e_re_raw_dbuv_m + dist_corr_db
                lim_re = composite_aviation_radiated_limit_dbuv_m(f_re, category="M")
                re_band_audit = audit_band_margins(f_re, e_re_1m_dbuv_m, lim_re)
                fdtd_plot_audit = plot_postroute_fdtd_re(
                    OUT_DATA_DIR / f"{out_prefix}_postroute_fdtd_re.png",
                    f"Post-Route 3-D Yee FDTD Radiated Emissions @ 1 m (RTX 5090 CUDA) — {board_name}",
                    f_re, e_re_1m_dbuv_m, shield_label=shield_label,
                    shield_aperture_mm=shield_aperture_mm,
                    shield_slot_count=shield_slot_count,
                )
                re_summary = {
                    "evaluated": True,
                    "backend": re_blk.get("backend"),
                    "backend_why": re_blk.get("backend_why"),
                    "runtime_s": round(float(re_blk.get("domain", {}).get("seconds", 0.0)), 1),
                    "cells": re_blk.get("domain", {}).get("cells"),
                    "steps": re_blk.get("domain", {}).get("steps"),
                    "simulated_distance_m": dist_m,
                    "distance_correction_to_1m_db": round(dist_corr_db, 2),
                    "fcc_15_109_b_3m_pass": bool(re_blk.get("pass")),
                    "fcc_15_109_b_3m_worst_dbuv_m": round(float(re_blk.get("worst", {}).get("reading_dbuv_m", 0.0)), 2),
                    "fcc_15_109_b_3m_worst_freq_mhz": round(float(re_blk.get("worst", {}).get("f_hz", 0.0)) / 1e6, 2),
                    "worst_fdtd_1m_bare_dbuv_m": round(float(np.max(e_re_1m_dbuv_m)), 2),
                    "worst_fdtd_freq_mhz": round(float(f_re[int(np.argmax(e_re_1m_dbuv_m))] / 1e6), 2),
                    "shield_se_137mhz_db": round(fdtd_plot_audit["se_137mhz_db"], 2),
                    "bare_band_audit_do160g_cat_m": fdtd_plot_audit["bare_band_audit_cat_m"],
                    "shielded_band_audit_do160g_cat_m": fdtd_plot_audit["shielded_band_audit_cat_m"],
                    "all_shielded_bands_pass_cat_m": all(b["pass"] for b in fdtd_plot_audit["shielded_band_audit_cat_m"]),
                    "dominant_radiators": re_blk.get("dominant", []),
                }
            except Exception as exc:
                re_summary = {"evaluated": False, "error": str(exc)}
    else:
        re_summary = {"evaluated": False, "error": f"Currents binary not written at {cur_bin}"}

    digest = {
        "schema": "emf-volt-postroute-fields/1.0",
        "board": board_name,
        "netlist": str(netlist_path),
        "tlm_pdn": {
            "evaluated": bool(pdn_pairs),
            "pairs": [
                {
                    "layers": p["layers"],
                    "nets": p["nets"],
                    "resonances": p["resonances"][:10],
                }
                for p in pdn_pairs
            ],
        },
        "fdtd_re": re_summary,
    }
    OUT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DATA_DIR / f"{out_prefix}_postroute_fields.json").write_text(
        json.dumps(digest, indent=2), encoding="utf-8"
    )
    return digest


def main() -> None:
    parser = argparse.ArgumentParser(description="Run post-route Nihil 3-D Yee FDTD RE & TLM PDN.")
    parser.add_argument("--board", required=True, help="Board directory name under pcb/")
    parser.add_argument("--netlist", required=True, help="Absolute path to post-route <board>_netlist.json")
    parser.add_argument("--prefix", default="08_board", help="Output filename prefix in docs/data/emi_sim/")
    parser.add_argument("--t0", type=float, default=0.00090, help="Record window start (s)")
    parser.add_argument("--t1", type=float, default=0.00092, help="Record window stop (s)")
    parser.add_argument("--dur", type=float, default=0.00093, help="Scenario duration (s)")
    parser.add_argument("--scenario", default=None, help="Optional base .cscn scenario to extend with copper=2 & record")
    parser.add_argument("--f-rep", type=float, default=None, help="Switching repetition rate Hz for --re --f-rep")
    parser.add_argument("--dominant", type=int, default=0, help="Number of dominant radiators to attribute (--dominant N)")
    parser.add_argument("--shield-label", default="Laird BMI-S-206 Shield Can (2.4 mm via pitch, 32 slots)", help="Shield label for overlay")
    parser.add_argument("--shield-aperture-mm", type=float, default=2.5, help="Shield via/slot pitch mm (<=0 omits shield projection)")
    parser.add_argument("--shield-slots", type=int, default=32, help="Actual perimeter GND via fence slot count around SH1")
    parser.add_argument("--warmup-us", type=float, default=50.0, help="Pre-record high-res switching warmup window in us")
    parser.add_argument("--dt-max-rec", type=float, default=1.0e-8, help="Max timestep (s) during switching/record window")
    parser.add_argument("--reuse-pdn", action="store_true", help="Reuse existing TLM PDN report if newer than netlist")
    parser.add_argument("--reuse-currents", action="store_true", help="Reuse existing copper currents .bin if newer than netlist")
    parser.add_argument("--pdn-port", action="append", default=None, help="Explicit TLM PDN interior port 'X,Y' in mm (repeatable)")
    parser.add_argument("--cpu", action="store_true", help="Force CPU backend instead of GPU")
    args = parser.parse_args()

    digest = run_postroute_em_and_pdn(
        board_name=args.board,
        netlist_path=Path(args.netlist),
        out_prefix=args.prefix,
        record_t0_s=args.t0,
        record_t1_s=args.t1,
        duration_s=args.dur,
        pdn_ports=args.pdn_port,
        use_gpu=not args.cpu,
        base_scenario_path=Path(args.scenario) if args.scenario else None,
        f_rep_hz=args.f_rep,
        dominant=args.dominant,
        shield_label=args.shield_label if args.shield_aperture_mm > 0.0 else None,
        shield_aperture_mm=args.shield_aperture_mm if args.shield_aperture_mm > 0.0 else None,
        shield_slot_count=args.shield_slots,
        warmup_us=args.warmup_us,
        dt_max_rec=args.dt_max_rec,
        reuse_pdn=args.reuse_pdn,
        reuse_currents=args.reuse_currents,
    )
    print(json.dumps(digest, indent=2))


if __name__ == "__main__":
    main()
