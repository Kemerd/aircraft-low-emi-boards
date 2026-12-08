# 40 A (560 W) Bus Converter Enclosure & Composite-Airframe Heatsink Specification

**Assembly ID:** `aircraft_40a_bus_enclosure`  
**Target PCB:** [`pcb/aircraft_40a_bus/`](../../pcb/aircraft_40a_bus/gen_aircraft_40a_bus.py) (`212.0 × 86.0 × 1.6 mm`, 6-layer all-2 oz ENIG, locked `#73`)  
**Thermal Architecture:** Standalone Composite-Airframe Heatsink ([`docs/architecture/MAX_AMP_HEADROOM_40A.md`](../architecture/MAX_AMP_HEADROOM_40A.md), locked `#74`)  
**CAD Builder:** [`cad/aircraft_40a_bus_enclosure/build_aircraft_40a_bus_enclosure.py`](../../cad/aircraft_40a_bus_enclosure/build_aircraft_40a_bus_enclosure.py)  
**Verification Status:** **PASS** — `98` parts, `0 / 4,753` B-Rep clashes, `0.00 mm²` overhang on both printed parts, `0` tool-access hits, `nihil guide build --check` **`0 problems` (`38 steps, 98 paths cast`)**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (Shroud + SK 49 Heatsink + Brackets) | 3D Clash-Check Verification (`0 / 4,753` Clashes) |
|---|---|
| ![40A Enclosure Isometric Hero](enclosure_40a_iso_hero.png) | ![40A Enclosure Clash Check](enclosure_40a_clash_check.png) |

| Top Plan — IP2X Vents, D16/D17 Ports & M5 Wrench Bays | Underside View — 28 Open `SK 49` Fins & `8 mm` Air Gap |
|---|---|
| ![40A Top Plan](enclosure_40a_top_vents.png) | ![40A Bottom Heatsink](enclosure_40a_bottom_heatsink.png) |

![40A Dimensioned Engineering & Exploded Sheet](enclosure_40a_engineering_sheet.png)

---

## 2. Composite-Airframe Thermal & RF Architecture

Because the experimental aircraft uses a **non-conductive composite / fiberglass / carbon / wood airframe** (zero aluminum structural shelf for heat sinking or chassis return), the 40 A enclosure integrates an off-the-shelf extruded aluminum heatsink directly as its structural backbone and bottom RF Faraday counterpoise:

1. **Standalone Extruded Finned Heatsink — Fischer Elektronik `SK 49 100 SA`:**
   - **Envelope & Geometry:** `250.0 (X) × 100.0 (Y) × 28.0 (Z) mm`, black-anodized `EN AW-6060` (`ε ≈ 0.85`), `6.0 mm` solid top baseplate, `28` tapered fins (`22.0 mm` tall, `3.4 mm` root / `2.3 mm` tip) running along the **short `100.0 mm` Y-axis** (`~9.13 mm` pitch, `~6.28 mm` open air channels). Modeled mass **`879.72 g`** vs. datasheet **`880.0 g`** (`8.8 kg/m`, `0.03%` match).
   - **Verified Thermal Margin (40 A Continuous @ +70 °C Bay, Zero Airframe Shelf):** `R_th = 0.85 K/W` natural convection (`0.35 K/W` @ `1.5 m/s` light air) rejects worst-case `25.5 W` to heatsink (`30.7 W` total loss) at **`T_hs = 90.1–91.7 °C`**, holding all 8× `BSC027N06LS5` switching FETs to **`101.5–103.5 °C`** (`+46.5 °C` below `150 °C` max; `16.5 °C` below `120 °C` target) and `EEH-ZA` caps to **`92.5 °C`** (`< 105 °C`).
2. **Elevated `8.0 mm` Air-Gap Mounting (Zero Trapped Fins!):**
   - Two CNC-formed **`6061-T6` aluminum Z-brackets** (`3.0 mm` upper flange & web, `3.5 mm` lower composite foot, twin `3.0 mm` gussets) bolt **metal-to-metal** onto the `SK 49` end flanges inside open Fin Channels `0` and `26` (`X = ±118.73 mm`, `4× ISO 4762 M4×10 A2` SHCS achieving full `6.0 mm = 1.5× D` engagement).
   - Elevates all 28 `SK 49` fin tips **`8.0 mm` above the `Z = 0` composite bulkhead**, leaving **100% of both `Y = ±50 mm` fin-channel faces wide open** for unobstructed natural convection and bay airflow, while keeping the entire `1.71 kg` inertia path **100% metal-to-metal** (zero load-bearing hot plastic!).
   - **Composite-Safe Sturdy Mounting Studs:** `4× ISO 4017 M5×20 A2` stainless screw-on studs on a **`274.0 × 52.0 mm`** pattern (`X = ±137.0, Y = ±26.0 mm`), projecting `16.5 mm` below `Z = 0` through **`ISO 7093-1 M5` (`Ø15.0 mm` OD) large fender washers** (distributing clamp load on fiberglass/composite skins without crush delamination!) and **`DIN 982 M5 A2` Nyloc locknuts**.
