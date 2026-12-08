# 40 A (560 W) Bus Converter Enclosure & Commodity-Heatsink Specification (Zero Custom Metal • PA612-CF15 • Male `#10-32` Brass • Zero Allen Keys)

**Assembly ID:** `aircraft_40a_bus_enclosure`  
**Target PCB:** [`pcb/aircraft_40a_bus/`](../../pcb/aircraft_40a_bus/gen_aircraft_40a_bus.py) (`212.0 × 86.0 × 1.6 mm`, 6-layer all-2 oz ENIG, locked `#73`, `#133` `#10-32` `Ø5.10 mm` stud PTHs)  
**Thermal & Cost Architecture:** [`docs/architecture/ARCHITECTURE_40A_BUS.md`](../architecture/ARCHITECTURE_40A_BUS.md) & [`docs/architecture/COST_AND_BUILD_SUMMARY.md`](../architecture/COST_AND_BUILD_SUMMARY.md) (locked `#127/#129/#133/#134/#136`)  
**CAD Builder:** [`cad/aircraft_40a_bus_enclosure/build_aircraft_40a_bus_enclosure.py`](../../cad/aircraft_40a_bus_enclosure/build_aircraft_40a_bus_enclosure.py)  
**Hangar Print, Assembly & Wiring Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `91` parts, **ZERO custom metal, ZERO heatsink drilling/tapping, ZERO Allen/hex keys, ZERO heat-set inserts, ZERO loose PCB spacers**, **`~191 g`** sliced `PA612-CF15` (`240.59 g` 100%-solid CAD upper bound), **`~910 g` (`2.01 lb`)** sliced / **`959.5 g` (`2.12 lb`)** solid flight-ready total (**`-700 g` lighter & `~$44–$55` cheaper** than Rev A `SK 49`!), **`0 / 4,095`** B-Rep clashes, **`0`** tool-access hits, **`0.00 mm²`** overhang on all 4 printed STLs, `nihil guide build --check` **`31 steps, 91 paths cast, 0 problems`**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (`PA612-CF15` + `120×69×36` + Male Brass Studs) | 3D Clash-Check Verification (`0 / 4,095` Clashes) |
|---|---|
| ![40A Enclosure Isometric Hero](enclosure_40a_iso_hero.png) | ![40A Enclosure Clash Check](enclosure_40a_clash_check.png) |

| Top Plan — Male `#10-32` Brass Bays, Vents, `H5` RF Lug & LEDs | Underside View — 16 Open `120×69×36` Fins & `8 mm` Cradle Legs |
|---|---|
| ![40A Top Plan](enclosure_40a_top_vents.png) | ![40A Bottom Heatsink](enclosure_40a_bottom_heatsink.png) |

![40A Dimensioned Engineering & Exploded Sheet](enclosure_40a_engineering_sheet.png)

---

## 2. Zero-Custom-Metal Thermal, Mechanical, Male-Stud & RF Architecture

Every custom CNC bracket, saw-cut aluminum spreader bar, Formex insulator sheet, drilled/tapped heatsink hole, metric Allen key, and `$4.50` turret terminal from earlier prototypes has been eliminated in favor of commodity hardware + 4 support-free `PA612-CF15` prints:

