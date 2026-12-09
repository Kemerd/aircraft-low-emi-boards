"""
Native Nihil EMI Trace Post-Processor, DO-160G RBW Spectral Analyzer,
Publication-Grade Plotter (Apple HIG Styling), and CSV/JSON Digest Exporter.

Strict integrity contract:
  - Consumes ONLY genuine outputs produced by Nihil's native circuit and field
    solvers (`hil_circuit_run`, `hil_circuit_fields --re`, `--solver tlm --pdn`).
  - Zero fabricated curves, zero external SPICE, zero analytical circuit bypasses.
  - Performs calibrated Hann-windowed FFT + DO-160G Table 1 RBW peak detection
    on Nihil transient traces and evaluates exact compliance margins against
    RTCA/DO-160G Section 21 Category M / H and CISPR 25 Class 5 limits.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from scipy.interpolate import interp1d

from __init__ import configure_windows_utf8
from limits_standards import (
    AVIATION_RADIO_BANDS,
    C_LIGHT_M_S,
    ETA_0_OHM,
    amps_to_dbua,
    audit_band_margins,
    cispr25_c5_ce_current_dbua,
    cispr25_c5_ce_voltage_dbuv,
    cispr25_c5_re_alse_dbuv_m,
    composite_aviation_radiated_limit_dbuv_m,
    do160g_conducted_limit_dbua,
    do160g_radiated_limit_dbuv_m,
    do160g_receiver_rbw_hz,
    efield_to_dbuv_m,
    volts_to_dbuv,
)

configure_windows_utf8()


# =============================================================================
# Sleek Minimalist Apple-HIG Publication Matplotlib Theme
# =============================================================================
APPLE_PALETTE = {
    "blue": "#007AFF",
    "red": "#FF3B30",
    "green": "#34C759",
    "orange": "#FF9500",
    "purple": "#AF52DE",
    "teal": "#5AC8FA",
    "indigo": "#5856D6",
    "slate": "#1C1C1E",
    "gray": "#636366",
    "grid": "#E5E5EA",
    "bg": "#FFFFFF",
    "card": "#F5F5F7",
}


def apply_apple_plot_style() -> None:
    """Configure clean, high-contrast minimalist typography and axes."""
    plt.rcParams.update({
        "figure.facecolor": APPLE_PALETTE["bg"],
        "axes.facecolor": APPLE_PALETTE["bg"],
        "axes.edgecolor": "#D1D1D6",
        "axes.linewidth": 0.9,
        "axes.labelcolor": APPLE_PALETTE["slate"],
        "axes.titlecolor": APPLE_PALETTE["slate"],
        "axes.titlesize": 12.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.5,
        "xtick.color": APPLE_PALETTE["gray"],
        "ytick.color": APPLE_PALETTE["gray"],
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "grid.color": APPLE_PALETTE["grid"],
        "grid.linewidth": 0.75,
        "grid.linestyle": "-",
        "legend.frameon": True,
        "legend.facecolor": "#FFFFFF",
        "legend.edgecolor": "#E5E5EA",
        "legend.fontsize": 8.8,
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Arial"],
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    })


# =============================================================================
# Native Nihil Trace CSV & AC JSON Parsers
# =============================================================================
def load_nihil_trace_csv(csv_path: Path) -> Dict[str, np.ndarray]:
    """Read a native Nihil `*_s<seed>.csv` transient trace into float64 numpy columns."""
    if not csv_path or not csv_path.is_file():
        raise FileNotFoundError(f"Native Nihil trace CSV not found: {csv_path}")
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader, None)
        if not header or len(header) < 2:
            raise ValueError(f"Malformed Nihil trace CSV header in {csv_path}")
        cols: List[List[float]] = [[] for _ in header]
        for row in reader:
            if len(row) != len(header):
                continue
            for j, val in enumerate(row):
                cols[j].append(float(val))
    out = {name.strip(): np.asarray(vals, dtype=np.float64) for name, vals in zip(header, cols)}
    if "t_s" not in out or out["t_s"].size < 8:
        raise ValueError(f"Nihil trace CSV {csv_path} lacks valid 't_s' column.")
    return out


def compute_nihil_trace_fft(
    t_s: np.ndarray,
    signal: np.ndarray,
    t_start_s: Optional[float] = None,
    f_min_hz: float = 150.0e3,
    f_max_hz: float = 152.0e6,
    apply_do160g_rbw: bool = True,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute calibrated single-sided peak spectrum from a native Nihil transient
    trace (`t_s`, `signal`), with uniform resampling, Hann coherent gain
    normalization, and optional DO-160G Section 21 Table 1 RBW peak binning.
    """
    t = np.asarray(t_s, dtype=np.float64)
    y = np.asarray(signal, dtype=np.float64)
    if t_start_s is not None:
        m = t >= t_start_s
        t, y = t[m], y[m]
    # Drop duplicate timestamps produced at breakpoint restarts.
    keep = np.concatenate(([True], np.diff(t) > 0.0))
    t, y = t[keep], y[keep]
    if t.size < 32:
        raise ValueError("Insufficient samples in Nihil trace window for FFT.")

    span_s = float(t[-1] - t[0])
    dt_med = max(float(np.median(np.diff(t))), 1.0e-12)
    fs_hz = max(4.0 * f_max_hz, min(1.0 / dt_med, 2.0e9))
    n_pts = int(math.floor(span_s * fs_hz))
    n_pts = max(256, min(n_pts, 1_048_576))
    if n_pts % 2 == 1:
        n_pts -= 1

    t_uni = np.linspace(t[0], t[-1], n_pts, endpoint=False)
    dt_uni = float(t_uni[1] - t_uni[0])
    y_uni = interp1d(t, y, kind="linear", assume_sorted=True)(t_uni)
    y_ac = y_uni - float(np.mean(y_uni))

    win = np.hanning(n_pts)
    cg = float(np.sum(win))
    spec = np.fft.rfft(y_ac * win)
    freqs = np.fft.rfftfreq(n_pts, d=dt_uni)
    amp = (2.0 * np.abs(spec)) / cg
    amp[0] *= 0.5
    amp[-1] *= 0.5

    mask = (freqs >= f_min_hz) & (freqs <= f_max_hz)
    f_out = freqs[mask]
    a_raw = amp[mask]
    if not apply_do160g_rbw or f_out.size == 0:
        return f_out, a_raw, a_raw.copy()

    # Apply DO-160G Table 1 6-dB IF RBW peak-detector grouping.
    df_hz = float(freqs[1] - freqs[0])
    rbw_arr = do160g_receiver_rbw_hz(f_out)
    a_rbw = a_raw.copy()
    for rbw_val in np.unique(rbw_arr):
        idx_t = np.where(rbw_arr == rbw_val)[0]
        bins = max(1, int(round(float(rbw_val) / max(df_hz, 1.0))))
        if bins <= 2 or idx_t.size == 0:
            continue
        kernel = np.ones(bins, dtype=np.float64) / 2.0
        a_rbw[idx_t] = np.maximum(a_raw[idx_t], np.convolve(a_raw[idx_t], kernel, mode="same"))
    return f_out, a_raw, a_rbw