3. **Thermal Bridge & Outer THT Dielectric Isolation (`5.00 mm` Precision Stack):**
   - **Center `6061-T6` Thermal Spreader Bar:** `133.4 × 62.0 × 3.8 mm` (`120.0 × 62.0 mm` unbroken plateau directly under `Q9..Q12`, `Q1..Q8`, `U2`, `Q14..Q16`, plus `6.7 mm` end clamping tabs secured by `4×` flush `ISO 10642 M3×8 A2` countersunk screws outside the thermal pad zone!).
   - **Electrically Insulating Thermal Gap Pad:** **Henkel / Bergquist `GP5000S35-0.060-02-0816`** (`120.0 × 62.0 × 1.524 mm` uncompressed -> **`1.20 mm`** @ `21%` deflection; `3.80 + 1.20 = 5.00 mm` exact; `k = 5.0 W/m·K`, **`> 5,000 VAC`**, fiberglass-reinforced puncture-proof, UL 94 V-0).
   - **Outer THT Pin Dielectric Protection:** `2×` die-cut **`0.50 mm` UL 94 V-0 Formex GK-17** insulator sheets (`37.0 × 62.0 mm`, `> 15 kV` breakdown) directly beneath `L1`, `L11`, `L12`, and `J1..J4` THT solder pins (`|X| ∈ [67.5..104.5 mm]`), preserving a **`1.30 mm` air gap** below worst-case `3.2 mm` THT solder tails.
4. **Integrated `CHASSIS_RF` Counterpoise & Single-Point Airframe RF Ground-Strap Lug:**
   - All **6× plated PCB `CHASSIS_RF` mounting holes (`H1..H4` at `(±100.5, ±37.5)` + `H5/H6` at `(-1.0, ±37.5)`)** clamp **100% top-down** with `ISO 4762 M3×12 A2` SHCS + `ISO 7089 M3` washers through **6× `Ø6.0 mm` OD × `Ø3.2 mm` ID × `5.00 mm` precision steel spacers** onto MIL-DTL-5541 Class 3 bare spot-faced lands on `SK 49` (`4.85 mm = 1.62× D` thread engagement in the `6.0 mm` aluminum baseplate, `< 1.5 mΩ` RF bond).
   - *Design Note (Why Top-Down Metal Spacers Beat Bottom-Bolted Standoffs):* Bottom-bolting female-female standoffs up through `SK 49`'s `22 mm` deep fins (`5.73 mm` channel root width vs. `Ø5.5 mm` M3 SHCS head) would clip Fin 13 at `H5/H6 (X = -1.0 mm)` and make field service painful. Top-down `M3×12` SHCS through precision `5.00 mm` unthreaded spacers deliver deterministic thermal-pad preload and single-tool `2.5 mm` hex assembly from above!
   - **Single-Point RF Ground-Strap Lug:** Dedicated `ISO 4017 M4×10 A2` hex bolt + `M4` washer + tinned copper M4 ring terminal at **`(-118.73, 0.0)`** on the `-X` (`28V IN`) aluminum bracket flange (threads straight through into Fin Channel `0` of `SK 49`) with straight-down `7 mm` socket access for a low-inductance braided RF ground strap to the composite aircraft avionics ground bus.

---

## 3. 3D-Printed Material Selection (Thermal & Flammability Audit)

All polymers verified directly from [`cad/filaments/filament_catalog.json`](../../cad/filaments/filament_catalog.json) (`nihil library list filaments`):

