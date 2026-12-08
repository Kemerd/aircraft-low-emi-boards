# Experimental Aircraft 10 A 28V→14V Converter Enclosure (Featherweight PA612-CF15 + US SAE) — Mechanical, Thermal & Material Spec

**Assembly ID:** `aircraft_28v_14v_enclosure`  
**Target PCB:** [`pcb/aircraft_28v_14v_sc/`](../../pcb/aircraft_28v_14v_sc/) (`118.0 × 56.0 × 1.6 mm`, 6-layer `[2,1,1,1,1,2]` oz ENIG, locked to `pcb-lead` `#59`)  
**CAD Builder:** [`cad/aircraft_28v_14v_enclosure/build_aircraft_28v_14v_enclosure.py`](../../cad/aircraft_28v_14v_enclosure/build_aircraft_28v_14v_enclosure.py)  
**Hangar Build & Wiring Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `45` parts, **`63.01 g`** printed `PA612-CF15` / **`101.74 g`** housing + all US SAE Phillips hardware / **`196.50 g`** (`6.93 oz`) flight-ready w/ populated PCBA, **`0 / 990`** B-Rep clashes, **`0`** tool-access hits, **`0.00 mm²`** overhang on both printed STLs, `nihil guide build --check` **`0 problems` (`20 steps, 44 paths cast`)**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (`PA612-CF15`, `-X` RF Lug & Studs) | 3D Clash-Check Verification (`0 / 990` Clashes) |
|---|---|
| ![10A Enclosure Isometric Hero](enclosure_iso_hero.png) | ![10A Enclosure Clash Check](enclosure_clash_check.png) |

| Top Plan — IP2X Vents, D12/D13 Ports & Terminal Bays | Underside View — Captive `#8-32` Studs & Nylocs |
|---|---|
| ![10A Top Plan](enclosure_top_vents.png) | ![10A Bottom Studs](enclosure_bottom_studs.png) |

![10A Dimensioned Engineering & Exploded Sheet](enclosure_engineering_sheet.png)

---

## 2. Design Objectives & Avionics Environment

- **Target hardware:** 10 A @ 12–14.4 V (5 A @ 24–28.8 V, ~140 W) ultra-low-EMI LTC7820 switched-capacitor converter PCB (`118.0 × 56.0 × 1.6 mm`, `Laird BMI-S-206` soldered RF shield can, `PLT10HH` dual-stage SMD CM chokes, tallest component `10.2 mm` hybrid polymer caps `C6/C7/C45/C46`, `~5.2 W` continuous dissipation).
- **Operating environment:** Experimental **composite or metal** aircraft avionics bay, **-20 °C to +70 °C** ambient, continuous engine/airframe vibration (RTCA DO-160G Section 8 profile), and rapid hangar serviceability with **ZERO Allen/hex keys** — just a **Phillips #1/#2 screwdriver + `11/32"` nut driver/socket**!
- **Featherweight envelope (`out/aircraft_28v_14v_enclosure_cad.json`):**
  - Core vented shroud (`X × Y × Z`): **`124.0 × 62.0 × 28.5 mm`** (`4.88 × 2.44 × 1.12 in`) with lean `2.0 mm` `PA612-CF15` walls.
  - Overall footprint across captive `#8-32` mounting ears & end cable-lacing lips: **`136.8 × 91.6 × 28.5 mm`** (`44.95 mm` total Z including `16.45 mm` captive `#8-32 × 3/4"` stud protrusion below `Z = 0`).
  - `#8-32` airframe mounting stud hole pattern: **`72.0 mm (X) × 76.8 mm (Y)`** (`2.835" × 3.024"`).
  - Mass breakdown: **`63.01 g`** printed `PA612-CF15` (`base_tray` `39.83 g` + `vented_lid` `23.18 g`, `~$4.41` filament), **`101.74 g`** complete housing + all 25 SAE fasteners + copper `CHASSIS_RF` lug, **`196.50 g`** (`6.93 oz`) total assembled with populated 6-layer PCBA (`CG = [1.03, -2.16, 11.70] mm`).