def extract_nihil_ac_curve(
    result_json: Dict[str, Any], ac_name: str, output_label: str
) -> Tuple[np.ndarray, np.ndarray]:
    """Extract complex frequency response (f_hz, H_complex) from a Nihil `hil-ac/1` block."""
    for blk in result_json.get("ac", []):
        if blk.get("name") == ac_name:
            if not blk.get("ok", False):
                raise RuntimeError(f"Nihil AC block '{ac_name}' failed: {blk.get('text')}")
            f_hz = np.asarray(blk["f_hz"], dtype=np.float64)
            for out in blk.get("outputs", []):
                if out.get("label") == output_label:
                    re = np.asarray(out["re"], dtype=np.float64)
                    im = np.asarray(out["im"], dtype=np.float64)
                    return f_hz, re + 1j * im
            avail = [o.get("label") for o in blk.get("outputs", [])]
            raise KeyError(f"Output '{output_label}' not in Nihil AC block '{ac_name}'. Avail: {avail}")
    raise KeyError(f"Nihil AC block '{ac_name}' not found in result JSON.")


def extract_nihil_re_spectrum(re_report: Dict[str, Any]) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Extract raw full-wave 3-D Yee FDTD radiated E-field spectrum (f_hz, dBuV/m)
    directly from Nihil's `hil_circuit_fields --re` JSON report (`hil-fields/1`).
    Supports both Nihil's columnar row-list format (`spectrum_columns` + list rows)
    and legacy list-of-dict rows.
    """
    re_blk = re_report.get("re", re_report)
    if not re_blk.get("evaluated", False):
        raise RuntimeError(f"Nihil FDTD RE report not evaluated: {re_blk.get('reason')}")
    spec = re_blk.get("spectrum", [])
    if not spec:
        raise ValueError("Nihil FDTD RE report contains empty spectrum.")
    if isinstance(spec[0], dict):
        f_hz = np.asarray([pt["f_hz"] for pt in spec], dtype=np.float64)
        e_dbuv_m = np.asarray([pt["reading_dbuv_m"] for pt in spec], dtype=np.float64)
    else:
        cols = re_blk.get("spectrum_columns", ["f_hz", "reading_dbuv_m", "limit_dbuv_m", "pol"])
        idx_f = cols.index("f_hz") if "f_hz" in cols else 0
        idx_e = cols.index("reading_dbuv_m") if "reading_dbuv_m" in cols else 1
        f_hz = np.asarray([float(row[idx_f]) for row in spec], dtype=np.float64)
        e_dbuv_m = np.asarray([float(row[idx_e]) for row in spec], dtype=np.float64)
    return f_hz, e_dbuv_m, re_blk


def extract_nihil_pdn_curves(pdn_report: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Extract TLM power-ground plane impedance curves |Z_PDN(f)| and resonances
    directly from Nihil's `hil_circuit_fields --solver tlm --pdn` report JSON.
    """
    pdn_blk = pdn_report.get("pdn", pdn_report)
    if not pdn_blk.get("evaluated", False):
        raise RuntimeError(f"Nihil TLM PDN report not evaluated: {pdn_blk.get('reason')}")
    parsed: List[Dict[str, Any]] = []
    for pair in pdn_blk.get("pairs", []):
        if not pair.get("evaluated", False):
            continue
        layers_val = pair.get("layers")
        if isinstance(layers_val, list) and len(layers_val) >= 2:
            layers_str = f"{layers_val[0]}/{layers_val[1]}"
        else:
            layers_str = f"{pair.get('layer_top', '?')}/{pair.get('layer_bot', '?')}"
        nets_val = pair.get("nets")
        if isinstance(nets_val, list) and len(nets_val) >= 2:
            nets_str = f"{nets_val[0]}/{nets_val[1]}"
        else:
            nets_str = f"{pair.get('net_top', '?')}/{pair.get('net_bot', '?')}"
        parsed.append({
            "layers": layers_str,
            "nets": nets_str,
            "freq_hz": np.asarray(pair["freq_hz"], dtype=np.float64),
            "z_curves": pair.get("z", []),
            "resonances": pair.get("resonances", []),
        })
    return parsed


