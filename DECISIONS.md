# emf_volt: Engineering Decisions

Every binding engineering decision is numbered and dated below. Never edit or delete past rows; supersede with a new row.

## Decisions

| # | Date | Decision |
|---|---|---|
| D-001 | 2026-12-08 | Primary PCB target (Priority #1) is 10 A continuous @ 12V/14V output (5 A @ 24V/28V input, ~140 W) using an ultra-low-EMI LTC7820 switched-capacitor converter architecture (source: owner priority update). |
| D-002 | 2026-12-08 | Primary board includes self-resetting overcurrent protection (auto-retry eFuse / surge stopper coordinated with LTC7820 fault retry); one-time fuses are prohibited per PROT-01 (source: owner priority update & DESIGN_STANDARDS). |
| D-003 | 2026-12-08 | EMI compliance target is RTCA DO-160G Section 21 Category M (34 dBμV/m @ 1 m in VHF COM 118–137 MHz and VHF NAV 108–118 MHz) plus CISPR 25 Class 5 conducted, with zero ground-potential bounce under aggressive downstream switching loads (source: owner mandate). |
| D-004 | 2026-12-08 | Mechanical enclosure (Priority #1) is a compact, vented 3D-printed housing with sturdy screw-on mounting studs, matched to the 10 A PCB outline and built with hand-serviceable fastener access (source: owner mandate). |
| D-005 | 2026-12-08 | Secondary bus architecture (Priority #2) evaluates a 40 A @ 12V/14V (20 A @ 24V/28V) multiphase LTC7820 converter with 6 individually switched output channels using active-HIGH turn-off (disable) control signals and per-channel self-resetting protection (source: owner priority update). |
| D-006 | 2026-12-08 | Companion circuit (Priority #3) is an ultra-low-EMI, low-voltage-capable USB-C charging board powered off the 12V/14V bus with cable-antenna VHF CM suppression (source: owner mandate). |
| D-007 | 2026-12-08 | Fabrication target is JLCPCB multi-layer (4-layer or 6-layer) 2 oz copper FR-4, generator-first via Nihil 14-step PCB pipeline (`nihil gate pcb`), KiCad 10.0.6, IPC-2221B conductor sizing at 1.25× design current (source: workspace bootstrap). |