1. **Off-the-Shelf Commodity Heatsink (`120 × 69 × 36 mm` Black-Anodized Extrusion — ZERO Drilling/Tapping!):**
   - **Sourcing & Geometry:** Generic `$6–$9` Amazon/AliExpress **`120 × 69 × 36 mm`** black-anodized `6063` aluminum extrusion (`4.6 mm` top baseplate + `16` longitudinal tapered fins, **`298.07 g`** modeled vs. `~297 g` real-world weight). Drops straight into `base_tray`'s `120.8 × 69.4 mm` center pass-through window and is captured cleanly from below by the two `PA612-CF15` cradle legs (**`8.0 mm`** overlap on each end, leaving `104 mm` of center fin span and `100%` of both fin ends completely unobstructed!).
   - **Single Commodity Thermal Pad:** **`120 × 62 × 1.5 mm`** (`1.20 mm` @ `20%` compression) **`6 W/m·K`** electrically insulating silicone thermal pad (`$2–$3`, `> 6 kVAC` dielectric barrier, `22.44 g`) sits directly between the `120 × 69 × 36 mm` heatsink flat base and the PCB's `100%` flat 2 oz B.Cu bottom thermal zone (`X ∈ [-61.0..+60.5]`, `Y ∈ [-31.0..+31.0]`).
   - **Honest Thermal Rating & Stagnant-Bay Option:**
     - **40 A continuous (`560 W`) @ `+70 °C` bay with `>= 1.0 m/s` avionics airflow:** `R_th ≈ 0.40–0.45 K/W` -> **`T_hs ≈ 79–82 °C`**, worst-case MOSFET **`T_j ≈ 92–96 °C`** (`+54 °C` below `150 °C` max, `+32 °C` below `PA612-CF15` `1.8 MPa` HDT `114 °C` / `+93 °C` below `0.45 MPa` HDT `175 °C`).
     - **40 A continuous fanless (`0.0 m/s` still air) up to `+45 °C` ambient:** `T_hs <= 96 °C` (**PASS**).
     - **Dead-still `0.0 m/s` `+70 °C` fanless rating (`120×69×36`):** **`30–32 A` continuous** (`T_hs ≈ 95 °C`).
     - **Drop-In `0.0 m/s` Dead-Still `+70 °C` Full-40 A Option (Still Zero Custom Metal!):** For sealed unventilated bays requiring full `40 A` continuous at `0.0 m/s` and `+70 °C`, substitute a generic **`250 × 100 × 25 mm`** black-anodized extrusion (`~$16–$22` Amazon/AliExpress, `R_th ≈ 0.85 K/W` natural, `~680 g`, `~1,330 g` system) with a single `6.0 -> 5.5 mm` `6 W/m·K` silicone pad — still zero CNC and zero metal drilling/tapping!
2. **Side-Printed (`+Y`) Continuous-CF `PA612-CF15` `8.0 mm` Air-Gap Cradle Legs (`25.7×` SF @ `20 G`!):**
   - Two mirrored `5.0 mm`-thick continuous-fiber `PA612-CF15` Z-cradle legs (`cradle_leg_in` + `cradle_leg_out`, `52.21 g` solid / `~39 g` sliced each) print flat on their `+Y` face (`0.00 mm²` overhang via `42°` teardrop bores and a `40°` pointed-crown longitudinal airflow window!).
   - Elevates all 16 heatsink fin tips **`8.0 mm` above the `Z = 0` composite bulkhead** (`100%` open airflow plenum), clamps to `base_tray`'s `±X` end ears via `4× #8-32 × 3/4"` Phillips #2 pan screws + `#8` washers + `#8-32` Nylocs, and bolts to composite aircraft bulkheads via **`4× #10-32 × 1"` stainless hex bolts + `5/8"` (`15.88 mm` OD) `AN970-3` stainless composite fender washers + `#10-32` Nylocs** on a **`265.0 × 52.0 mm`** pattern.
3. **Captive Male `#10-32 × 3/4"` C36000 Solid Brass Power Studs Pointing UP (`J1..J4`, `> 120 A`!):**
   - Replaces expensive `$18`/board female turrets with standard **`#10-32 × 3/4"` C36000 solid brass hex bolts** (`3/8"` AF × `3.30 mm` head, `~$3`/board complete stack!).
   - Each bolt head drops straight down into a molded **`3/8"` (`9.75 mm` AF) anti-rotation hex pocket** in `base_tray` backed by a **`3.70 mm` solid `PA612-CF15` insulating floor** (`> 10 kV` clearance to any bulkhead!).
   - The male `#10-32` shank rises straight UP through the PCB's **`Ø5.10 mm` (`#7`) heavy-plated PTH (`13.0 mm` 2 oz ENIG pad)** -> **`#10` silicon-bronze Belleville disc spring washer** (`Ø10.5 × 1.2 mm`, prevents FR-4 thermal creep!) -> **`#10-32` C36000 brass thin jam nut** (`2.4 mm`, torqued to `18 in-lbf` / `2.0 N·m` permanently locking the stud to the PCB!).
   - Clean exposed male `#10-32` brass stud accepts `6 AWG` (`14V OUT`) or `8 AWG` (`28V IN`) `#10` PIDG ring lugs clamped by a **`#10` SS narrow washer + `#10-32` SS Nyloc** (`22 in-lbf` / `2.5 N·m`) using a straight-down **`3/8"` deep nut driver WITH `vented_lid` INSTALLED!** Stud tips remain recessed **`1.77 mm`** below `vented_lid`'s roof inside open-top bays separated by a `4.4 mm` central dielectric barrier with `42°` cable-lacing slots.