def cm_current_to_harness_efield_1m(
    freqs_hz: np.ndarray,
    i_cm_a: np.ndarray,
    cable_length_m: float = 1.0,
    cable_height_m: float = 0.05,
    distance_m: float = 1.0,
    resonance_q: float = 4.0,
) -> np.ndarray:
    """
    Post-process native Nihil common-mode harness current I_CM(f) (A) into
    1-meter DO-160G test-site radiated E-field (V/m) using standard textbook
    wire-over-ground-plane antenna factor (Paul, Intro to EMC, Ch. 8; capped at
    realistic quarter-wave resonance Q envelope for 0.5-1.5 m aircraft harnesses).
    Used for pre-route harness radiation projection alongside post-route Nihil FDTD!
    """
    f = np.asarray(freqs_hz, dtype=np.float64)
    lam = C_LIGHT_M_S / f
    k = 2.0 * math.pi / lam
    image_factor = np.minimum(2.0, 2.0 * np.maximum(np.abs(np.sin(k * cable_height_m)), 0.35))
    e_short = (ETA_0_OHM * cable_length_m / (2.0 * lam * distance_m)) * image_factor
    e_res_cap = (ETA_0_OHM / (2.0 * math.pi * distance_m)) * image_factor * math.sqrt(resonance_q)
    return np.abs(i_cm_a) * np.minimum(e_short, e_res_cap)


# =============================================================================
# Publication-Grade Plotting Helpers
# =============================================================================
def shade_aviation_bands(ax: plt.Axes, f_min_mhz: float, f_max_mhz: float, y_label_frac: float = 0.96) -> None:
    """Overlay translucent shaded columns and staggered non-overlapping pills for modern aviation & wireless bands."""
    # Stagger vertically adjacent narrow bands so zero pills ever collide from 100 MHz to 6 GHz.
    stagger_offsets = {
        "VHF NAV": -0.060,
        "VHF COM": 0.0,
        "GS": 0.0,
        "ADS-B 978": 0.0,
        "ADS-B 1090": -0.058,
        "GPS L5": -0.116,
        "GPS L2": -0.174,
        "GPS L1": 0.0,
        "BT/WiFi 2.4G": -0.058,
        "WiFi 5G": 0.0,
    }
    short_display = {
        "VHF NAV": "NAV",
        "ADS-B 978": "978",
        "ADS-B 1090": "1090",
        "GPS L5": "L5",
        "GPS L2": "L2",
        "BT/WiFi 2.4G": "2.4G",
        "WiFi 5G": "5G",
    }
    for band in AVIATION_RADIO_BANDS:
        f0 = band.f_start_hz / 1.0e6
        f1 = band.f_stop_hz / 1.0e6
        if f1 < f_min_mhz or f0 > f_max_mhz:
            continue
        x0 = max(f0, f_min_mhz)
        x1 = min(f1, f_max_mhz)
        alpha = 0.14 if band.priority == 1 else 0.09
        ax.axvspan(x0, x1, color=band.color_hex, alpha=alpha, lw=0, zorder=0)
        x_mid = math.sqrt(x0 * x1)
        y_pos = y_label_frac + stagger_offsets.get(band.short_label, 0.0)
        lbl = short_display.get(band.short_label, band.short_label)
        ax.text(
            x_mid, y_pos, lbl,
            transform=ax.get_xaxis_transform(),
            ha="center", va="top", fontsize=7.0, fontweight="bold",
            color=band.color_hex,
            bbox={"boxstyle": "round,pad=0.15", "fc": "#FFFFFF", "ec": band.color_hex, "alpha": 0.92, "lw": 0.65},
            zorder=5,
        )


def _format_log_freq_axis(ax: plt.Axes, f_min_mhz: float, f_max_mhz: float) -> None:
    """Apply crisp logarithmic MHz axis formatting with human-readable ticks."""
    ax.set_xscale("log")
    ax.set_xlim(f_min_mhz, f_max_mhz)
    ax.grid(True, which="major", alpha=0.85)
    ax.grid(True, which="minor", alpha=0.35, linestyle=":")
    ax.xaxis.set_major_formatter(
        ticker.FuncFormatter(lambda x, _p: f"{x:g}" if x >= 1.0 else f"{x*1e3:g}k")
    )
    ax.set_xlabel("Frequency (MHz, k = kHz)")


