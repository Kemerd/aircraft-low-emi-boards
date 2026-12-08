# emf_volt PCB Design Standards (`pcb/DESIGN_STANDARDS.md`)

Binding rule book for all boards in `pcb/` (`aircraft_28v_14v_sc`, `aircraft_usb_charger`, and any future bus board). Every board is built generator-first under `nihil gate pcb <board>` (KiCad 10.0.6).

## 0. Project Decision Table

| Parameter | Value | Basis |
|---|---|---|
| Operating Ambient | −20 °C to +70 °C (nominal 25 °C) | Experimental aircraft avionics bay (D-001) |
| Conductor Temp Rise Budget (`trace_rise_c`) | 20 °C steady-state at 1.25× design current | Conservative thermal headroom at 70 °C ambient (IPC-2221B) |
| Primary Fab Vendor | JLCPCB | Standard multi-layer 4L / 6L capability (D-007) |
| Copper Weight (Primary Power Board) | 2 oz (70 μm) outer; 1 oz or 2 oz inner planes | High-current 10 A output / 5 A input + ultra-low ground plane impedance |
| Copper Weight (USB Companion Board) | 1 oz or 2 oz, 4-layer | Compact Silent Switcher layout with continuous GND plane |
| Board Thickness / Dielectric | 1.6 mm FR-4 Tg155/Tg170, JLC04161H-7628 or JLC06161H-3313 stackup | Tight outer-to-L2 GND coupling (0.1–0.2 mm dielectric) for minimum loop inductance |
| Minimum Track / Space (Signal) | 0.15 mm / 0.15 mm (6 mil / 6 mil) | Well above JLCPCB 4L/6L 0.127 mm min for high reliability |
| Minimum Via Drill / Diameter | 0.30 mm drill / 0.60 mm pad (0.20/0.45 mm fine pitch only if required) | Standard JLCPCB no-surcharge via; thermal/stitching arrays use 0.30/0.60 mm |
| Copper-to-Edge Clearance | ≥ 0.50 mm (≥ 0.30 mm on shield/stitching edge where rated) | Prevents exposed copper burr shorts during enclosure mounting |
| Silkscreen Minimum Text Height | 0.80 mm preferred (≥ 0.60 mm dense minimum), stroke 0.17 mm | Crisp bench readability per LOOK-01..03 |

## 1. Protection Rules (Mandatory)

| Rule ID | Requirement | Enforcement |
|---|---|---|
| **PROT-01** | **No one-time fuses.** Every overcurrent barrier must be self-resetting (auto-retry eFuse, surge stopper with current-limit retry, or PTC with sense line). | Design review + BOM check |
| **PROT-02** | eFuse / surge stopper fault (`FLT` / `PG`) signals monitored or cleanly terminated with clear LED/testpoint visibility for bench diagnostics. | Schematic + ERC |
| **PROT-03** | Any PTC must include a voltage/current sense tap or be paired with an active eFuse current limiter. | Schematic review |
| **RED-01** | **Contact redundancy:** Every power and ground connector uses ≥ 2 parallel contacts per net, OR a dedicated bolted high-current ring-lug/screw-stud terminal rated ≥ 2× continuous current with dual-anchor mechanical fastening. | Design review + footprint audit |
| **DER-01** | **Component derating:** MLCC working voltage ≥ 2× steady-state rail voltage (50% derating; ≥ 100 V X7R on 28V bus, ≥ 50 V X7R on 14V bus); resistors ≤ 50% rated power; MOSFET V_DS ≥ 1.6× TVS clamped voltage; T_J ≤ T_Jmax − 25 °C at 70 °C ambient. | Circuit stress gate (STRESS-01..03, 08) |
| **TVS-01** | Bidirectional or unidirectional automotive/avionics TVS placed right at external 28V input and 14V output entry ports before sensitive semiconductors. | Step 1 design check |
| **TVS-02** | **Clamp coordination:** Every pin behind a TVS (through series parts or dividers) must have an absolute maximum voltage strictly exceeding the TVS maximum clamping voltage (`V_C` at peak surge current). | Machine-checked in Pipeline Step 1 |

## 2. Current & Copper Rules

