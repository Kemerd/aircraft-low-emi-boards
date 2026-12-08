# 40 A (560 W) Bus Converter Enclosure & Composite-Airframe Heatsink Specification (Zero-CNC PA612-CF15 + US SAE)

**Assembly ID:** `aircraft_40a_bus_enclosure`  
**Target PCB:** [`pcb/aircraft_40a_bus/`](../../pcb/aircraft_40a_bus/gen_aircraft_40a_bus.py) (`212.0 × 86.0 × 1.6 mm`, 6-layer all-2 oz ENIG, locked `#73`)  
**Thermal Architecture:** Standalone Composite-Airframe Heatsink ([`docs/architecture/MAX_AMP_HEADROOM_40A.md`](../architecture/MAX_AMP_HEADROOM_40A.md), locked `#74`)  
**CAD Builder:** [`cad/aircraft_40a_bus_enclosure/build_aircraft_40a_bus_enclosure.py`](../../cad/aircraft_40a_bus_enclosure/build_aircraft_40a_bus_enclosure.py)  
**Hangar Fabrication & Assembly Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `88` parts, **ZERO CNC machining, ZERO heat-set inserts, ZERO loose metal PCB spacers**, **`119.03 g`** total printed `PA612-CF15` (`~$8.33` filament), **`1,658.24 g`** flight-ready total, **`0 / 3,828`** B-Rep clashes, **`0`** tool-access hits, **`0.00 mm²`** overhang on all 4 printed STLs, `nihil guide build --check` **`0 problems` (`39 steps, 88 paths cast`)**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (`PA612-CF15` + `SK 49` + Printed 8 mm Feet) | 3D Clash-Check Verification (`0 / 3,828` Clashes) |
|---|---|
| ![40A Enclosure Isometric Hero](enclosure_40a_iso_hero.png) | ![40A Enclosure Clash Check](enclosure_40a_clash_check.png) |

| Top Plan — IP2X Vents, D16/D17 Ports & Open-Top Bays | Underside View — 28 Open `SK 49` Fins & `8 mm` Air Gap |
|---|---|
| ![40A Top Plan](enclosure_40a_top_vents.png) | ![40A Bottom Heatsink](enclosure_40a_bottom_heatsink.png) |

![40A Dimensioned Engineering & Exploded Sheet](enclosure_40a_engineering_sheet.png)

---

## 2. Zero-CNC Composite-Airframe Thermal, Mechanical & RF Architecture

Because experimental composite aircraft (**fiberglass, carbon fiber, or wood airframes**) provide zero structural aluminum heat sink and zero conductive chassis ground plane, the 40 A enclosure uses an off-the-shelf extruded heatsink as its thermal spine and bottom Faraday counterpoise — while eliminating every single custom CNC part and specialty metric insert:

1. **Standalone Extruded Finned Heatsink — Fischer Elektronik `SK 49 100 SA`:**
   - **Envelope & Geometry:** `250.0 (X) × 100.0 (Y) × 28.0 (Z) mm`, black-anodized `EN AW-6060` (`ε ≈ 0.85`), `6.0 mm` solid top baseplate, `28` tapered fins (`22.0 mm` tall, `3.4 mm` root / `2.3 mm` tip) running along the **short `100.0 mm` Y-axis** (`~9.13 mm` pitch, `~6.28 mm` open air channels). Modeled mass **`880.04 g`** vs. datasheet **`880.0 g`** (`0.005%` match).
   - **Why `SK 49 100 SA` (and NOT `SK 49 75 SA`):** Independent thermal & mechanical audit verified `SK 49 75 SA` (`75 mm` wide) leaves `0.0 mm` edge distance for the PCB's `H1..H6` mounting holes at `Y = ±37.5 mm` and degrades natural-convection `R_th` to `1.15–1.25 K/W`. `SK 49 100 SA` (`100 mm` wide) delivers `12.5 mm` edge margin and holds `R_th = 0.85 K/W` natural (`0.35 K/W` @ `1.5 m/s`), keeping worst-case 40 A `T_hs = 90.1–91.7 °C` and all 8× `BSC027N06LS5` FETs at **`101.5–103.5 °C`** (`+46.5 °C` below `150 °C` max) in a still `+70 °C` avionics bay!