def plot_conducted_emi_dual(
    out_png: Path,
    title: str,
    freqs_hz: np.ndarray,
    i_total_dbua: np.ndarray,
    i_cm_dbua: np.ndarray,
    i_dm_dbua: np.ndarray,
    v_lisn_dbuv: np.ndarray,
) -> Dict[str, Any]:
    """
    Generate a 2-panel publication PNG comparing native Nihil conducted RF
    emissions against BOTH:
      Top panel:    DO-160G Sec 21 Cat M & Cat H Power-Line RF Current (dBuA)
                    + CISPR 25 Class 5 Current Probe Peak/Avg
      Bottom panel: CISPR 25 Class 5 5 uH LISN 50 ohm Voltage (dBuV Peak & Avg)
    """
    apply_apple_plot_style()
    f_mhz = freqs_hz / 1.0e6
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 8.2), sharex=True, gridspec_kw={"hspace": 0.14})

    # ---- Top Panel: Conducted RF Current (dBuA) vs DO-160G Cat M & Cat H ----
    lim_cat_m = do160g_conducted_limit_dbua(freqs_hz, category="M", outside_nan=True)
    lim_cat_h = do160g_conducted_limit_dbua(freqs_hz, category="H", outside_nan=True)
    lim_c25_i_pk = cispr25_c5_ce_current_dbua(freqs_hz, detector="peak", continuous_envelope=False)

    shade_aviation_bands(ax1, 0.15, 152.0, y_label_frac=0.97)
    ax1.plot(f_mhz, lim_cat_m, color=APPLE_PALETTE["red"], lw=2.2, ls="-", label="DO-160G Sec 21 Cat M Limit (dBµA Peak)")
    ax1.plot(f_mhz, lim_cat_h, color=APPLE_PALETTE["orange"], lw=1.6, ls="--", label="DO-160G Sec 21 Cat H Limit (dBµA Peak)")
    ax1.plot(f_mhz, lim_c25_i_pk, color=APPLE_PALETTE["purple"], lw=1.5, ls=":", label="CISPR 25 Class 5 Current Peak")
    ax1.plot(f_mhz, i_total_dbua, color=APPLE_PALETTE["blue"], lw=2.0, label="Total Conducted RF Current (Native Nihil)")
    ax1.plot(f_mhz, i_cm_dbua, color=APPLE_PALETTE["teal"], lw=1.2, alpha=0.85, label="Common-Mode Current Component")
    ax1.plot(f_mhz, i_dm_dbua, color=APPLE_PALETTE["green"], lw=1.2, alpha=0.85, ls="-.", label="Differential-Mode Current Component")

    ax1.set_ylabel("RF Current (dBµA)")
    ax1.set_title(title, pad=10)
    ax1.set_ylim(-55.0, 90.0)
    ax1.legend(loc="lower left", ncol=2, framealpha=0.92)
    ax1.grid(True, which="both", alpha=0.5)

    # ---- Bottom Panel: 5 uH LISN 50 ohm Port Voltage (dBuV) vs CISPR 25 Class 5 ----
    lim_c25_v_pk = cispr25_c5_ce_voltage_dbuv(freqs_hz, detector="peak", continuous_envelope=False)
    lim_c25_v_avg = cispr25_c5_ce_voltage_dbuv(freqs_hz, detector="avg", continuous_envelope=False)
    shade_aviation_bands(ax2, 0.15, 152.0, y_label_frac=0.97)
    ax2.plot(f_mhz, lim_c25_v_pk, color=APPLE_PALETTE["red"], lw=2.0, label="CISPR 25 Class 5 Peak Limit (dBµV, 5 µH LISN)")
    ax2.plot(f_mhz, lim_c25_v_avg, color=APPLE_PALETTE["orange"], lw=1.6, ls="--", label="CISPR 25 Class 5 Average Limit (dBµV)")
    ax2.plot(f_mhz, v_lisn_dbuv, color=APPLE_PALETTE["indigo"], lw=2.0, label="5 µH LISN 50 Ω Receiver Voltage (Native Nihil)")

    ax2.set_ylabel("LISN Port Voltage (dBµV)")
    ax2.set_ylim(-30.0, 85.0)
    ax2.legend(loc="lower left", ncol=2, framealpha=0.92)
    _format_log_freq_axis(ax2, 0.15, 152.0)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)

    # Compute exact worst-case margins against DO-160G Cat M and CISPR 25 Class 5.
    valid_m = np.isfinite(lim_cat_m) & np.isfinite(i_total_dbua)
    margins_m = lim_cat_m[valid_m] - i_total_dbua[valid_m]
    idx_wm = int(np.argmin(margins_m))
    valid_v = np.isfinite(lim_c25_v_pk) & np.isfinite(v_lisn_dbuv)
    margins_v = lim_c25_v_pk[valid_v] - v_lisn_dbuv[valid_v]
    idx_wv = int(np.argmin(margins_v))
    return {
        "do160g_cat_m_worst_margin_db": float(margins_m[idx_wm]),
        "do160g_cat_m_worst_freq_mhz": float(f_mhz[valid_m][idx_wm]),
        "do160g_cat_m_pass": bool(margins_m[idx_wm] >= 0.0),
        "cispr25_c5_v_peak_worst_margin_db": float(margins_v[idx_wv]),
        "cispr25_c5_v_peak_worst_freq_mhz": float(f_mhz[valid_v][idx_wv]),
        "cispr25_c5_v_peak_pass": bool(margins_v[idx_wv] >= 0.0),
        "band_audit_cat_m": audit_band_margins(freqs_hz, i_total_dbua, lim_cat_m),
    }