| Role | Filament (`catalog_id`) | UL 94 Rating | HDT (`1.8 / 0.45 MPa`) | `T_g` | Density | Thermal Margin vs. Worst-Case `T_hs = 91.7 °C` | Verdict |
|---|---|---|---|---:|---:|---:|---|
| **Primary (Recommended)** | **Bambu Lab PC FR** (`bambu-lab-bambu-filament-pc-fr`) | **V-0** (CTI 3rd-party @ `3.3 mm`, `70 °C` aged) | **`108 / 113 °C`** | **`145 °C`** | `1.18 g/cm³` | **`+16.3 to +21.3 °C`** (`+53.3 °C` to `T_g`) | **SELECTED** — electrically insulating (no CF), UL 94 V-0, generous margin over still-air `91.7 °C` `SK 49`! |
| **Extreme-Temp / Fuel-Bay Upgrade** | **Polymaker Fiberon PPS-GF20** (`polymaker-fiberon-pps-gf20`) | **V-0** @ `1.5 mm` | **`125.8 / 236.3 °C`** | — | `1.36 g/cm³` | **`+34.1 to +144.6 °C`** | **APPROVED UPGRADE** — glass-filled (insulating), chemical/fuel resistant. |
| **Airflow-Assisted Alternate** | **Sunlu ABS-FR** (`sunlu-abs-fr`) | **V-0** | `98 °C` | — | `1.05 g/cm³` | `+6.3 °C` still air / **`+19.2 °C` @ `1.5 m/s` air** | **CONDITIONAL** — use ONLY where `>= 1.0 m/s` bay airflow keeps `T_hs <= 79 °C`. |
| **Rejected** | PETG / PETG-rCF08 / PA612-CF15 | HB / Unrated | `65.7–68.6 °C` (PETG) | — | — | Negative (softens `< 70 °C`; CF conductive) | **REJECTED** — below `70 °C` bay ambient or conductive near exposed M5 power terminals. |

---

## 4. Dimensions, Mass Breakdown & Verification Summary

Every value below is read directly from [`aircraft_40a_bus_enclosure_cad.json`](../../cad/aircraft_40a_bus_enclosure/out/aircraft_40a_bus_enclosure_cad.json) and [`parts.json`](../../cad/aircraft_40a_bus_enclosure/out/parts.json):

| Parameter | Verified Value | Notes / Limit |
|---|---:|---|
| **Overall Footprint (w/ CNC Brackets)** | **`291.0 × 100.0 × 60.5 mm`** | `77.0 mm` total Z including `16.5 mm` M5 stud drop below `Z = 0` |
| **`SK 49 100 SA` Extruded Heatsink** | **`250.0 × 100.0 × 28.0 mm`** | `Z = 8.0 .. 36.0 mm` (`8.0 mm` open air gap under fins!) |
| **Slim UL 94 V-0 PC-FR Shroud Core** | **`219.6 × 93.6 × 24.5 mm`** | `lower_collar` `10.5 mm` (`+Z` print) + `vented_lid` `14.0 mm` (`-Z` print) |
| **Airframe M5 Mounting Stud Pattern** | **`274.0 × 52.0 mm`** | `4× ISO 4017 M5×20 A2` + `Ø15.0 mm` fender washers + `DIN 982 M5` Nylocs |
| **Printed PC-FR Shroud Mass (2 parts)** | **`92.34 g`** | Ultra-lightweight (`lower_collar` + `vented_lid`) |
| **`SK 49 100 SA` Heatsink Mass** | **`879.72 g`** | `0.03%` match to Fischer Elektronik `880 g` datasheet |
| **Thermal Bridge + Formex Insulators** | **`112.90 g`** | `6061-T6` spreader bar + `GP5000S35` pad + `2×` Formex sheets |
| **CNC `6061-T6` Air-Gap Brackets (2×)** | **`83.44 g`** | Full-metal `20 G` structural load path |
| **Fasteners, `CHASSIS_RF` Spacers & RF Lug** | **`80.66 g`** | All A2 stainless hardware + 6× spacers + tinned copper RF lug |
| **Populated 40 A 6L 2 oz PCBA (Ref.)** | **`459.25 g`** | `212 × 86 × 1.6 mm` + `BMI-S-207` + `L1..L12` + `CD1..CD8` + `J1..J4` |
| **Total Flight-Ready Unit Mass** | **`1,708.30 g`** (`1.71 kg`) | CG `[+1.99, -0.82, +33.41] mm` |
| **3D B-Rep Interference Audit** | **`0 / 4,753` clashes** | **PASS** across all 98 solids |
| **IP2X Cooling Vent Open Area** | **`4,694.6 mm²`** | Top `3,870.6` + Side `392.0` + Lower `432.0 mm²` (`<= 2.8 mm` max slot) + `100%` open `SK 49` fins |
| **FDM Support-Free Overhang (`> 45°`)** | **`0.00 mm²` / `0.00 mm²`** | `lower_collar` (`+z`) & `vented_lid` (`-z`) — 100% watertight, zero supports |
| **Measured Min Wall (`1,200` rays/part)** | **`2.499 mm` / `2.189 mm`** | Required `>= 1.80 mm` (`0` thin samples on both printed parts) |
| **PC-FR `0.8%` Shrinkage Fits** | **`1.10 mm` / `2.40 mm`** | Required `0.907 mm` (`lid/collar`) & `0.888 mm` (`collar/PCB`) — **PASS** |
| **Nihil Assembly Guide Verification** | **`38 steps, 98 paths, 0 problems`** | `nihil guide build --check` exit 0 |