- **Zero specialty hardware:** Zero heat-set brass inserts, zero loose metal standoffs, zero custom CNC parts, zero lid washers — just **2 support-free printed parts** plus off-the-shelf US aircraft SAE screws (`#4-40`, `#6-32`, `#8-32`) and a standard `#4` tinned copper ring lug.

---

## 3. Verified Filament Trade Study (`PA612-CF15` Fleet Standard)

All polymer properties below come directly from manufacturer TDS data tracked in the project's filament catalog (`cad/filaments/print_choice.json`):

| Candidate | Catalog ID | UL 94 Flame Class | Density | HDT (`1.8 / 0.45 MPa`) | Flex Strength / Modulus | Electrical & Bay Verdict |
|---|---|---|---:|---:|---:|---|
| **Polymaker Fiberon PA612-CF15** *(Fleet Primary)* | `polymaker-fiberon-pa612-cf15` | HB @ `1.5 mm` | `1.03 g/cm³` | **`114 °C / 175 °C`** (Vicat `206.2 °C`) | **`138.0 MPa` / `5.14 GPa`** | **SELECTED (Primary)** — Standardized across all 5 aircraft enclosures: `+44 to +105 °C` margin above `70 °C` bay, ultra-stiff `2.0 mm` thin-wall printability, zero warp, `>10¹² Ω` static-dissipative surface resistivity (safe at `14–28 V` with compact `>= 1.0 mm` air clearances & insulated ring lugs), `~$4.41` per enclosure. |
| **Bambu Lab PC FR** *(UL 94 V-0 Upgrade)* | `bambu-lab-bambu-filament-pc-fr` | **V-0 @ `3.3 mm`** *(CTI 3rd-party, 70 °C aged)* | `1.18 g/cm³` | `108 °C / 113 °C` (`T_g 145 °C`) | `94 MPa` / `2.3 GPa` | **APPROVED V-0 ALTERNATE** — Drop-in electrically insulating UL 94 V-0 print for enclosed cockpit/firewall installations. |
| **Polymaker Fiberon PPS-GF20** *(Fuel/High-Temp Upgrade)* | `polymaker-fiberon-pps-gf20` | **V-0 @ `1.5 mm`** | `1.36 g/cm³` | `125.8 °C / 236.3 °C` | `118 MPa` / `6.7 GPa` | **APPROVED AEROSPACE UPGRADE** — Glass-filled, fuel/oil/Skydrol resistant, extreme HDT; requires `310–350 °C` hardened nozzle. |
| **Sunlu ABS-FR** *(Budget V-0)* | `sunlu-abs-fr` | **V-0** *(maker claim)* | `1.05 g/cm³` | `98 °C` | `65 MPa` / `2.1 GPa` | **APPROVED BUDGET V-0** — `+28 °C` margin above `70 °C` bay; lower stiffness than `PA612-CF15`. |
| **Polymaker Fiberon PETG-rCF08** *(Rejected)* | `polymaker-fiberon-petg-rcf08` | HB @ `1.5 mm` | `1.30 g/cm³` | **`65.7 °C / 68.6 °C`** | — | **REJECTED** — HDT falls **below** the `70 °C` avionics bay ambient and will creep under fastener preload. |

---

## 4. Featherweight Mechanical, Composite `CHASSIS_RF` & Ventilation Architecture

The housing consolidates down to **just two 100% support-free `PA612-CF15` parts**:

1. **Base Tray (`base_tray`, `39.83 g`) — Printed `+Z` up, `0.00 mm²` overhang, `min_wall = 2.000 mm`:**
   - **Lean structural shell:** `2.0 mm` floor and `2.0 mm` perimeter walls (`5` perimeters @ `0.45 mm` line width) rising to `Z_SPLIT = 14.7 mm` with `1.0 mm` radial PCB drop-in clearance (`7.5 mm` under-board plenum clearing bottom components by `4.0 mm`).
   - **4× Captive `#8-32 × 3/4"` Stainless Airframe Mounting Studs:** Four compact `5.6 mm`-thick external mounting ears (`2.6 mm` solid bearing floor, `2.19 mm` minimum hex-corner wall — zero bloated gussets needed with `138 MPa` `PA612-CF15`!) lock **4× ASME B18.6.3 `#8-32 × 3/4"` hex-head stainless machine screws** (`11/32"` A/F) inside top-open anti-rotation hex pockets. Each stud projects **`16.45 mm`** cleanly below `Z = 0` for airframe shelves up to `7 mm` thick with **ANSI B18.22.1 `#8` washers** and **ASME B18.16.6 `#8-32` Nyloc locknuts** (`1.8 N·m`, `11/32"` socket).
   - **4× Integral Molded `PA612-CF15` PCB Standoff Bosses + Composite `CHASSIS_RF` Lug:** Eliminates all 4 loose steel hex standoffs! Four integral bosses (`2.69 mm` radial wall, `2.42 mm` vertical self-tap pilot bores) support the PCB at `Z = 9.5 mm` and accept **4× ASME B18.6.3 `#4-40 × 3/8"` Phillips pan-head screws + `#4` washers** (`0.45 N·m`, Phillips #1/#2 — zero Allen keys!). On `MH_TL (-54.0, +23.0)`, the `#4-40` screw clamps a dedicated **tinned copper `#4` `CHASSIS_RF` ring lug** directly against the PCB's plated ENIG `CHASSIS_RF` pad, exiting straight through a molded `4.4 mm` notch in the `-X` (`28V IN`) wall for a low-inductance braided RF ground strap to the composite aircraft avionics ground bus.
   - **4× Corner `#6-32` Self-Tapping Lid Pilasters (Zero Inserts!):** Compact `Ø9.0 mm` pilasters (`> 7.71 mm` required `2.2D` minimum) with `2.98 mm` (`0.85D`) vertical pilot bores providing **`11.6 mm` (`3.3× D`)** of thread engagement for the `#6-32 × 1"` lid screws.
   - **Integrated End Cable-Lacing / Zip-Tie Lips (`-X` 28V IN & `+X` 14V OUT):** `6.4 mm` end lips with three vertical `2.4 × 3.4 mm` lacing slots flanking twin wire-exit channels aligned behind `J1..J4`.
   - **Lower Intake U-Notches:** 18 IP2X-safe `2.8 mm`-wide U-notches (`254.8 mm²`) along the `±Y` walls feeding cool air into the under-board plenum.

2. **Vented Protective Lid (`vented_lid`, `23.18 g`) — Printed `-Z` up (inverted on flat roof), `0.00 mm²` overhang, `min_wall = 2.000 mm`:**
   - **Ultra-slim `28.5 mm` profile:** `2.0 mm` flat roof (`Z_LID_INNER = 26.5 mm`), clearing the `5.08 mm` Laird `BMI-S-206` RF shield can by `10.32 mm` and the tallest `10.2 mm` hybrid capacitors by `5.20 mm`, while keeping power terminal studs recessed **`0.9 mm`** (Rev A Würth `74651174R`) to **`3.7 mm`** (Rev B Keystone `8199` `#6-32`) safely below the protective rim.
   - **Stepped alignment guide rails:** Drop `2.0 mm` below `Z_SPLIT` with `0.55 mm` radial slip (`1.10 mm` diametral `> 0.548 mm` required for `PA612-CF15` `0.6%` shrinkage) and an internal `36°` support-free ramp.
   - **Shrouded Open-Top Power Terminal Wrench Bays (Rev A & Rev B Compatible):** Twin `15.2 mm`-wide U-channels over `J1/J2` (`-X` 28V IN) and `J3/J4` (`+X` 14V OUT) separated by a solid **`8.8 mm`-thick central dielectric barrier wall**. Verified in 3D for straight-down **`11/32"` (`8.7 mm` / `Ø13.5 mm` OD) and `7 mm` deep-socket access WITH THE LID INSTALLED** — supporting both Rev A Würth `74651174R` M4 REDCUBE studs and Rev B Keystone `8199` `#6-32 × 1/4"` (30 A) bolted studs!
   - **Status LED Ports & IP2X Cooling Vents:** Two `Ø4.2 mm` roof viewing ports dead-on `D12` (Green `14V OK`) and `D13` (Red `/FAULT`), plus **`1,823.1 mm²`** total IP2X-safe convection area (`1,275.4 mm²` top slots + `292.9 mm²` 42° diamond side louvers + `254.8 mm²` lower intake; max slot width `2.8 mm`).
   - **Closure Hardware:** **4× ASME B18.6.3 `#6-32 × 1"` pan-head self-tapping screws** (`0.60 N·m`, Phillips #2) passing through `#23` (`3.91 mm`) close-fit drilled lid bores (`2.34 mm` radial wall) straight into `base_tray` (`11.6 mm` bite). **Identical SKU to the 40 A enclosure lid screws!**

---

## 5. US SAE Hardware Bill of Materials (Zero Inserts, Zero Loose Standoffs)

| Qty | Role | Standard / MPN | Nihil Hardware ID | Torque / Tool |
|---:|---|---|---|---:|
| 4 | Captive airframe mounting studs (`base_tray` ears) | ASME B18.6.3 `#8-32 × 3/4"` hex-head stainless (`11/32"` A/F) | `scr-asme-b18-6-3-8-32x3-4-a2` | Captive hex pocket |
| 4 | Airframe mounting washers (under shelf) | ANSI B18.22.1 `#8` narrow plain washer, 18-8 stainless | `wsh-ansi-b18-22-1-narrow-8-a2` | — |
| 4 | Airframe mounting locknuts (under shelf) | ASME B18.16.6 `#8-32` Nyloc locknut, 18-8 stainless | `nut-asme-b18-16-6-nylon-insert-locknut-8-32-a2` | `1.8 N·m` / `11/32"` socket |
| 4 | PCB retention & `CHASSIS_RF` lug clamp screws | ASME B18.6.3 `#4-40 × 3/8"` pan-head Phillips, 18-8 SS (self-tapping) | `scr-asme-b18-6-3-4-40x3-8-a2` | `0.45 N·m` / `Phillips #1/#2` |
| 4 | PCB `#4` washers | ANSI B18.22.1 `#4` narrow plain washer, 18-8 stainless | `wsh-ansi-b18-22-1-narrow-4-a2` | — |
| 1 | Composite airframe `CHASSIS_RF` RF ground lug | Tinned copper `#4` uninsulated ring terminal (`16–14 AWG` / braid) | Off-the-shelf (`TE / Panduit`) | Clamped under `MH_TL` `#4-40` |
| 4 | Lid closure screws (shared SKU w/ 40 A!) | ASME B18.6.3 `#6-32 × 1"` pan-head self-tapping (Type F / Plastite), 18-8 SS | `scr-asme-b18-6-3-6-32x1-a2` | `0.60 N·m` / `Phillips #2` |

---

## 6. Automated Verification Summary (`aircraft_28v_14v_enclosure_cad.json`)

| Check | Result | Measured Value |
|---|---|---|
| **3D B-Rep Interference** | **PASS** | `0` clashes across `990` solid pairs (`45` total parts) |
| **3D Tool-Access Sweep** | **PASS** | `0` hits (`11/32"` / `7 mm` deep socket `Ø13.5 mm` w/ lid ON, `11/32"` studs, `Phillips #1/#2` ONLY — zero Allen keys!) |
| **IP2X Thermal Vent Area** | **PASS** | `1,823.1 mm²` total (`<= 2.8 mm` max slot width; `D12/D13` `Ø4.2 mm` ports aligned) |
| **FDM Support-Free Overhang (`> 45°`)** | **PASS** | `base_tray (+Z) = 0.00 mm²`, `vented_lid (-Z) = 0.00 mm²` (100% watertight) |
| **Minimum Wall Thickness (`1,200` rays/part)** | **PASS** | `base_tray = 2.000 mm`, `vented_lid = 2.000 mm` (`0` thin samples `< 1.8 mm`) |
| **`PA612-CF15` Shrinkage Fit (`0.6%`)** | **PASS** | `vented_lid / base_tray`: `1.10 mm` designed `> 0.548 mm` required |
| **Nihil Assembly Guide (`--check`)** | **PASS** | `20 steps, 44 paths cast, 0 problems, 0 forced paths` |