2. **Zero-CNC 3D-Printed `PA612-CF15` `8.0 mm` Air-Gap Mounting Feet (`20.5×` SF @ `20 G`!):**
   - Replaces both expensive CNC-bent `6061-T6` Z-brackets (`83.4 g`, `~$45`) with two **side-printed (`+Y` up)** `5.0 mm`-thick `PA612-CF15` Z-feet (`air_gap_foot_in` `24.65 g` + `air_gap_foot_out` `26.29 g` = **`50.94 g`** total, `~$3.57` filament!).
   - Printing flat on the `+Y` side face routes **continuous XY carbon-fiber grain around both Z-bends and twin triangular gussets**, while `42°` teardrop vertical bores and a `42°` sloped center RF-lug window deliver **`0.00 mm²` overhang**!
   - Anchors onto `SK 49` end flanges inside open Fin Channels `0` & `26` (`X = ±118.73 mm`, `Y = ±28.0 mm`) with `4× ASME B18.3 #8-32 × 1/2"` SHCS + `#8` washers (`6.0 mm` full tap engagement in `SK 49`).
   - Elevates all 28 `SK 49` fin tips **`8.0 mm` above the `Z = 0` composite bulkhead** (`100%` of both `Y = ±50 mm` fin faces wide open!) and clamps onto composite bulkheads via **`4× ASME B18.3 #10-32 × 1"` SHCS** on a **`279.0 × 52.0 mm`** pattern (`20.4 mm` stud drop below `Z = 0`), **`5/8"` (`15.88 mm` OD) `AN970-3` stainless composite fender washers**, and **`ASME B18.16.6 #10-32` Nyloc locknuts**.
3. **Zero-CNC Thermal Bridge & Outer THT Dielectric Isolation (`3/16"` / `4.74 mm` Precision Stack):**
   - **Off-the-Shelf Bar Stock Spreader (Zero CNC!):** Plain saw-cut **`1/8" × 2-1/2"` (`3.175 × 63.50 mm`, `5.25"` / `133.4 mm` long) `6061-T6` aluminum flat bar stock** (`McMaster-Carr`, `~$3`, `71.59 g`) with `4×` drilled `82°` countersunk holes on its outer clamping tabs (`X = -63.6 / +63.2 mm`, `Y = ±21.0 mm`), secured by `4× ASME B18.6.3 #4-40 × 3/8"` flush flathead screws thru-tapped into open `SK 49` Fin Channels `6` & `20` — strictly outside the `120 × 62 mm` thermal pad zone!
   - **Electrically Insulating Thermal Gap Pad:** **Henkel / Bergquist `GP5000S35-0.080-02-0816`** (`120.0 × 62.0 × 2.032 mm` uncompressed -> **`1.588 mm`** @ `22%` deflection; `3.175 + 1.588 = 4.763 mm ≈ 3/16"` exact; `k = 5.0 W/m·K`, **`> 5,000 VAC`**, fiberglass-reinforced puncture-proof, UL 94 V-0; see [`BUILD_GUIDE.md`](BUILD_GUIDE.md) for Qty-1 budget alternative `T-Global TG-A6200` `2.0 mm`).
   - **Outer THT Pin Dielectric Protection:** `2×` `0.50 mm` UL 94 V-0 **`Formex GK-17`** sheets (`37.0 × 62.0 mm`, `> 15 kV`) directly beneath `L1`, `L11`, `L12`, and `J1..J4` THT pins (`|X| ∈ [67.5..104.5 mm]`), preserving **`1.06 mm` air gap + `0.50 mm` Formex** beneath worst-case `3.2 mm` THT solder tails!