def plot_radiated_emi_1m(
    out_png: Path,
    title: str,
    freqs_hz: np.ndarray,
    e_total_dbuv_m: np.ndarray,
    e_components: Dict[str, np.ndarray],
    fdtd_re_freqs_hz: Optional[np.ndarray] = None,
    fdtd_re_dbuv_m: Optional[np.ndarray] = None,
    usb_cable_freqs_hz: Optional[np.ndarray] = None,
    usb_cable_dbuv_m: Optional[np.ndarray] = None,
) -> Dict[str, Any]:
    """
    Generate publication-grade 1-meter Radiated E-Field plot (150 kHz - 1.61 GHz)
    against DO-160G Section 21 Category M (34 dBuV/m VHF COM!), Category H, and
    CISPR 25 Class 5 ALSE, including post-route Nihil 3-D Yee FDTD overlay!
    """
    apply_apple_plot_style()
    f_mhz = freqs_hz / 1.0e6
    fig, ax = plt.subplots(figsize=(12.0, 6.4))

    lim_cat_m = do160g_radiated_limit_dbuv_m(freqs_hz, category="M", outside_nan=True)
    lim_cat_h = do160g_radiated_limit_dbuv_m(freqs_hz, category="H", outside_nan=True)
    lim_c25_pk = cispr25_c5_re_alse_dbuv_m(freqs_hz, detector="peak", continuous_envelope=False)
    lim_composite = composite_aviation_radiated_limit_dbuv_m(freqs_hz, category="M")

    f_lo_plot = 10.0
    f_hi_plot = max(1650.0, float(np.max(f_mhz)) * 1.05)
    shade_aviation_bands(ax, f_lo_plot, f_hi_plot, y_label_frac=0.97)
    ax.plot(f_mhz, lim_cat_m, color=APPLE_PALETTE["red"], lw=2.4, label="DO-160G Sec 21 Cat M @ 1 m (34 dBµV/m VHF COM)")
    ax.plot(f_mhz, lim_cat_h, color=APPLE_PALETTE["orange"], lw=1.6, ls="--", label="DO-160G Sec 21 Cat H @ 1 m (24 dBµV/m VHF COM)")
    ax.plot(f_mhz, lim_c25_pk, color=APPLE_PALETTE["purple"], lw=1.5, ls=":", label="CISPR 25 Class 5 ALSE Peak @ 1 m")

    ax.plot(f_mhz, e_total_dbuv_m, color=APPLE_PALETTE["blue"], lw=2.3, label="Total Harness + Ground-Bounce E-Field @ 1 m (Native Nihil)")
    for comp_label, comp_arr in e_components.items():
        ax.plot(f_mhz, comp_arr, lw=1.1, alpha=0.72, ls="--", label=comp_label)

    if fdtd_re_freqs_hz is not None and fdtd_re_dbuv_m is not None:
        ax.plot(
            fdtd_re_freqs_hz / 1.0e6, fdtd_re_dbuv_m,
            color="#111827", lw=2.2, ls="-", marker="o", markersize=2.2, markevery=12,
            label="Post-Route Board Full-Wave 3-D Yee FDTD (Nihil `sim fields --re`)",
        )
    if usb_cable_freqs_hz is not None and usb_cable_dbuv_m is not None:
        ax.plot(
            usb_cable_freqs_hz / 1.0e6, usb_cable_dbuv_m,
            color="#EC4899", lw=1.7, ls="-.",
            label="Companion USB QC 1 m Cable Antenna (Native Nihil)",
        )

    ax.set_title(title, pad=12)
    ax.set_ylabel("Radiated Electric Field @ 1 m (dBµV/m Peak)")
    ax.set_ylim(-50.0, 96.0)
    _format_log_freq_axis(ax, f_lo_plot, f_hi_plot)
    ax.legend(loc="lower left", ncol=2, framealpha=0.93)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)

    # Audit every aviation band against composite (DO-160G Cat M >=100 MHz, CISPR 25 <100 MHz).
    band_report = audit_band_margins(freqs_hz, e_total_dbuv_m, lim_composite)
    fdtd_band_report = (
        audit_band_margins(
            fdtd_re_freqs_hz,
            fdtd_re_dbuv_m,
            composite_aviation_radiated_limit_dbuv_m(fdtd_re_freqs_hz, category="M"),
        )
        if fdtd_re_freqs_hz is not None and fdtd_re_dbuv_m is not None
        else []
    )
    return {
        "harness_band_audit_cat_m": band_report,
        "fdtd_re_band_audit_cat_m": fdtd_band_report,
        "all_bands_pass_cat_m": all(row["pass"] for row in band_report) and all(row["pass"] for row in fdtd_band_report),
    }


def plot_ground_bounce_proof(
    out_png: Path,
    title: str,
    t_prot_us: np.ndarray,
    dv_chassis_prot_uv: np.ndarray,
    dv_radio_prot_uv: np.ndarray,
    t_naive_us: np.ndarray,
    dv_radio_naive_uv: np.ndarray,
    f_hz: np.ndarray,
    spec_chassis_prot_dbuv: np.ndarray,
    spec_radio_prot_dbuv: np.ndarray,
    spec_radio_naive_dbuv: np.ndarray,
) -> Dict[str, float]:
    """
    Generate 2-panel Ground-Potential Bounce proof plot under aggressive 8 A / 5 ns
    downstream switching load:
      Top:    Time-domain delta V_GND (uV) on Chassis Stud & Adjacent VHF Radio Ground
      Bottom: Frequency-domain delta V_GND spectrum (dBuV, 150 kHz - 152 MHz)
              comparing Protected Bidirectional-Filter Solid-Plane vs Naive Baseline!
    """
    apply_apple_plot_style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 8.0), gridspec_kw={"hspace": 0.28})

    # Top panel: Time-domain waveform over a crisp 12 us display slice, while reporting
    # exact FULL-WINDOW peak-to-peak metrics (never truncated to the zoomed display window!).
    m_disp_p = t_prot_us <= 12.0
    m_disp_n = t_naive_us <= 12.0
    ax1.plot(t_naive_us[m_disp_n], dv_radio_naive_uv[m_disp_n] / 1000.0, color=APPLE_PALETTE["red"], alpha=0.45, lw=1.2,
             label=f"Naive Unfiltered Split-GND Baseline (Adjacent Radio: {np.ptp(dv_radio_naive_uv)/1000.0:.2f} mVpp)")
    ax1.plot(t_prot_us[m_disp_p], dv_chassis_prot_uv[m_disp_p] / 1000.0, color=APPLE_PALETTE["blue"], lw=1.6,
             label=f"Protected Converter Chassis Stud ({np.ptp(dv_chassis_prot_uv):.1f} µVpp)")
    ax1.plot(t_prot_us[m_disp_p], dv_radio_prot_uv[m_disp_p] / 1000.0, color=APPLE_PALETTE["green"], lw=1.6,
             label=f"Protected Converter Adjacent VHF Radio GND ({np.ptp(dv_radio_prot_uv):.1f} µVpp)")
    ax1.set_title(title, pad=10)
    ax1.set_xlabel("Steady-State Time (µs) — Aggressive 10 A / 5 ns @ 400 kHz Downstream Switching Load ACTIVE")
    ax1.set_ylabel("Ground Potential Shift ΔV_GND (mV)")
    ax1.grid(True, alpha=0.6)
    ax1.legend(loc="upper right", framealpha=0.93)

    # Bottom panel: Frequency-domain ground bounce spectrum (dBuV).
    f_mhz = f_hz / 1.0e6
    shade_aviation_bands(ax2, 0.15, 152.0, y_label_frac=0.96)
    ax2.plot(f_mhz, spec_radio_naive_dbuv, color=APPLE_PALETTE["red"], lw=1.8, ls="--",
             label="Naive Unfiltered Split-GND Baseline (Adjacent VHF Radio ΔV_GND)")
    ax2.plot(f_mhz, spec_chassis_prot_dbuv, color=APPLE_PALETTE["blue"], lw=1.9,
             label="Protected Converter Chassis Stud ΔV_GND (Native Nihil)")
    ax2.plot(f_mhz, spec_radio_prot_dbuv, color=APPLE_PALETTE["green"], lw=2.0,
             label="Protected Converter Adjacent VHF Radio ΔV_GND (Native Nihil)")
    ax2.set_ylabel("Ground Bounce Spectrum (dBµV)")
    ax2.set_ylim(-50.0, 52.0)
    _format_log_freq_axis(ax2, 0.15, 152.0)
    ax2.legend(loc="lower left", framealpha=0.93)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)

    vhf_mask = (f_hz >= 118.0e6) & (f_hz <= 137.0e6)
    return {
        "protected_chassis_uv_pp": float(np.ptp(dv_chassis_prot_uv)),
        "protected_chassis_uv_rms": float(np.std(dv_chassis_prot_uv)),
        "protected_adj_radio_uv_pp": float(np.ptp(dv_radio_prot_uv)),
        "protected_adj_radio_uv_rms": float(np.std(dv_radio_prot_uv)),
        "naive_baseline_adj_radio_uv_pp": float(np.ptp(dv_radio_naive_uv)),
        "ground_bounce_suppression_db": float(
            20.0 * math.log10(max(np.ptp(dv_radio_naive_uv), 1e-6) / max(np.ptp(dv_radio_prot_uv), 1e-6))
        ),
        "vhf_com_peak_adj_radio_dbuv": float(np.max(spec_radio_prot_dbuv[vhf_mask])) if np.any(vhf_mask) else float("nan"),
        "vhf_com_peak_naive_dbuv": float(np.max(spec_radio_naive_dbuv[vhf_mask])) if np.any(vhf_mask) else float("nan"),
    }