---

## 5. Fastener, Torque & Field-Service Tool Accessibility Matrix

Every fastener is verified in 3D against solid cylindrical wrench/driver sweep volumes (`0` hits):

| Fastener Group | Qty | Hardware Spec (`lib` ID) | Tool & Verified Sweep Envelope | Torque | Service Note |
|---|---:|---|---|---:|---|
| **Power Terminals (`J1..J4`)** | 4 | `ISO 4017 M5×8 A2` (`blt-iso-4017-m5x8-a2`) + `ISO 7089 M5` (`wsh-iso-7089-m5-a2`) into Würth `74650195` blind M5 REDCUBE | **`8 mm` deep socket** (`Ø13.2 mm` OD) **WITH `vented_lid` INSTALLED** | `2.5 N·m` | Separated by `4.4 mm` PC-FR dielectric barrier; `2.4 mm` recessed below lid roof w/ 6 AWG ring lug; integral `42°` cable lacing slots! |
| **Airframe Mounting Studs** | 4 | `ISO 4017 M5×20 A2` (`blt-iso-4017-m5x20-a2`) + `ISO 7093-1 M5` Ø15 mm fender washer (`wsh-iso-7093-1-m5-a2`) + `DIN 982 M5` Nyloc (`nut-din982-m5-a2`) | **`8 mm` deep socket** (`Ø13.2 mm` OD) top & bottom | `4.2 N·m` | Wide-open outside `SK 49` ends (`X = ±137 mm`); Ø15 mm fender washers protect composite skins up to `8 mm` thick! |
| **RF Ground-Strap Lug** | 1 | `ISO 4017 M4×10 A2` (`blt-iso-4017-m4x10-a2`) + `ISO 7089 M4` + tinned copper M4 lug at `(-118.73, 0)` | **`7 mm` socket** (`Ø10.5 mm` OD) straight down | `2.0 N·m` | Threads into `SK 49` Fin Channel `0`; wide-open between exiting `J1/J2` power cables! |
| **CNC Air-Gap Brackets** | 4 | `ISO 4762 M4×10 A2` (`scr-iso-4762-m4x10-a2`) + `ISO 7089 M4` at `(±118.73, ±28.0)` | **`3 mm` hex key** (`Ø8.0 mm` OD) straight down | `2.1 N·m` | Full `6.0 mm` (`1.5× D`) thread engagement in `SK 49` Fin Channels `0` & `26`. |
| **Shroud Clamp Screws** | 4 | `ISO 4762 M3×30 A2` (`scr-iso-4762-m3x30-a2`) + `ISO 7089 M3` at `(±113.0, ±42.5)` | **`2.5 mm` hex key** (`Ø6.5 mm` OD) straight down | `0.70 N·m` | Clamps `vented_lid` + `lower_collar` straight into `SK 49` (`4.95 mm = 1.65× D` engagement, zero inserts in hot plastic!). |
| **PCB `CHASSIS_RF` Clamps** | 6 | `ISO 4762 M3×12 A2` (`scr-iso-4762-m3x12-a2`) + `ISO 7089 M3` + `5.0 mm` steel spacer at `H1..H6` | **`2.5 mm` hex key** straight down (lid off) | `0.90 N·m` | Bonds all 6 `CHASSIS_RF` pads directly to `SK 49` (`4.85 mm = 1.62× D`) & compresses `GP5000S35` to `1.20 mm`! |
| **Spreader Bar Screws** | 4 | `ISO 10642 M3×8 A2` (`scr-iso-10642-m3x8-a2`) flush countersunk on end tabs `(−63.6/+63.2, ±21.0)` | **`2.0 mm` hex key** straight down (PCB off) | `0.75 N·m` | Outside `120 × 62 mm` `GP5000S35` pad footprint -> unbroken thermal face & zero puncture risk! |

---

## 6. Print Settings (Bambu Lab PC FR — Zero Supports)

- **Nozzle / Layer / Line:** `0.4 mm` nozzle, `0.20 mm` layer height, `0.45 mm` line width, `5` perimeters, `30–40%` gyroid infill, **0 supports**.
- **Temperatures:** `270 °C` nozzle, `100 °C` textured/smooth PEI bed with glue, `50–60 °C` enclosed chamber; dry filament `80 °C` for `8 h` before printing; optionally anneal parts `90 °C` for `6 h` to maximize HDT & dimensional stability.
- **Build-Plate Orientations:**
  - `lower_collar.stl` -> **`+Z` up** (bottom mating rim flat on build plate; `0.00 mm²` overhang).
  - `vented_lid.stl` -> **`-Z` up** (flat vented roof face on build plate; `0.00 mm²` overhang).
