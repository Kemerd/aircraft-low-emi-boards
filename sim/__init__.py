"""
Avionics 28V->14V Ultra-Low-EMI Converter Simulation & Compliance Suite.

Provides physics-grounded SPICE (ngspice.dll), frequency-domain multi-port
EMI filter transfer functions, DO-160G / CISPR 25 compliance limit masks,
radiated-field and cable-antenna solvers, ground-bounce isolation modeling,
and Nihil board-level EM/PDN result ingestion.
"""

from __future__ import annotations

import sys


def configure_windows_utf8() -> None:
    """Force UTF-8 encoding on stdout/stderr for Windows console safety."""
    # Reconfigure standard streams safely without failing in redirected pipes.
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                # Some virtual test runners disallow stream reconfiguration.
                pass