4. **Zero-Formex Outer THT Wells & `H5` `+Y` Copper `CHASSIS_RF` Ground-Strap Lug:**
   - `base_tray` molds `4.2 mm` deep THT solder-pin clearance wells directly under `L1`, `L11`, and `L12` (`1.00 mm` air gap + `3.0 mm` solid `PA612-CF15` floor below worst-case `3.2 mm` THT tails -> zero `Formex` sheets needed!).
   - All `6×` PCB `CHASSIS_RF` mounting holes (`H1..H6`) fasten directly into integral `PA612-CF15` bosses via **`6× #4-40 × 3/8"` Phillips pan screws + `#4` washers** (`7.1 mm` bite — evenly compressing the `1.5 mm` silicone pad to `1.20 mm`!).
   - At **`H5 (-1.0, +37.5)`**, a **tinned copper `#4` ring lug** seats directly on the bare ENIG `CHASSIS_RF` pad and exits straight out a molded `+Y` wall notch to bond to the aircraft's single-point avionics ground bus (plus an optional `18 AWG` jump tab to a heatsink fin corner for Faraday counterpoise bonding!).

---

## 3. Standardized Fleet Polymer Selection (`PA612-CF15`)

Verified from TDS data tracked in `cad/filaments/print_choice.json`:

| Role | Filament (`catalog_id`) | UL 94 Rating | HDT (`1.8 / 0.45 MPa`) | Flex Strength | Margin vs. `82–96 °C` `T_hs` | Verdict |
|---|---|---|---:|---:|---:|---|
| **Primary (Fleet Standard)** | **Polymaker Fiberon `PA612-CF15`** (`polymaker-fiberon-pa612-cf15`) | HB @ `1.5 mm` | **`114 °C / 175 °C`** (Vicat `206.2 °C`) | **`138.0 MPa`** | **`+18 to +32 °C` (`1.8 MPa`) / `+79 to +93 °C` (`0.45 MPa`)** | **SELECTED (Primary)** — Continuous-CF `25.7×` SF @ `20 G` cradle legs, `2.0 mm` lean walls, `>10¹² Ω` static-dissipative (`1.5 mm` silicone pad maintains `>6 kVAC` galvanic isolation!). |
| **UL 94 V-0 Alternate** | **Bambu Lab PC FR** (`bambu-lab-bambu-filament-pc-fr`) | **V-0** (`70 °C` aged) | `108 °C / 113 °C` (`T_g 145 °C`) | `94 MPa` | `+12 to +26 °C` | **APPROVED V-0 ALTERNATE** — Electrically insulating UL 94 V-0 drop-in. |
| **Extreme-Temp / Fuel Upgrade** | **Polymaker Fiberon `PPS-GF20`** (`polymaker-fiberon-pps-gf20`) | **V-0** @ `1.5 mm` | **`125.8 °C / 236.3 °C`** | `118 MPa` | **`+30 to +154 °C`** | **APPROVED AEROSPACE UPGRADE** — Glass-filled, fuel/Skydrol-resistant, extreme HDT. |
| **Rejected** | PETG / PETG-rCF08 / PLA | HB / Unrated | `55–68.6 °C` | — | **Negative** | **REJECTED** — Softens below `+70 °C` avionics ambient. |

---

## 4. Dimensions, Mass Breakdown & Live Verification Summary

Every figure below is read directly from [`aircraft_40a_bus_enclosure_cad.json`](../../cad/aircraft_40a_bus_enclosure/out/aircraft_40a_bus_enclosure_cad.json) and [`parts.json`](../../cad/aircraft_40a_bus_enclosure/out/parts.json):