4. **Zero-Loose-Spacer `CHASSIS_RF` Counterpoise & Bare-`SK 49` Single-Point RF Ground Lug:**
   - **6× Integral `PA612-CF15` `3/16"` (`4.74 mm`) PCB Spacer Sleeves:** Molded directly into `lower_collar` (`#31` / `3.05 mm` close-fit drilled bore) to eliminate all 6 loose machined steel spacers! All **6× plated PCB `CHASSIS_RF` mounting pads (`H1..H4` at `(±100.5, ±37.5)` + `H5/H6` at `(-1.0, ±37.5)`)** clamp top-down with **`ASME B18.3 #4-40 × 1/2"` SHCS + `#4` stainless narrow / internal-tooth bond washers** threading **`5.53 mm` (`1.94× D`)** directly into bare spot-faced `SK 49` lands (`< 1.5 mΩ` RF bond via the 6 stainless shanks + deterministic `22%` `GP5000S35` compression!).
   - **100% Metal-to-Metal Bare-`SK 49` RF Ground-Strap Lug:** A `42°` open window molded into the center of `air_gap_foot_in` exposes bare spot-faced `SK 49` aluminum at **`(-118.73, 0.0)`** (Fin Channel `0`). A **`#8-32 × 3/8"` SHCS + `#8` washer** clamps a **tinned copper `#8` ring lug** (barrel oriented `-Y`) **directly metal-to-metal onto `SK 49`** with zero polymer anywhere in the RF ground path!

---

## 3. Standardized Polymer Selection (`PA612-CF15` + Thermal Margin vs. `91.7 °C` `SK 49`)

All polymers verified from TDS data tracked in `cad/filaments/print_choice.json`:

| Role | Filament (`catalog_id`) | UL 94 Rating | HDT (`1.8 / 0.45 MPa`) | Flex Strength | Margin vs. Worst-Case `T_hs = 91.7 °C` | Verdict |
|---|---|---|---:|---:|---:|---|
| **Primary (Fleet Standard)** | **Polymaker Fiberon `PA612-CF15`** (`polymaker-fiberon-pa612-cf15`) | HB @ `1.5 mm` | **`114 °C / 175 °C`** (Vicat `206.2 °C`) | **`138.0 MPa`** | **`+22.3 °C` (`1.8 MPa`) / `+83.3 °C` (`0.45 MPa`)** | **SELECTED (Primary)** — Annealed `PA612-CF15` survives still-air `91.7 °C` `SK 49` with massive headroom, enables `20.5×` SF `20 G` printed feet, `2.0 mm` lean shroud walls, `>10¹² Ω` static-dissipative (`Formex` & `GP5000S35` maintain `>5–15 kV` galvanic barrier), only `$8.33` polymer! |
| **UL 94 V-0 Alternate** | **Bambu Lab PC FR** (`bambu-lab-bambu-filament-pc-fr`) | **V-0** (CTI @ `3.3 mm`, `70 °C` aged) | `108 °C / 113 °C` (`T_g 145 °C`) | `94 MPa` | `+16.3 to +21.3 °C` | **APPROVED V-0 ALTERNATE** — Electrically insulating UL 94 V-0 drop-in for shroud (`lower_collar` + `vented_lid`). |
| **Extreme-Temp / Fuel Upgrade** | **Polymaker Fiberon `PPS-GF20`** (`polymaker-fiberon-pps-gf20`) | **V-0** @ `1.5 mm` | **`125.8 °C / 236.3 °C`** | `118 MPa` | **`+34.1 to +144.6 °C`** | **APPROVED AEROSPACE UPGRADE** — Glass-filled, fuel/Skydrol-resistant, ultra-high HDT. |
| **Rejected** | PETG / PETG-rCF08 / PLA | HB / Unrated | `55–68.6 °C` | — | **Negative** | **REJECTED** — Softens below `70 °C` ambient & fails catastrophically on `91.7 °C` `SK 49`. |

---

## 4. Dimensions, Mass Breakdown & Live Verification Summary

Every figure below is read directly from [`aircraft_40a_bus_enclosure_cad.json`](../../cad/aircraft_40a_bus_enclosure/out/aircraft_40a_bus_enclosure_cad.json) and [`parts.json`](../../cad/aircraft_40a_bus_enclosure/out/parts.json):