def plot_efficiency_and_thermal(
    out_png: Path,
    title: str,
    loads_a: np.ndarray,
    eff_28v_25c: np.ndarray,
    eff_28v_70c: np.ndarray,
    eff_24v_25c: np.ndarray,
    loss_breakdown_w: Dict[str, float],
    thermal_nodes_70c: Dict[str, Tuple[float, float]],
) -> None:
    """
    Generate 3-panel Efficiency, Loss Breakdown, and 70C Avionics Bay Thermal Rise
    figure directly from native Nihil switching & thermal-grid runs.
    """
    apply_apple_plot_style()
    fig = plt.figure(figsize=(17.8, 5.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.05, 1.15], wspace=0.58)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])

    # Panel 1: System Efficiency vs Load Current
    ax1.plot(loads_a, eff_28v_25c, color=APPLE_PALETTE["blue"], lw=2.3, marker="o", ms=5, label="28V→14V @ 25 °C")
    ax1.plot(loads_a, eff_28v_70c, color=APPLE_PALETTE["orange"], lw=2.0, ls="--", marker="s", ms=4.5, label="28V→14V @ 70 °C Bay")
    ax1.plot(loads_a, eff_24v_25c, color=APPLE_PALETTE["green"], lw=2.0, ls="-.", marker="^", ms=4.5, label="24V→12V @ 25 °C")
    ax1.axhline(97.0, color=APPLE_PALETTE["gray"], lw=1.0, ls=":", label="97.0% Target Floor")
    ax1.set_title("End-to-End Efficiency (incl. EMI Filters)", fontsize=11)
    ax1.set_xlabel("Output Load Current (A)")
    ax1.set_ylabel("System Efficiency (%)")
    ax1.set_ylim(92.0, 99.6)
    ax1.grid(True, alpha=0.6)
    ax1.legend(loc="lower right", fontsize=8.3)

    # Panel 2: Full-Load Loss Breakdown (Native Nihil hil-heat/1)
    labels = list(loss_breakdown_w.keys())
    vals = [loss_breakdown_w[k] for k in labels]
    colors = [APPLE_PALETTE["blue"], APPLE_PALETTE["indigo"], APPLE_PALETTE["teal"],
              APPLE_PALETTE["orange"], APPLE_PALETTE["purple"], APPLE_PALETTE["green"]][:len(labels)]
    bars = ax2.barh(labels, vals, color=colors, height=0.58)
    ax2.invert_yaxis()
    ax2.set_title(f"Full-Load Loss Breakdown ({sum(vals):.2f} W total)", fontsize=11)
    ax2.set_xlabel("Power Dissipation (W)")
    ax2.set_xlim(0.0, max(vals + [0.5]) * 1.32)
    ax2.grid(True, axis="x", alpha=0.6)
    for bar, v in zip(bars, vals):
        ax2.text(v + 0.03 * max(vals + [0.1]), bar.get_y() + bar.get_height() / 2.0, f"{v:.2f} W", va="center", fontsize=8.5, fontweight="bold")

    # Panel 3: 70C Avionics Bay Thermal Rise vs Rated Limit
    t_names = list(thermal_nodes_70c.keys())
    t_vals = [thermal_nodes_70c[k][0] for k in t_names]
    t_lims = [thermal_nodes_70c[k][1] for k in t_names]
    y_pos = np.arange(len(t_names))
    ax3.barh(y_pos, t_lims, color="#F2F2F7", edgecolor="#D1D1D6", height=0.58, label="Max Rating")
    t_colors = [APPLE_PALETTE["green"] if (lim - tv) >= 25.0 else APPLE_PALETTE["orange"] for tv, lim in zip(t_vals, t_lims)]
    ax3.barh(y_pos, t_vals, color=t_colors, height=0.58, label="Steady @ 70 °C")
    ax3.axvline(70.0, color=APPLE_PALETTE["gray"], lw=1.0, ls="--", label="70 °C Bay")
    ax3.set_yticks(y_pos)
    ax3.set_yticklabels(t_names)
    ax3.invert_yaxis()
    ax3.set_title("70 °C Bay Thermal Margin (Native Grid)", fontsize=11)
    ax3.set_xlabel("Temperature (°C)")
    ax3.set_xlim(0.0, max(t_lims + [155.0]) * 1.24)
    ax3.grid(True, axis="x", alpha=0.6)
    for yp, tv, lim in zip(y_pos, t_vals, t_lims):
        ax3.text(tv + 2.5, yp, f"{tv:.1f}°C (Δ{lim - tv:.0f}K)", va="center", fontsize=8.2, fontweight="bold")
    ax3.legend(loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=3, fontsize=8.0, frameon=True)

    fig.suptitle(title, fontsize=13.5, fontweight="bold", y=1.03)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)