| Parameter | Verified Value | Notes / Limit |
|---|---:|---|
| **Overall Footprint (w/ Cradle Legs)** | **`282.0 × 92.4 × 66.0 mm`** | `86.4 mm` total Z including `20.4 mm` `#10-32` stud drop below `Z = 0` (`15 mm` shorter & `7.6 mm` narrower than Rev A!) |
| **Commodity `120×69×36` Heatsink** | **`120.0 × 69.0 × 36.0 mm`** | `Z = 8.0 .. 44.0 mm` (`8.0 mm` open air plenum beneath all 16 fins; ZERO drilled holes!) |
| **Lean `2.0 mm` `PA612-CF15` Shroud** | **`218.4 × 92.4 × 28.0 mm`** | `base_tray` (`Z = 38.0..53.0`) + `vented_lid` (`Z = 53.02..66.0`) |
| **Airframe `#10-32` Mounting Pattern** | **`265.0 × 52.0 mm`** | `4× #10-32 × 1"` hex bolts + `5/8"` `AN970-3` fenders + `#10-32` Nylocs |
| **Printed `PA612-CF15` Shroud (2×)** | **`136.18 g` solid / `~113 g` sliced** | `base_tray` (`87.34 g` / `~66 g`) + `vented_lid` (`48.85 g` / `~47 g`) |
| **Printed `PA612-CF15` Cradle Legs (2×)** | **`104.41 g` solid / `~78 g` sliced** | `cradle_leg_in` (`52.21 g` / `~39 g`) + `cradle_leg_out` (`52.21 g` / `~39 g`), **`25.7×` SF @ `20 G`** |
| **Total Printed Polymer (`4` STLs)** | **`240.59 g` solid / `~191 g` sliced** | `4–5` walls + `25–35%` Gyroid infill (`~$13.37` retail -> `$10.31` bulk!) |
| **Commodity `120×69×36` Heatsink Mass** | **`298.07 g`** | Generic `$6–$9` Amazon/AliExpress black-anodized extrusion (`0.3%` match to `~297 g`) |
| **`1.5 mm` `6 W/m·K` Silicone Pad** | **`22.44 g`** | `$2–$3` `120 × 62 × 1.5 mm` (`1.20 mm` compressed, `> 6 kVAC`) |
| **Male Brass Studs, SAE HW & RF Lug** | **`124.65 g`** | `4×` C36000 `#10-32` brass studs + Bellevilles + jam nuts + SS Phillips/hex hardware + copper `#4` lug |
| **Populated 40 A 6L 2 oz PCBA (Ref.)** | **`273.75 g`** | `212 × 86 × 1.6 mm` + `BMI-S-207` + `L1..L12` + `CD1..CD8` |
| **Total Flight-Ready Unit Mass** | **`~910 g` sliced / `959.5 g` solid** | **`2.01 lb` sliced (`2.12 lb` solid) — `~700 g` LIGHTER than Rev A `SK 49`!** CG `[+4.13, -1.42, +37.30] mm` |
| **3D B-Rep Interference Audit** | **`0 / 4,095` clashes** | **PASS** across all `91` solid parts (zero-exception strict B-Rep + `nihil render --clash: none`!) |
| **Tool Access (3D Sweep)** | **`0` hits** | **PASS** — `3/8"` deep socket (`Ø14.5 mm`) on `J1..J4` w/ lid ON & bulkhead bolts; `Phillips #1/#2` + `11/32"` ONLY! |
| **IP2X Cooling Vent Open Area** | **`3,562.3 mm²`** | Top `2,789.2` + Side `83.2` + Lower `689.9 mm²` (`<= 2.8 mm` max slot) + `100%` open 16-fin plenum |
| **FDM Support-Free Overhang (`> 45°`)** | **`0.00 mm²` on all 4 STLs** | `base_tray (+z)`, `vented_lid (-z)`, `cradle_leg_in (+y)`, `cradle_leg_out (+y)` |
| **Measured Min Wall (`1,200` rays/part)** | **`1.61 / 1.84 / 4.02 / 4.21 mm`** | `0` thin samples across all `4,800` rays (`base_tray` local `1.61 mm` @ `H5/H6` `>= 1.50 mm` spec!) |
| **`PA612-CF15` `0.6%` Shrinkage Fits** | **`1.10 mm` / `2.40 mm`** | Required `0.730 mm` (`lid/base`) & `0.716 mm` (`base/PCB`) — **PASS** |
| **Nihil Assembly Guide (`--check`)** | **`31 steps, 91 paths, 0 problems`** | `0` forced paths — exit 0 |