| Parameter | Verified Value | Notes / Limit |
|---|---:|---|
| **Overall Footprint (w/ Printed 8 mm Feet)** | **`297.0 × 100.0 × 61.6 mm`** | `82.0 mm` total Z including `20.4 mm` `#10-32` stud drop below `Z = 0` |
| **`SK 49 100 SA` Extruded Heatsink** | **`250.0 × 100.0 × 28.0 mm`** | `Z = 8.0 .. 36.0 mm` (`8.0 mm` open air plenum under all 28 fins!) |
| **Lean `2.0 mm` `PA612-CF15` Shroud Core** | **`218.4 × 92.4 × 25.6 mm`** | `lower_collar` `10.5 mm` (`+Z`) + `vented_lid` `15.1 mm` (`-Z`) |
| **Airframe `#10-32` Mounting Pattern** | **`279.0 × 52.0 mm`** | `4× #10-32 × 1"` SHCS + `5/8"` `AN970-3` fender washers + `#10-32` Nylocs |
| **Printed `PA612-CF15` Shroud (2 parts)** | **`68.09 g`** | `lower_collar` (`16.38 g`) + `vented_lid` (`51.70 g`) |
| **Printed `PA612-CF15` 8 mm Air-Gap Feet (2×)** | **`50.94 g`** | `air_gap_foot_in` (`24.65 g`) + `air_gap_foot_out` (`26.29 g`), `20.5×` SF @ `20 G` |
| **Total Printed Polymer (`4` STLs)** | **`119.03 g`** | Only **`~$8.33`** filament (zero CNC!) |
| **`SK 49 100 SA` Heatsink Mass** | **`880.04 g`** | `0.005%` match to Fischer Elektronik `880.0 g` datasheet |
| **Thermal Bridge + `Formex` Insulators** | **`109.69 g`** | Saw-cut `1/8" × 2.5"` 6061 bar (`71.59 g`) + `GP5000S35-0.080` (`35.73 g`) + `2× Formex` (`2.36 g`) |
| **US SAE Fasteners & Bare-`SK 49` RF Lug** | **`90.23 g`** | All 18-8 stainless SAE hardware + tinned copper `#8` RF lug |
| **Populated 40 A 6L 2 oz PCBA (Ref.)** | **`459.25 g`** | `212 × 86 × 1.6 mm` + `BMI-S-207` + `L1..L12` + `CD1..CD8` + `J1..J4` |
| **Total Flight-Ready Unit Mass** | **`1,658.24 g`** (`1.66 kg` / `3.66 lb`) | **`-50.1 g` lighter & `~$60+` cheaper** than CNC baseline! CG `[+2.14, -0.85, +33.18] mm` |
| **3D B-Rep Interference Audit** | **`0 / 3,828` clashes** | **PASS** across all `88` solid parts |
| **Tool Access (3D Sweep)** | **`0` hits** | **PASS** (`3/8"` / `8 mm` deep socket `Ø14.5 mm` w/ lid ON, `9/64"`, `5/32"`, `3/32"`, `Phillips #2`) |
| **IP2X Cooling Vent Open Area** | **`4,694.6 mm²`** | Top `3,870.6` + Side `392.0` + Lower `432.0 mm²` (`<= 2.8 mm` max slot) + `100%` open `SK 49` fins |
| **FDM Support-Free Overhang (`> 45°`)** | **`0.00 mm²` on all 4 STLs** | `lower_collar (+z)`, `vented_lid (-z)`, `air_gap_foot_in (+y)`, `air_gap_foot_out (+y)` |
| **Measured Min Wall (`1,200` rays/part)** | **`2.00 / 2.00 / 2.76 / 2.76 mm`** | Required `>= 1.80 mm` (`0` thin samples across all `4,800` rays!) |
| **`PA612-CF15` `0.6%` Shrinkage Fits** | **`1.10 mm` / `2.40 mm`** | Required `0.730 mm` (`lid/collar`) & `0.716 mm` (`collar/PCB`) — **PASS** |
| **Nihil Assembly Guide (`--check`)** | **`39 steps, 88 paths, 0 problems`** | `0` forced paths — exit 0 |