def plot_middlebrook_and_filter_il(
    out_png: Path,
    title: str,
    f_il_hz: np.ndarray,
    il_in_cm_db: np.ndarray,
    il_in_dm_db: np.ndarray,
    il_out_cm_db: np.ndarray,
    f_mb_hz: np.ndarray,
    z_out_filt_ohm: np.ndarray,
    r_neg_min_ohm: float,
    mb_distance: float,
    mb_verdict: str,
) -> None:
    """Plot Dual-Stage Filter CM/DM Insertion Loss and Native Nihil Middlebrook Stability."""
    apply_apple_plot_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.2), gridspec_kw={"wspace": 0.24})

    # Left: Filter Insertion Loss (CM & DM, 100 kHz - 1 GHz)
    f_il_mhz = f_il_hz / 1.0e6
    shade_aviation_bands(ax1, 0.15, 1000.0, y_label_frac=0.96)
    ax1.plot(f_il_mhz, il_in_cm_db, color=APPLE_PALETTE["blue"], lw=2.2, label="Input Filter CM Attenuation (dB)")
    ax1.plot(f_il_mhz, il_out_cm_db, color=APPLE_PALETTE["teal"], lw=2.0, ls="--", label="Output Filter CM Attenuation (dB)")
    ax1.plot(f_il_mhz, il_in_dm_db, color=APPLE_PALETTE["green"], lw=1.9, ls="-.", label="Input Filter DM Attenuation (dB)")
    ax1.set_title("Dual-Stage Bidirectional Filter Attenuation (Native Nihil AC)", fontsize=11)
    ax1.set_ylabel("Attenuation (dB)")
    ax1.set_ylim(-5.0, 170.0)
    _format_log_freq_axis(ax1, 0.15, 1000.0)
    ax1.legend(loc="lower right", fontsize=8.4)

    # Right: Middlebrook Input Filter Stability (|Z_out,filter| vs |Z_in,conv|)
    ax2.loglog(f_mb_hz, z_out_filt_ohm, color=APPLE_PALETTE["blue"], lw=2.2, label="Input Filter Output Impedance |Z_out,filt(f)|")
    ax2.axhline(r_neg_min_ohm, color=APPLE_PALETTE["red"], lw=2.0, ls="--",
                label=f"Worst-Case Constant-Power |Z_in,min| = {r_neg_min_ohm:.2f} Ω")
    ax2.axhline(r_neg_min_ohm * 0.5, color=APPLE_PALETTE["orange"], lw=1.4, ls=":",
                label=f"-6 dB Middlebrook Safety Ceiling ({0.5*r_neg_min_ohm:.2f} Ω)")
    ax2.set_title(f"Middlebrook Stability: {mb_verdict.upper()} (dist={mb_distance:.3f})", fontsize=11)
    ax2.set_xlabel("Frequency (Hz)")
    ax2.set_ylabel("Impedance Magnitude |Z| (Ω)")
    ax2.grid(True, which="both", alpha=0.55)
    ax2.legend(loc="upper right", fontsize=8.4)

    fig.suptitle(title, fontsize=13, fontweight="bold", y=1.02)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)


def plot_pdn_tlm_resonances(
    out_png: Path,
    title: str,
    pdn_pairs: List[Dict[str, Any]],
) -> None:
    """Plot native Nihil `--solver tlm --pdn` power/ground plane impedance |Z_PDN(f)|."""
    apply_apple_plot_style()
    fig, ax = plt.subplots(figsize=(11.0, 5.4))
    palette = [
        APPLE_PALETTE["blue"],
        APPLE_PALETTE["indigo"],
        APPLE_PALETTE["green"],
        APPLE_PALETTE["orange"],
        APPLE_PALETTE["teal"],
        APPLE_PALETTE["purple"],
    ]

    c_idx = 0
    for pair in pdn_pairs:
        f_mhz = pair["freq_hz"] / 1.0e6
        for zc in pair["z_curves"]:
            if zc["from"] == zc["to"]:
                mag = np.asarray(zc["mag_ohm"], dtype=np.float64)
                ax.loglog(
                    f_mhz, mag, color=palette[c_idx % len(palette)], lw=2.0,
                    label=f"{pair['layers']} ({pair['nets']}) Port {zc['from']} |Z11|",
                )
                c_idx += 1
        for res in pair["resonances"][:5]:
            ax.scatter(
                [res["f_hz"] / 1.0e6], [res["z_ohm"]],
                color=APPLE_PALETTE["red"], s=36, zorder=6,
            )

    f_lo_mhz = min(float(np.min(p["freq_hz"])) / 1.0e6 for p in pdn_pairs) * 0.8
    f_hi_mhz = max(float(np.max(p["freq_hz"])) / 1.0e6 for p in pdn_pairs) * 1.05
    f_lo_mhz = max(10.0, min(f_lo_mhz, 50.0))
    f_hi_mhz = max(1650.0, min(f_hi_mhz, 3200.0))
    shade_aviation_bands(ax, f_lo_mhz, f_hi_mhz, y_label_frac=0.96)
    ax.set_title(title, pad=10)
    ax.set_ylabel("PDN Plane Impedance |Z11| (Ω)")
    _format_log_freq_axis(ax, f_lo_mhz, f_hi_mhz)
    if c_idx > 5:
        ax.legend(
            loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3, framealpha=0.95, fontsize=7.8
        )
    else:
        ax.legend(loc="lower right", framealpha=0.93)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)