| Rule ID | Requirement | Enforcement |
|---|---|---|
| **CUR-01** | Every power net class declares `design_current_a`; track widths meet IPC-2221B at `1.25 × I_design` and `trace_rise_c` (`k = 0.048` outer, `k = 0.024` inner/via barrels). | Machine-checked in Step 1 |
| **CUR-02** | Every high-current path (28V input → protection → input filter → switching stage → output filter → 14V output, plus full GND return) is declared in `<board>.chains.json` and passes `nihil pcb current <board>` with thermal rise ≤ 20 °C at 1.25× load. Solid pours (no weak thermal spokes) on high-current pads where solderable, plus dense via arrays at every layer transition. | `nihil pcb current` post-route check |

## 3. Avionics Ultra-Low-EMI & Ground-Integrity Rules (EMC)

| Rule ID | Requirement | Enforcement |
|---|---|---|
| **EMC-01** | **Unbroken Ground Reference Plane:** At least one full internal layer (L2 on 4L; L2 and L5 on 6L) is a continuous, solid, unslotted GND plane directly beneath the high-di/dt switching stage. No signal or power trace may cut a slot across the return path under any switching node or filter. | Layout & DRC audit + TLM PDN sim |
| **EMC-02** | **Via Fence & Return-Path Stitching:** Perimeter GND stitching vias and EMI shield-can ground stitching spaced `≤ λ/20` at 1 GHz (`≤ 7.5 mm` in FR-4, target **3.0–5.0 mm** pitch) around the entire board edge and along every RF shield wall. Return stitching vias placed adjacent to every signal/power layer transition. | Board generator + visual/script audit |
| **EMC-03** | **Hot-Loop & Flying-Cap Minimization:** Input bypass capacitors, flying capacitors (`C_FLY`), resonant inductor (if fitted), output capacitors, and switching MOSFETs form tight, coplanar, symmetric minimal-area loops directly over the L2 GND plane. Switch-node copper area is minimized to cut capacitive E-field coupling (`C_sw_to_chassis`). | Floorplan + `nihil sim fields --re` |
| **EMC-04** | **EMI Compartment Segregation (No Filter Bypass):** Input EMI filter (Stage 1), shielded LTC7820 switching core (Stage 2, inside soldered metal RF shield can), and Output EMI filter (Stage 3) sit in strictly separated linear zones. Zero unfiltered traces may route over, under, or alongside filtered input/output connectors. | Stage table + layout audit |
| **EMC-05** | **Kelvin & Star-Ground Discipline (Zero Ground Bounce):** High-di/dt power ground return (`PGND`) and low-noise analog/control ground (`SGND` / LTC7820 `INTVCC`, `FREQ`, `TIMER`, `FAULT`) connect at a single quiet Kelvin tie point directly at the IC's ground reference. Chassis/shield earth bond and Y-capacitor return are low-inductance and verified against airframe ground-bounce limits under aggressive downstream switching loads. | Schematic + EMI sim (`sim/`) |
| **EMC-06** | **Middlebrook Filter Damping:** Both input and output DM LC filters include explicit RC damping branches (electrolytic/polymer or ceramic + series damping resistor) ensuring `|Z_out_filter(f)| << |Z_in_converter(f)|` across all frequencies so the converter never oscillates with its EMI filters. | Architecture & `emi-sim` verification |

## 4. Board Readability, Stages & Fab Rules

| Rule ID | Requirement | Enforcement |
|---|---|---|
| **LOOK-01** | All reference designators stay on F.SilkS / B.SilkS, placed cleanly by `place_labels.py` with zero `silk_overlap`, `silk_over_copper`, or `silk_edge_clearance`. Never hide designators to pass DRC. | Step 11 & Step 12 final DRC |
| **LOOK-02** | Every board defines `<board>.stages.json` partitioning all parts into signal-flow stages (Input Protection → Input EMI Filter → Shielded Converter Core → Output EMI Filter → Output Terminals), boxed and titled on silkscreen. | Step 11 (`stages.py`) |
| **LOOK-03** | `keep_polarity_marks=True` preserves pin-1 dots and diode/cap polarity marks on silkscreen. | Board declaration |
| **FAB-01** | Every board uses KiCad default DRC severities (zero demotions). Final DRC must report **0 errors, 0 warnings, 0 unconnected, 0 parity issues**. | Step 12 gate |
| **FAB-02** | Every BOM line carries a verified real MPN and distributor code (LCSC / DigiKey / Mouser); Step 13 distributor verification must have 0 mismatches before fab export. | Step 13 & Step 14 gate |
| **STRESS-01..08** | All modelled parts declare cited datasheet ratings and thermal resistance; circuit gate passes pre-route (Step 2) and post-route with extracted copper (Step 12). | Step 2 & Step 12 gate |
