"""
Aviation (RTCA/DO-160G Section 21) and Automotive (CISPR 25 Class 5)
EMC Compliance Limit Masks, Receiver Bandwidths, and Radio Band Definitions.

All curves use exact piecewise log-frequency interpolation matching standard
semi-log compliance graphs. Unit conversions and worst-case band margin
evaluators include strict defensive validation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Mapping, Sequence, Tuple
import math
import numpy as np


# =============================================================================
# Physical & EMC Reference Constants
# =============================================================================
C_LIGHT_M_S: float = 299_792_458.0  # Speed of light in vacuum (m/s)
ETA_0_OHM: float = 376.730313668    # Free-space wave impedance (ohms)
MU_0_H_M: float = 4.0e-7 * math.pi  # Permeability of free space (H/m)
EPS_0_F_M: float = 8.8541878128e-12 # Permittivity of free space (F/m)
REF_Z_LISN_OHM: float = 50.0        # Standard EMI receiver port impedance


@dataclass(frozen=True)
class RadioBand:
    """Protected aviation radio service band for compliance auditing."""

    name: str
    short_label: str
    f_start_hz: float
    f_stop_hz: float
    service_notes: str
    color_hex: str
    priority: int = 1  # 1 = flight-critical com/nav, 2 = secondary nav/surveillance


# Modern experimental aircraft avionics & cockpit wireless bands (108 MHz - 5.85 GHz).
# Explicitly omits obsolete ADF/NDB, HF COM, and 75 MHz Marker Beacon per user direction (#58).
AVIATION_RADIO_BANDS: Tuple[RadioBand, ...] = (
    RadioBand(
        name="VOR / ILS Localizer (VHF NAV)",
        short_label="VHF NAV",
        f_start_hz=108.0e6,
        f_stop_hz=117.95e6,
        service_notes="VOR navigation & ILS Localizer (DO-160G Cat M = 34 dBuV/m @ 1m)",
        color_hex="#3B82F6",
        priority=1,
    ),
    RadioBand(
        name="VHF COM (Air-Band)",
        short_label="VHF COM",
        f_start_hz=118.0e6,
        f_stop_hz=137.0e6,
        service_notes="Primary ATC/Air-to-Air AM voice (DO-160G Cat M = 34 dBuV/m @ 1m)",
        color_hex="#EF4444",
        priority=1,
    ),
    RadioBand(
        name="ILS Glideslope",
        short_label="GS",
        f_start_hz=328.6e6,
        f_stop_hz=335.4e6,
        service_notes="ILS vertical guidance receiver (DO-160G Cat M = 40 dBuV/m @ 1m)",
        color_hex="#06B6D4",
        priority=1,
    ),
    RadioBand(
        name="ADS-B UAT (978 MHz)",
        short_label="ADS-B 978",
        f_start_hz=975.0e6,
        f_stop_hz=981.0e6,
        service_notes="US GA FIS-B / TIS-B UAT 978 MHz datalink",
        color_hex="#EC4899",
        priority=1,
    ),
    RadioBand(
        name="ADS-B 1090ES / XPDR",
        short_label="ADS-B 1090",
        f_start_hz=1085.0e6,
        f_stop_hz=1095.0e6,
        service_notes="Mode-S Transponder / 1090ES ADS-B Out/In",
        color_hex="#DB2777",
        priority=1,
    ),
    RadioBand(
        name="GPS / GNSS L5 (1176 MHz)",
        short_label="GPS L5",
        f_start_hz=1164.0e6,
        f_stop_hz=1189.0e6,
        service_notes="Safety-of-life GNSS L5 (1176.45 MHz, -130 dBm sensitive)",
        color_hex="#8B5CF6",
        priority=1,
    ),
    RadioBand(
        name="GPS / GNSS L2 (1228 MHz)",
        short_label="GPS L2",
        f_start_hz=1215.0e6,
        f_stop_hz=1240.0e6,
        service_notes="Dual-frequency GNSS L2C (1227.6 MHz)",
        color_hex="#7C3AED",
        priority=2,
    ),
    RadioBand(
        name="GPS / GNSS L1 (1575 MHz)",
        short_label="GPS L1",
        f_start_hz=1559.0e6,
        f_stop_hz=1610.0e6,
        service_notes="Primary WAAS/GPS L1 (1575.42 MHz, DO-160G Cat M notch = 48 dBuV/m)",
        color_hex="#6366F1",
        priority=1,
    ),
    RadioBand(
        name="Bluetooth / Wi-Fi 2.4 GHz",
        short_label="BT/WiFi 2.4G",
        f_start_hz=2400.0e6,
        f_stop_hz=2483.5e6,
        service_notes="Cockpit EFB iPad, Sentry/Stratux ADS-B, wireless action cameras",
        color_hex="#10B981",
        priority=2,
    ),
    RadioBand(
        name="Wi-Fi 5 GHz",
        short_label="WiFi 5G",
        f_start_hz=5150.0e6,
        f_stop_hz=5850.0e6,
        service_notes="5 GHz cockpit wireless & camera telemetry",
        color_hex="#F59E0B",
        priority=2,
    ),
)


# =============================================================================
# Unit Conversion Utilities (with defensive validation)
# =============================================================================
def _validate_freq_array(freqs_hz: np.ndarray) -> np.ndarray:
    """Ensure frequencies are a 1-D finite strictly positive numpy array."""
    arr = np.asarray(freqs_hz, dtype=np.float64)
    if arr.size == 0:
        raise ValueError("Frequency array must not be empty.")
    if not np.all(np.isfinite(arr)) or np.any(arr <= 0.0):
        raise ValueError("All frequency points must be finite and > 0 Hz.")
    return arr


def volts_to_dbuv(volts: np.ndarray | float, floor_v: float = 1e-15) -> np.ndarray:
    """Convert voltage magnitude (V) to dBuV with safe numerical floor."""
    v = np.maximum(np.abs(np.asarray(volts, dtype=np.float64)), floor_v)
    return 20.0 * np.log10(v * 1.0e6)


def amps_to_dbua(amps: np.ndarray | float, floor_a: float = 1e-15) -> np.ndarray:
    """Convert current magnitude (A) to dBuA with safe numerical floor."""
    i_val = np.maximum(np.abs(np.asarray(amps, dtype=np.float64)), floor_a)
    return 20.0 * np.log10(i_val * 1.0e6)


def efield_to_dbuv_m(e_v_per_m: np.ndarray | float, floor_e: float = 1e-15) -> np.ndarray:
    """Convert electric field strength (V/m) to dBuV/m with safe floor."""
    e_val = np.maximum(np.abs(np.asarray(e_v_per_m, dtype=np.float64)), floor_e)
    return 20.0 * np.log10(e_val * 1.0e6)


def dbuv_to_dbua_across_r(dbuv: np.ndarray | float, r_ohm: float = 50.0) -> np.ndarray:
    """Convert dBuV across a known resistance R (default 50 ohm LISN) to dBuA."""
    if r_ohm <= 0.0 or not math.isfinite(r_ohm):
        raise ValueError(f"Resistance r_ohm must be positive finite, got {r_ohm}.")
    return np.asarray(dbuv, dtype=np.float64) - 20.0 * math.log10(r_ohm)


def _interp_log_breakpoints(
    freqs_hz: np.ndarray,
    breakpoints_mhz_db: Sequence[Tuple[float, float]],
    outside_nan: bool = True,
) -> np.ndarray:
    """
    Evaluate a piecewise semi-log compliance curve (linear in dB vs log10(f)).

    Duplicate frequencies in `breakpoints_mhz_db` represent vertical step edges
    (such as radio protection notches); the right-hand limit takes precedence at
    exact step boundaries after introducing an infinitesimal log offset.
    """
    f_hz = _validate_freq_array(freqs_hz)
    if len(breakpoints_mhz_db) < 2:
        raise ValueError("Limit breakpoint sequence must contain at least 2 points.")

    f_pts: List[float] = []
    y_pts: List[float] = []
    # Preserve step discontinuities cleanly by nudging identical adjacent frequencies.
    for idx, (f_mhz, val_db) in enumerate(breakpoints_mhz_db):
        if f_mhz <= 0.0 or not math.isfinite(f_mhz) or not math.isfinite(val_db):
            raise ValueError(f"Invalid breakpoint at index {idx}: ({f_mhz}, {val_db}).")
        f_cur = float(f_mhz) * 1.0e6
        if f_pts and f_cur <= f_pts[-1]:
            f_cur = f_pts[-1] * (1.0 + 1e-9)
        f_pts.append(f_cur)
        y_pts.append(float(val_db))

    log_f_pts = np.log10(np.asarray(f_pts, dtype=np.float64))
    y_arr = np.asarray(y_pts, dtype=np.float64)
    log_f = np.log10(f_hz)

    left_fill = np.nan if outside_nan else y_arr[0]
    right_fill = np.nan if outside_nan else y_arr[-1]
    return np.interp(log_f, log_f_pts, y_arr, left=left_fill, right=right_fill)


# =============================================================================
# DO-160G Section 21 Table 1 Receiver Resolution Bandwidths (6 dB IF RBW)
# =============================================================================
def do160g_receiver_rbw_hz(freqs_hz: np.ndarray) -> np.ndarray:
    """
    Return the RTCA/DO-160G Section 21 Table 1 6-dB measurement receiver RBW (Hz).

    - 150 kHz to 30 MHz:   1 kHz
    - 30 MHz to 400 MHz:  10 kHz (protects VHF NAV/COM/GS narrow notches)
    - 400 MHz to 960 MHz: 100 kHz
    - 960 MHz to 6 GHz:   1 MHz (note: narrowband notch scans may use 10-100 kHz)
    """
    f = _validate_freq_array(freqs_hz)
    rbw = np.full_like(f, 1.0e6)
    rbw = np.where(f < 960.0e6, 100.0e3, rbw)
    rbw = np.where(f < 400.0e6, 10.0e3, rbw)
    rbw = np.where(f < 30.0e6, 1.0e3, rbw)
    return rbw


# =============================================================================
# RTCA/DO-160G Section 21 Conducted RF Emissions (Power Lines, dBuA Peak)
# 150 kHz - 152 MHz via clamp-on RF current probe @ 5 cm + 5 uH LISN.
# =============================================================================
# Category M Power Lines (DO-160G Sec 21.4, aligned with docs/architecture/EMI_BUDGET_DO160G.md
# conservative cabin/cockpit envelope with strict 20 dBuA VHF NAV/COM notch).
DO160G_CE_CAT_M_POWER_DBUA: Tuple[Tuple[float, float], ...] = (
    (0.15, 65.0),     # 150 kHz start (conservative Cat M power-lead envelope)
    (2.00, 40.0),     # 2.0 MHz knee -> HF floor
    (30.0, 40.0),     # Flat across HF COM band (2 - 30 MHz)
    (108.0, 30.0),    # Sloping down into VHF NAV/COM boundary
    (108.0, 20.0),    # Strict VHF NAV/COM power-lead RF current notch (108 - 137 MHz)
    (137.0, 20.0),    # End of VHF COM notch
    (137.0, 30.0),    # Upper transition to 152 MHz ceiling
    (152.0, 30.0),    # DO-160G conducted upper frequency limit (152 MHz)
)

# Category H Power Lines (DO-160G Sec 21.4, direct view of aircraft antennas,
# 10 dB tighter in HF/VHF protection bands).
DO160G_CE_CAT_H_POWER_DBUA: Tuple[Tuple[float, float], ...] = (
    (0.15, 55.0),
    (2.00, 30.0),
    (30.0, 30.0),
    (108.0, 20.0),
    (108.0, 10.0),
    (137.0, 10.0),
    (137.0, 20.0),
    (152.0, 20.0),
)


def do160g_conducted_limit_dbua(
    freqs_hz: np.ndarray,
    category: str = "M",
    outside_nan: bool = True,
) -> np.ndarray:
    """Evaluate DO-160G Section 21 power-line conducted RF current limit (dBuA Peak)."""
    cat = category.strip().upper()
    if cat == "M":
        pts = DO160G_CE_CAT_M_POWER_DBUA
    elif cat == "H":
        pts = DO160G_CE_CAT_H_POWER_DBUA
    else:
        raise ValueError(f"Unsupported DO-160G category '{category}'; use 'M' or 'H'.")
    return _interp_log_breakpoints(freqs_hz, pts, outside_nan=outside_nan)


# =============================================================================
# RTCA/DO-160G Section 21 Radiated RF Emissions (@ 1 m, dBuV/m Peak)
# 100 MHz - 6 GHz (Category M = Fig 21-8, Category H = Fig 21-9).
# =============================================================================
# Category M (cockpit / cabin with significant apertures, not direct view of antenna).
# Aligned with docs/architecture/EMI_BUDGET_DO160G.md Section 1.2.
# Critical VHF NAV (108-118 MHz) and VHF COM (118-137 MHz) notch = 34 dBuV/m @ 1 m.
DO160G_RE_CAT_M_DBUV_M: Tuple[Tuple[float, float], ...] = (
    (100.0, 44.0),    # 100 MHz start of DO-160G radiated band
    (108.0, 44.0),    # Entry to VHF NAV/COM notch
    (108.0, 34.0),    # VHF NAV (108-118 MHz) strict 34 dBuV/m protection (D-003)
    (118.0, 34.0),    # VHF COM (118-137 MHz) Cat M notch = 34 dBuV/m @ 1m
    (137.0, 34.0),    # End of VHF COM notch
    (137.0, 37.5),    # DO-160G 137-152 MHz transition
    (152.0, 44.0),    # Baseline across 152 - 300 MHz
    (300.0, 44.0),    # Inflection before +20 dB/dec rise
    (328.6, 44.8),    # 44 + 20*log10(328.6/300)
    (328.6, 40.0),    # ILS Glide Slope protection notch (328.6 - 335.4 MHz)
    (335.4, 40.0),
    (335.4, 45.0),
    (960.0, 54.1),    # 44 + 20*log10(960/300)
    (1000.0, 54.5),   # 1 GHz Cat M (~54.5 dBuV/m)
    (1215.0, 56.1),   # Upper DME/Transponder edge
    (1559.0, 58.3),
    (1559.0, 48.0),   # GPS L1 (1575.42 MHz) protection notch (1559 - 1610 MHz)
    (1610.0, 48.0),
    (1610.0, 58.6),
    (6000.0, 70.0),
)

# Category H (direct view of aircraft radio antennas — 10 dB tighter in notches).
DO160G_RE_CAT_H_DBUV_M: Tuple[Tuple[float, float], ...] = (
    (100.0, 34.0),
    (108.0, 34.0),
    (108.0, 24.0),    # VHF NAV/COM Cat H = 24 dBuV/m @ 1m
    (137.0, 24.0),
    (137.0, 27.5),
    (152.0, 34.0),
    (300.0, 34.0),
    (328.6, 34.8),
    (328.6, 30.0),    # ILS Glide Slope Cat H
    (335.4, 30.0),
    (335.4, 35.0),
    (960.0, 44.1),
    (1000.0, 44.5),
    (1215.0, 46.1),
    (1559.0, 48.3),
    (1559.0, 38.0),   # GPS L1 Cat H
    (1610.0, 38.0),
    (1610.0, 48.6),
    (6000.0, 60.0),
)


def do160g_radiated_limit_dbuv_m(
    freqs_hz: np.ndarray,
    category: str = "M",
    outside_nan: bool = True,
) -> np.ndarray:
    """Evaluate DO-160G Section 21 radiated E-field limit at 1 m (dBuV/m Peak)."""
    cat = category.strip().upper()
    if cat == "M":
        pts = DO160G_RE_CAT_M_DBUV_M
    elif cat == "H":
        pts = DO160G_RE_CAT_H_DBUV_M
    else:
        raise ValueError(f"Unsupported DO-160G category '{category}'; use 'M' or 'H'.")
    return _interp_log_breakpoints(freqs_hz, pts, outside_nan=outside_nan)


# =============================================================================
# CISPR 25 Class 5 Limits (5 uH LISN Voltage, Current Probe, ALSE 1m Radiated)
# Exact broadcast/mobile band tables (IEC CISPR 25 Ed. 4/5).
# =============================================================================
# Tuple format: (f_start_mhz, f_stop_mhz, peak_limit, avg_limit)
CISPR25_C5_CE_VOLTAGE_BANDS: Tuple[Tuple[float, float, float, float], ...] = (
    (0.15, 0.30, 70.0, 50.0),   # LW
    (0.53, 1.80, 54.0, 34.0),   # MW (overlaps aircraft ADF band)
    (5.90, 6.20, 53.0, 33.0),   # SW (inside aircraft HF band)
    (26.0, 28.0, 44.0, 24.0),   # CB
    (30.0, 54.0, 44.0, 24.0),   # VHF low
    (41.0, 88.0, 44.0, 24.0),   # TV Band I (overlaps 75 MHz marker)
    (76.0, 108.0, 38.0, 18.0),  # FM broadcast (adjacent to VHF NAV)
)

CISPR25_C5_CE_CURRENT_BANDS: Tuple[Tuple[float, float, float, float], ...] = (
    (0.15, 0.30, 50.0, 30.0),   # LW (dBuA)
    (0.53, 1.80, 26.0, 6.0),    # MW
    (5.90, 6.20, 19.0, -1.0),   # SW
    (26.0, 28.0, 10.0, -10.0),  # CB
    (30.0, 54.0, 10.0, -10.0),  # VHF
    (41.0, 88.0, 0.0, -10.0),   # TV Band I
    (76.0, 108.0, 4.0, -16.0),  # FM
)

CISPR25_C5_RE_ALSE_BANDS: Tuple[Tuple[float, float, float, float], ...] = (
    (0.15, 0.30, 46.0, 26.0),    # LW 1m monopole (dBuV/m)
    (0.53, 1.80, 40.0, 20.0),    # MW / ADF
    (5.90, 6.20, 40.0, 20.0),    # SW / HF
    (41.0, 88.0, 28.0, 18.0),    # TV Band I
    (76.0, 108.0, 38.0, 18.0),   # FM
    (171.0, 245.0, 26.0, 16.0),  # TV Band III / DAB
    (300.0, 1000.0, 32.0, 22.0), # UHF conservative floor
)


def _eval_band_mask(
    freqs_hz: np.ndarray,
    bands: Sequence[Tuple[float, float, float, float]],
    detector: str = "peak",
    continuous_envelope: bool = False,
) -> np.ndarray:
    """
    Evaluate piecewise-constant CISPR 25 Class 5 band masks.

    Where bands overlap (e.g., 30-54 MHz and 41-88 MHz), the stricter (lower)
    limit is always applied. If `continuous_envelope` is True, gaps between
    specified broadcast bands are filled with a conservative step-envelope so
    broadband aircraft bands (e.g., 1.8-30 MHz HF) can also be compared cleanly.
    """
    f_mhz = _validate_freq_array(freqs_hz) / 1.0e6
    det = detector.strip().lower()
    if det == "peak":
        col = 2
    elif det in ("avg", "average"):
        col = 3
    else:
        raise ValueError(f"Unsupported detector '{detector}'; use 'peak' or 'avg'.")

    out = np.full_like(f_mhz, np.nan)
    for f0, f1, pk, avg in bands:
        lim = pk if col == 2 else avg
        mask = (f_mhz >= f0) & (f_mhz <= f1)
        # Apply minimum where overlapping bands exist (strictest compliance rule).
        out = np.where(mask, np.fmin(out, lim), out)

    if continuous_envelope:
        # Interpolate across inter-band gaps linearly in log(f) for continuous reference.
        valid = np.isfinite(out)
        if np.any(valid):
            f_min_band = min(b[0] for b in bands)
            f_max_band = max(b[1] for b in bands)
            in_span = (f_mhz >= f_min_band) & (f_mhz <= f_max_band)
            out[in_span] = np.interp(
                np.log10(f_mhz[in_span]),
                np.log10(f_mhz[valid]),
                out[valid],
            )
    return out


def cispr25_c5_ce_voltage_dbuv(
    freqs_hz: np.ndarray,
    detector: str = "peak",
    continuous_envelope: bool = False,
) -> np.ndarray:
    """Evaluate CISPR 25 Class 5 conducted voltage limit on 5 uH LISN (dBuV)."""
    return _eval_band_mask(
        freqs_hz, CISPR25_C5_CE_VOLTAGE_BANDS, detector=detector,
        continuous_envelope=continuous_envelope,
    )


def cispr25_c5_ce_current_dbua(
    freqs_hz: np.ndarray,
    detector: str = "peak",
    continuous_envelope: bool = False,
) -> np.ndarray:
    """Evaluate CISPR 25 Class 5 current-probe conducted limit (dBuA)."""
    return _eval_band_mask(
        freqs_hz, CISPR25_C5_CE_CURRENT_BANDS, detector=detector,
        continuous_envelope=continuous_envelope,
    )


def cispr25_c5_re_alse_dbuv_m(
    freqs_hz: np.ndarray,
    detector: str = "peak",
    continuous_envelope: bool = False,
) -> np.ndarray:
    """Evaluate CISPR 25 Class 5 ALSE 1 m radiated E-field limit (dBuV/m)."""
    return _eval_band_mask(
        freqs_hz, CISPR25_C5_RE_ALSE_BANDS, detector=detector,
        continuous_envelope=continuous_envelope,
    )


def composite_aviation_radiated_limit_dbuv_m(
    freqs_hz: np.ndarray,
    category: str = "M",
) -> np.ndarray:
    """
    Build a continuous 150 kHz - 6 GHz aviation radiated reference mask (dBuV/m @ 1m).

    - Below 100 MHz (ADF 190 kHz-1.75 MHz, HF 2-30 MHz, Marker 75 MHz):
      uses CISPR 25 Class 5 ALSE Peak continuous envelope (46 -> 28 -> 38 dBuV/m).
    - 100 MHz to 6 GHz (VHF NAV, VHF COM, GS, DME/ADS-B, GPS L1):
      uses RTCA/DO-160G Section 21 Category M (or H) exact curve.
    """
    f = _validate_freq_array(freqs_hz)
    do160 = do160g_radiated_limit_dbuv_m(f, category=category, outside_nan=True)
    c25 = cispr25_c5_re_alse_dbuv_m(f, detector="peak", continuous_envelope=True)
    # Use DO-160G wherever defined (>= 100 MHz), falling back to CISPR 25 below 100 MHz.
    return np.where(np.isfinite(do160), do160, c25)


# =============================================================================
# Margin Auditor Across All Aviation Radio Bands
# =============================================================================
def audit_band_margins(
    freqs_hz: np.ndarray,
    measured_db: np.ndarray,
    limit_db: np.ndarray,
    bands: Sequence[RadioBand] = AVIATION_RADIO_BANDS,
) -> List[Dict[str, object]]:
    """
    Compute peak emission, worst-case margin (limit - emission), and pass/fail
    verdict inside every aviation radio band covered by `freqs_hz`.
    """
    f = _validate_freq_array(freqs_hz)
    meas = np.asarray(measured_db, dtype=np.float64)
    lim = np.asarray(limit_db, dtype=np.float64)
    if meas.shape != f.shape or lim.shape != f.shape:
        raise ValueError("freqs_hz, measured_db, and limit_db must have identical shape.")

    report: List[Dict[str, object]] = []
    for band in bands:
        mask = (f >= band.f_start_hz) & (f <= band.f_stop_hz) & np.isfinite(meas) & np.isfinite(lim)
        if not np.any(mask):
            continue
        f_sub = f[mask]
        m_sub = meas[mask]
        l_sub = lim[mask]
        margins = l_sub - m_sub
        # Locate the tightest compliance point (smallest margin) in this band.
        idx_worst = int(np.argmin(margins))
        idx_peak = int(np.argmax(m_sub))
        worst_margin = float(margins[idx_worst])
        report.append({
            "band": band.name,
            "short_label": band.short_label,
            "f_start_mhz": band.f_start_hz / 1.0e6,
            "f_stop_mhz": band.f_stop_hz / 1.0e6,
            "peak_level_db": float(m_sub[idx_peak]),
            "peak_freq_mhz": float(f_sub[idx_peak] / 1.0e6),
            "worst_margin_db": worst_margin,
            "worst_margin_freq_mhz": float(f_sub[idx_worst] / 1.0e6),
            "limit_at_worst_db": float(l_sub[idx_worst]),
            "level_at_worst_db": float(m_sub[idx_worst]),
            "pass": bool(worst_margin >= 0.0),
        })
    return report