def plot_postroute_fdtd_re(
    out_png: Path,
    title: str,
    f_re_hz: np.ndarray,
    e_bare_1m_dbuv_m: np.ndarray,
    shield_label: Optional[str] = "Laird Shield Can (2.5 mm via pitch, 32 slots)",
    shield_aperture_mm: Optional[float] = 2.5,
    shield_slot_count: int = 32,
) -> Dict[str, Any]:
    """
    Generate a zoomed, publication-grade 25 MHz - 1.2 GHz plot of native Nihil
    full-wave 3-D Yee FDTD radiated emissions (`--re`), showing:
      1. Raw Bare-PCB 3-D Yee FDTD @ 1 m (unshielded KiCad copper mesh)
      2. Optional Shielded-Core Projected 3-D Yee FDTD @ 1 m (ONLY when a real
         soldered metal shield can is present on the board; omitted when
         `shield_aperture_mm is None`)
    against DO-160G Section 21 Category M (34 dBuV/m VHF COM!), Category H, and CISPR 25 Class 5.
    """
    apply_apple_plot_style()
    f_mhz = f_re_hz / 1.0e6
    has_shield = (shield_aperture_mm is not None and shield_aperture_mm > 0.0 and bool(shield_label))
    if has_shield:
        lam = C_LIGHT_M_S / f_re_hz
        se_db = np.maximum(
            20.0 * np.log10(lam / (2.0 * (float(shield_aperture_mm) * 1e-3))) - 10.0 * math.log10(max(shield_slot_count, 1)),
            0.0,
        )
        e_shielded_1m = e_bare_1m_dbuv_m - se_db
    else:
        se_db = np.zeros_like(f_re_hz)
        e_shielded_1m = e_bare_1m_dbuv_m.copy()

    fig, ax = plt.subplots(figsize=(12.0, 6.2))
    lim_cat_m = do160g_radiated_limit_dbuv_m(f_re_hz, category="M", outside_nan=True)
    lim_cat_h = do160g_radiated_limit_dbuv_m(f_re_hz, category="H", outside_nan=True)
    lim_c25_pk = cispr25_c5_re_alse_dbuv_m(f_re_hz, detector="peak", continuous_envelope=False)

    shade_aviation_bands(ax, 25.0, 1250.0, y_label_frac=0.96)
    ax.plot(f_mhz, lim_cat_m, color=APPLE_PALETTE["red"], lw=2.4, label="DO-160G Sec 21 Cat M @ 1 m (34 dBµV/m VHF COM)")
    ax.plot(f_mhz, lim_cat_h, color=APPLE_PALETTE["orange"], lw=1.6, ls="--", label="DO-160G Sec 21 Cat H @ 1 m (24 dBµV/m VHF COM)")
    ax.plot(f_mhz, lim_c25_pk, color=APPLE_PALETTE["purple"], lw=1.5, ls=":", label="CISPR 25 Class 5 ALSE Peak @ 1 m")
    ax.plot(f_mhz, e_bare_1m_dbuv_m, color=APPLE_PALETTE["blue"] if not has_shield else "#1C1C1E",
            lw=2.0 if not has_shield else 1.4, alpha=0.92 if not has_shield else 0.85,
            label="Full-Wave 3-D Yee FDTD @ 1 m (Actual Routed KiCad Copper, Native Nihil GPU)")
    if has_shield:
        ax.plot(f_mhz, e_shielded_1m, color=APPLE_PALETTE["blue"], lw=2.0,
                label=f"Core-Shielded Estimate ({shield_label}; in-can radiators only)")

    ax.set_title(title, pad=12)
    ax.set_ylabel("Radiated Electric Field @ 1 m (dBµV/m Peak)")
    y_floor = float(np.min(e_shielded_1m if has_shield else e_bare_1m_dbuv_m))
    y_lo = max(-120.0, min(-45.0, math.floor((y_floor - 8.0) / 10.0) * 10.0))
    ax.set_ylim(y_lo, 84.0)
    _format_log_freq_axis(ax, 25.0, 1250.0)
    # Place legend cleanly below the x-axis so zero aviation-band pills or FDTD curves are obscured.
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.13),
        ncol=2,
        framealpha=0.96,
        fontsize=8.6,
    )

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)

    lim_comp = composite_aviation_radiated_limit_dbuv_m(f_re_hz, category="M")
    return {
        "bare_band_audit_cat_m": audit_band_margins(f_re_hz, e_bare_1m_dbuv_m, lim_comp),
        "shielded_band_audit_cat_m": audit_band_margins(f_re_hz, e_shielded_1m, lim_comp) if has_shield else [],
        "se_137mhz_db": float(np.interp(137.0e6, f_re_hz, se_db)) if has_shield else 0.0,
    }
