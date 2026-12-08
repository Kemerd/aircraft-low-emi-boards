"""
Avionics 28V->14V Ultra-Low-EMI Converter Simulation & Compliance Suite.

Provides 100% Native Nihil circuit & electromagnetic simulation orchestration
(`hil_circuit_run`, `hil_circuit_fields --re` 3-D Yee FDTD & `--solver tlm --pdn`,
plus compiled C++17 `cm_choke` and `ltc7820` project module devices), DO-160G /
CISPR 25 compliance limit masks, ground-bounce isolation testing, and publication
plot/digest post-processing.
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