---

## 5. Zero-Allen-Key US SAE Fastener, Torque & Tool Accessibility Matrix

Every single fastener uses **standard Phillips screwdrivers (`#1/#2`) and `11/32"` / `3/8"` nut drivers/sockets ONLY** (`0` tool hits verified in 3D):

| Fastener Group | Qty | Hardware Specification (`lib` ID) | Tool & Verified 3D Sweep | Torque | Service Note |
|---|---:|---|---|---:|---|
| **Captive Male Power Studs (`J1..J4`)** | 4 stacks (20 pcs) | `#10-32 × 3/4"` C36000 brass hex bolt (captive pointing UP in `3/8"` `base_tray` pocket w/ `3.7 mm` floor!) + `#10` bronze Belleville + `#10-32` brass thin jam nut + `#10` SS washer (`wsh-ansi-b18-22-1-narrow-10-a2`) + `#10-32` SS Nyloc (`nut-asme-b18-16-6-nylon-insert-locknut-10-32-a2`) | **`3/8"` deep nut driver / socket** (`Ø14.5 mm` OD) **WITH `vented_lid` ON** | `2.0 N·m` (`18 in-lbf`) jam nut; `2.5 N·m` (`22 in-lbf`) cable Nyloc | `>120 A` brass current path; `4.4 mm` divider; `1.77 mm` stud recess below roof; zero PCB solder torque! |
| **Composite Bulkhead Mounts** | 4 stacks (12 pcs) | `#10-32 × 1"` 18-8 SS hex-head bolt (`3/8"` AF) + `5/8"` `AN970-3` SS fender washer + `#10-32` SS Nyloc (`nut-asme-b18-16-6-nylon-insert-locknut-10-32-a2`) | **`3/8"` socket / wrench** top & bottom (`Ø14.5 mm` clear past `base_tray` ears!) | `3.5 N·m` (`31 in-lbf`) | `265.0 × 52.0 mm` pattern; `5/8"` fenders protect composite panels up to `8 mm` thick! |
| **Cradle Leg -> `base_tray` Ears** | 4 stacks (12 pcs) | `#8-32 × 3/4"` Phillips #2 pan (`scr-asme-b18-6-3-8-32x3-4-a2`) + `#8` narrow washer (`wsh-ansi-b18-22-1-narrow-8-a2`) + `#8-32` SS Nyloc (`nut-asme-b18-16-6-nylon-insert-locknut-8-32-a2`) | **`Phillips #2`** top + **`11/32"` wrench/socket** bottom | `1.8 N·m` (`16 in-lbf`) | Clamps continuous-CF cradle legs onto `base_tray` ears capturing the `120×69×36` heatsink with zero metal holes! |
| **Lid Self-Tapping Closure** | 4 | `#6-32 × 1"` Phillips #2 pan self-tap (`scr-asme-b18-6-3-6-32x1-a2`) at `(±112.4, ±41.8)` | **`Phillips #2`** straight down | `0.60 N·m` (`5.3 in-lbf`) | `12.38 mm` (`3.5× D`) bite into `base_tray` pilasters (**same exact SKU as 10 A enclosure!**). |
| **PCB & `H5` `CHASSIS_RF` Clamps** | 6 + 6 + 1 | `#4-40 × 3/8"` Phillips pan (`scr-asme-b18-6-3-4-40x3-8-a2`) + `#4` narrow washer (`wsh-ansi-b18-22-1-narrow-4-a2`) + `#4` tinned-copper ring lug at `H5 (-1.0, +37.5)` | **`Phillips #1/#2`** straight down (lid off) | `0.45 N·m` (`4.0 in-lbf`) | `7.1 mm` bite into integral `PA612-CF15` bosses — evenly compresses the `1.5 mm` pad to `1.20 mm` & exits `H5` RF braid out `+Y` notch! |