---

## 5. US SAE Fastener, Torque & Tool Accessibility Matrix

Every fastener is verified in 3D against cylindrical wrench/socket sweep volumes (`0` hits):

| Fastener Group | Qty | Hardware Spec (`lib` ID) | Tool & Verified Sweep | Torque | Service Note |
|---|---:|---|---|---:|---|
| **Power Terminals (`J1..J4`)** | 4 | Rev A: `M5×8` (`blt-iso-4017-m5x8-a2`) + `#10/M5` washer (`wsh-ansi-b18-22-1-narrow-10-a2`); Rev B: Keystone `8196` `#10-32` | **`3/8"` or `8 mm` deep socket** (`Ø14.5 mm` OD) **WITH `vented_lid` INSTALLED** | `2.5 N·m` | `4.4 mm` central divider; `3.6 mm` recessed below roof w/ 6 AWG ring lug; integral `42°` lacing slots! |
| **Composite Bulkhead Studs** | 4 | `ASME B18.3 #10-32 × 1"` SHCS (`scr-asme-b18-3-10-32x1-a2`) + `5/8"` `AN970-3` fender washer + `#10-32` Nyloc (`nut-asme-b18-16-6-nylon-insert-locknut-10-32-a2`) | **`5/32"` hex key** top & **`3/8"` socket** bottom | `3.5 N·m` | Wide-open outside `SK 49` ends (`X = ±139.5 mm`); `5/8"` fenders protect composite panels up to `8 mm` thick! |
| **Printed Air-Gap Feet -> `SK 49`** | 4 | `ASME B18.3 #8-32 × 1/2"` SHCS (`scr-asme-b18-3-8-32x1-2-a2`) + `#8` narrow washer (`wsh-ansi-b18-22-1-narrow-8-a2`) | **`9/64"` hex key** straight down | `1.8 N·m` | Full `6.0 mm` thru-tap in `SK 49` Fin Channels `0` & `26` (`±118.73, ±28.0`) + blue Loctite 242! |
| **Bare-`SK 49` RF Ground Lug** | 1 | `ASME B18.3 #8-32 × 3/8"` SHCS (`scr-asme-b18-3-8-32x3-8-a2`) + `#8` washer + tinned copper `#8` lug at `(-118.73, 0.0)` | **`9/64"` hex key** straight down inside `42°` foot window | `2.0 N·m` | **100% metal-to-metal on bare spot-faced `SK 49`** (Fin Channel `0`); zero polymer in RF bond path! |
| **Lid Self-Tapping Screws** | 4 | `ASME B18.6.3 #6-32 × 1"` pan-head self-tapping (`scr-asme-b18-6-3-6-32x1-a2`) at `(±112.4, ±41.8)` | **`Phillips #2`** straight down | `0.60 N·m` | `10.3 mm` (`2.93× D`) bite into `lower_collar` (zero inserts; **same exact SKU as 10 A enclosure!**). |
| **PCB `CHASSIS_RF` Clamps** | 6 | `ASME B18.3 #4-40 × 1/2"` SHCS (`scr-asme-b18-3-4-40x1-2-a2`) + `#4` narrow/star washer (`wsh-ansi-b18-22-1-narrow-4-a2`) at `H1..H6` | **`3/32"` hex key** straight down (lid off) | `0.70 N·m` | Passes through 6 integral `3/16"` `lower_collar` sleeves into `SK 49` (`5.53 mm = 1.94× D`) — compresses `GP5000S35-0.080` evenly! |
| **Bar Stock Spreader Screws** | 4 | `ASME B18.6.3 #4-40 × 3/8"` `82°` flathead (`scr-asme-b18-6-3-flat-4-40x3-8-a2`) at `(-63.6/+63.2, ±21.0)` | **`Phillips #2`** straight down (PCB off) | `0.65 N·m` | Outside `120 × 62 mm` `GP5000S35` pad -> unbroken thermal plateau & zero pad puncture! |
