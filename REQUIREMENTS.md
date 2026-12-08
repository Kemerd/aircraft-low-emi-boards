# emf_volt: Requirements and Definition of Done

Status: living specification aligned with owner priorities (2026-12-08).

## 1. Priority Ladder

### Priority #1 — 10A 28V→14V Ultra-Low-EMI Converter + Vented Housing (MUST COMPLETE 100%)
- **Topology:** 2:1 fixed-ratio switched-capacitor converter using Analog Devices **LTC7820** (or LTC7825 if justified in `docs/architecture/LTC7820_VS_LTC7825.md`; LTC7820 favored for external low-Rds(on) MOSFETs and high efficiency).
- **Electrical ratings:**
  - Input: Experimental aircraft 28V DC bus (24V–28.8V nominal operating, 18V–32V continuous abnormal, surge/load-dump protection per RTCA DO-160G Section 16 / MIL-STD-704F).
  - Output: 12V–14.4V DC (fixed V_IN / 2), **10 A continuous output (5 A continuous input, ~140 W)** with thermal derating up to **70 °C** avionics bay ambient.
  - Target conversion efficiency: **≥ 97–98.5%** at nominal 5 A–10 A load (full system including input/output EMI filters and protection path characterized honestly in simulation).
- **Self-resetting protection (NO one-time fuses):**
  - Auto-retry eFuse / surge stopper / self-resetting overcurrent protection coordinated cleanly with LTC7820 fault/retry behavior so transient shorts or overloads clear and recover automatically.
  - Reverse-polarity protection and TVS clamping on both input and output ports with every downstream component rated above the TVS clamp voltage (TVS-02).
- **Ultra-low EMI & zero ground bounce mandate:**
  - **Over-the-air radiated emissions:** Zero interference in aviation VHF COM (**118–137 MHz**), VHF NAV (**108–118 MHz**), HF (**2–30 MHz**), ADF (**190 kHz–1.75 MHz**), and GPS/Transponder bands; target **RTCA DO-160G Section 21 Category M** (**≤ 34 dBμV/m @ 1 m** in VHF COM/NAV).
  - **Conducted emissions:** Dual-stage bidirectional CM + DM EMI filters on **BOTH** the 28V input AND the 14V output, meeting DO-160G Section 21 Category M and CISPR 25 Class 5 across 150 kHz–152 MHz on 5 μH aircraft LISNs.
  - **Zero ground-potential bounce under switching loads:** Even when an aggressive switching load (fast PWM / buck / pulsed avionics TX with nanosecond edges) operates on the 14V output, ground potential shift (`ΔV_GND`) on the airframe ground, input return, and adjacent attached avionics must remain negligible and produce zero radio-band degradation.
  - **Shielding & stackup:** Multi-layer 2 oz copper PCB (4- or 6-layer) with continuous unbroken GND reference planes, buried/shielded switch nodes, soldered board-level RF shield can + `≤ λ/20` stitched via fence around the switching core, and physically segregated input/output filter bays.
- **Enclosure:** Small, rugged, vented FDM 3D-printed housing (`cad/`) tailored tightly to the 10A PCB outline, with sturdy screw-on mounting studs, tool-accessible fasteners, airflow vents, and secure power terminal access.

### Priority #2 — 40A High-Amperage "12V Bus" Converter Architecture
- Feasibility study, thermal/interleaving analysis, and complete electrical architecture (`docs/architecture/ARCHITECTURE_40A_BUS.md` + `BOM_40A_BUS.json`) for a clean **40 A @ 14V (20 A @ 28V, ~560 W)** multiphase/high-current ultra-low-EMI LTC7820 bus converter with self-resetting protection (strictly after Priority #1 10 A is complete; no multi-channel active-HIGH switching required).

### Priority #3 — Companion Ultra-Low-EMI QC 2.0/3.0 USB Charger
- Aviation-quiet USB charger (`pcb/aircraft_usb_charger/`) powered from the 2:1 LTC7820 12V/14V rail, supporting **Qualcomm Quick Charge (QC 2.0 / QC 3.0, 3.6V–12V)** (plus BC1.2/USB-PD if supported by the chosen real IC), handling both 28V→14V→QC and 24V→12V→QC headroom cleanly, with low-C D+/D- CM choke + ESD + VBUS CM/DM filter + RF shielding so a 1 m USB cable does not radiate into VHF COM (118–137 MHz).

## 2. Hard Engineering & Gate Constraints

| Item | Requirement |
|---|---|
| PCB Fab & Assembly | JLCPCB standard 4-layer or 6-layer, 2 oz outer copper (≥ 1 oz or 2 oz inner as required), FR-4 Tg155/170, ENIG or HASL lead-free |
| Ambient Environment | Experimental aircraft avionics bay: −20 °C to +70 °C operating, high vibration |
| Copper Temperature Rise | ≤ 20 °C steady-state rise at 1.25× design current (IPC-2221B / CUR-01) |
| Component Derating | Ceramic caps ≥ 2× working voltage (50% derating), MOSFET V_DS ≥ 1.6× clamped V_MAX, resistors ≤ 50% rated power, T_J ≤ T_Jmax − 25 °C |
| Connector Redundancy | ≥ 2 parallel contacts/studs or dedicated high-current bolted lug per power/ground rail (RED-01) |
| Pipeline Gates | `nihil gate pcb <board>` 100% green: ERC 0/0, DRC 0/0/0/0 (default severities), silk checks clean, copper-chain current pass, live distributor MPN match |
| Simulation Integrity | Zero fabricated or hardcoded pass numbers — all curves and tables generated from real physics/circuit/EM solvers (`sim/`, `nihil sim fields`) |
| CAD Integrity | `nihil build cad` and `nihil guide build --check` clean, verified fit/clash renders, hand-serviceable fastener tool swing |
