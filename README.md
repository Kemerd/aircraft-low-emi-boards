# emf_volt — Experimental Aircraft Ultra-Low-EMI 28V→14V Converter

Zero radio hash. Zero ground bounce. Maximum efficiency.

`emf_volt` is an avionics-grade, generator-first switched-capacitor DC/DC converter system built for experimental aircraft 28V electrical buses (24V–32V nominal, DO-160G Section 16 surge-protected) stepping down 2:1 to a clean 14V (12V–16V) avionics rail.

## Program Priorities

1. **Priority #1 — 10A Primary Converter (`pcb/aircraft_28v_14v_sc/`) + Vented Housing (`cad/`):**
   - **10A @ 14V output (5A @ 28V input, ~140W)** LTC7820 switched-capacitor converter.
   - **Self-resetting overcurrent & surge protection** (auto-retry eFuse / surge stopper coordinated with LTC7820 fault recovery — no blown one-time glass fuses).
   - **Ultra-low EMI compliance target:** RTCA DO-160G Section 21 Category M radiated (34 dBμV/m @ 1 m in VHF COM 118–137 MHz and VHF NAV 108–118 MHz) and conducted limits + CISPR 25 Class 5, verified with quantitative circuit, LISN, radiated field, PDN resonance, and downstream switching-load ground-bounce simulations (`sim/`, `docs/data/emi_sim/`).
   - **Rugged vented 3D-printed housing** (`cad/`) with sturdy screw-on mounting studs and strain-relieved terminal access.
2. **Priority #2 — 40A High-Amperage "12V Bus" Architecture (`docs/architecture/`):**
   - Feasibility and complete electrical architecture for a **40A @ 14V (20A @ 28V, ~560W)** multiphase/high-current LTC7820 ultra-low-EMI bus converter (strictly after Priority #1 10A is locked).
3. **Priority #3 — Companion Ultra-Low-EMI QC 2.0/3.0 USB Charger (`pcb/aircraft_usb_charger/`):**
   - Aviation-quiet Qualcomm Quick Charge (QC 2.0 / QC 3.0, 5V–12V) USB charger powered from the 2:1 LTC7820's 12V/14V rail (halving upstream switch-node dv/dt), with low-capacitance D+/D- CM choke + VBUS CM/DM filtering + RF shielding for VHF COM immunity.

## Repository Layout

| Tree | Purpose |
|---|---|
| `docs/architecture/` | Converter trade studies, EMI compliance budgets, verified BOM specs (`BOM_SPEC.json`), 40A bus architecture |
| `pcb/DESIGN_STANDARDS.md` | Project PCB design, protection, derating, copper-current, and EMC rule book |
| `pcb/aircraft_28v_14v_sc/` | Priority #1 10A 28V→14V converter generator (`gen_aircraft_28v_14v_sc.py`), KiCad project, fab set, results JSON |
| `pcb/aircraft_usb_charger/` | Priority #3 companion ultra-low-EMI USB-C charger generator, KiCad project, fab set |
| `sim/` | Physics-based EMI, LISN conducted, radiated E-field, ground-bounce, thermal, and efficiency testbenches |
| `docs/data/emi_sim/` | Quantitative simulation plots, CSV/JSON digests, and compliance matrices |
| `cad/` | Parametric CadQuery 3D-printed vented enclosure with sturdy screw-on studs |
| `docs/cad/` | Enclosure renders, fit/clash checks, build guide artifacts |
| `docs/verification/` | Independent verification and compliance audit reports |

## Toolchain & Gates

All PCBs are generator-first Python scripts driven by the Nihil 14-step board pipeline (`nihil gate pcb <board>`), running under KiCad 10.0.6, Freerouting 2.1 / PathFinder negotiated router, native circuit stress solver, and live distributor verification. Edit generators — never hand-edit generated `.kicad_sch` or `.kicad_pcb` files.
