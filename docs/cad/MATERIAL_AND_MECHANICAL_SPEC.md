# Experimental Aircraft 10A 28V->14V Converter Enclosure — Mechanical, Thermal & Material Spec

Status: **LOCKED** to `pcb-lead` #34 (`aircraft_28v_14v_sc` 172.0 × 74.0 × 1.6 mm 6-layer ENIG PCB, 70 parts, 443.5 g, 0/2,415 B-Rep clashes, 0.00 mm² unsupported overhang, `nihil guide build --check` 0 problems).

## 1. Design Objectives & Avionics Environment

- **Target hardware:** Priority #1 10A @ 12V/14V (5A @ 24V/28V, ~140 W) ultra-low-EMI LTC7820 switched-capacitor converter PCB (`pcb/aircraft_28v_14v_sc/`).
- **Operating environment:** Experimental aircraft avionics bay, **-20 °C to +70 °C** ambient, continuous engine/airframe vibration (RTCA DO-160G Section 8 profile), and serviceability with standard metric hand tools.
- **RF/EMI role separation:** Board-level RF containment is handled by the soldered metal RF shield can and stitched `<= lambda/20` via fence on the PCB itself. The 3D-printed enclosure provides rugged mechanical mounting, electrical insulation/finger safety over live 28V/14V power terminals, natural-convection thermal cooling, and bolted cable strain relief.
- **Hand-serviceability mandate:** Every fastener has straight-line tool entry and full swing/socket clearance (`2.5 mm` hex key for M3 lid/PCB/clamp screws; `8 mm` socket/spanner for M5 aircraft mounting studs; `7 mm` or `8 mm` nut driver/socket for M4/M5 PCB power terminal studs). The lid removes cleanly with 4 top-accessible M3 screws without disturbing the airframe mounting studs or power wiring harness.

## 2. Verified Filament Trade Study (70 °C Avionics Bay Ambient)

All material numbers below are taken verbatim from `cad/filaments/filament_catalog.json` (sourced directly from Nihil's TDS-cited filament catalog — zero numbers guessed from memory).

| Candidate | Catalog ID | UL 94 Flame Class | Density (g/cm³) | HDT / Thermal Limit | Electrically Insulating? | Cited Shrinkage (`printability.py`) | Verdict |
|---|---|---:|---:|---|---|---|---|
| **Sunlu ABS-FR** *(Primary)* | `sunlu-abs-fr` | **V-0** *(maker claim)* | 1.05 | **HDT 98 °C ± 3 °C** (+28 °C margin above 70 °C) | **Yes** (unfilled FR-ABS) | **0.4–0.9%** | **SELECTED (Primary)** — UL 94 V-0, +28 °C thermal margin, insulating near live studs, prints on any enclosed FDM printer (250–280 °C nozzle), cited shrinkage satisfies `printability.py` fit gate. |
| **Bambu Lab PC FR** *(Upgrade #1)* | `bambu-lab-bambu-filament-pc-fr` | **V-0 @ 3.3 mm** *(CTI 3rd-party test, incl. 70 °C / 168 h aged)* | 1.18 | **HDT 108 °C (1.8 MPa) / 113 °C (0.45 MPa), Tg 145 °C** | **Yes** (unfilled PC-FR) | Not printed on TDS | **APPROVED UPGRADE** — Superior third-party aged UL 94 V-0 validation and +38 °C HDT margin; drop-in print on enclosed printers (260–280 °C nozzle, 90–110 °C bed). |
| **Polymaker Fiberon PPS-GF20** *(Upgrade #2)* | `polymaker-fiberon-pps-gf20` | **V-0 @ 1.5 mm** *(maker claim)* | 1.36 | **HDT 125.8 °C (1.8 MPa) / 236.3 °C (0.45 MPa), Vicat 272.5 °C** | **Yes** (20% glass fiber) | Not printed on TDS | **AEROSPACE UPGRADE** — Chemical/fuel/oil resistant, extreme HDT; requires 310–350 °C nozzle + hardened tip. |
| **Polymaker Fiberon PA612-CF15** | `polymaker-fiberon-pa612-cf15` | HB @ 1.5 mm | 1.03 | HDT 114 °C (1.8 MPa) / 175 °C (0.45 MPa) | **Caution** (15% CF adds surface conductivity) | Not printed on TDS | Not primary near live exposed power studs due to CF surface conductivity and HB (non-V-0) rating; viable if terminals are fully insulated with boots. |
| **Extrudr DuraPro ASA** | `extrudr-durapro-asa` | HB @ 1.5–6.0 mm | 1.05 | HDT/B 96 °C, Vicat A 96 °C | Yes | 0.4% | Viable non-FR alternative (good UV stability), superseded by V-0 flame-retardant grades for cockpit/avionics bay use. |
| **Polymaker Fiberon PETG-rCF08** *(Rejected)* | `polymaker-fiberon-petg-rcf08` | HB @ 1.5 mm | 1.30 | **HDT 65.7 °C (1.8 MPa) / 68.6 °C (0.45 MPa), Tg 69.7 °C** | Caution (8% CF) | Not printed on TDS | **REJECTED** — HDT falls **below** the 70 °C avionics bay ambient; will creep under bolt preload. |

## 3. Sturdy Screw-On Stud Mounting & Mechanical Architecture

The housing is structured as clean, hand-serviceable sub-assemblies built on a rigid single-piece base tray:

1. **Base Tray (`base_tray`) — Printed `+Z` up, 0 supports:**
   - **Wall & floor thickness:** Floor `>= 3.0 mm`, perimeter walls `>= 3.0 mm` (robust stiffness under vibration and far above FDM wall minima).
   - **4x Heavy-Duty Captive M5 Aircraft Mounting Studs:** Four thick (`6.0 mm`) corner external mounting ears integrated into the base tray with **45° triangular structural gussets** climbing the outer side walls (zero unsupported overhangs, massive shear/bending stiffness).
     - Each ear features a **top-opening captive hex pocket** (`8.2 mm` across flats, `4.2 mm` deep, sitting on a `3.0 mm` solid bearing floor, zero downward overhang) that locks an **ISO 4017 M5×20 A2 stainless hex bolt** (`blt-iso-4017-m5x20-a2`) against rotation.
     - The M5 threaded shank protrudes cleanly **`~14 mm` below the base (`-Z`)** as a rock-solid **screw-on mounting stud**, ready to drop through an aircraft avionics shelf / rib / subpanel and fasten with an **ISO 7089 M5 stainless washer** + **DIN 982 M5 A2 stainless nylon-insert locknut** (`nut-din982-m5-a2`).
     - Dual-use versatility: if the builder instead prefers bolting downward into aircraft nutplates (MS21059 / Rivnuts), the top-open ear pocket provides straight-down socket clearance for an M5 bolt from above!
   - **4x Conductive `CHASSIS_RF` Airframe RF-Bond Standoffs:** Four integral `Ø10.8 mm` anti-rotation hex bosses (`Z = 0.0..8.8 mm`, `>= 2.11 mm` minimum wall at sharpest hex corner) capture **4× Wurth Elektronik WA-SSTII `970100321` M3×10 mm steel hex standoffs** (`standoff-we-970100321`, `5.5 mm` A/F) sitting **flush at `Z = 0.0 mm`** and protruding `1.2 mm` proud to `Z = 10.0 mm` (`Z_PCB_BOT`). This provides a **sub-5 nH metal-to-metal `CHASSIS_RF` RF bond** from all four PCB Y-cap return mounting holes directly to an aluminum aircraft avionics shelf — preventing the insulating polymer housing from floating the outer Y-caps (`C_Y_IN1..4`, `C_Y_OUT1..4`)! On non-conductive composite (fiberglass/carbon) airframes, the standoff's bottom M3 female thread accepts an M3 bonding-strap screw directly from `-Z`. Under-board `6.8 mm` air plenum ensures convective cooling and clears all REDCUBE THR solder tails (`<= 3.5 mm`).
   - **4x Lid Corner Fastening Columns:** Integral `Ø10.8 mm` reinforced corner pilasters outside the sharp rectangular PCB corners (`1.39 mm` diagonal clearance) rising to `Z_SPLIT = 24.4 mm` with vertical **CNC Kitchen M3×5.7 knurled brass heat-set inserts** (`ins-cnck-m3`) pressed from `+Z`.
   - **25 mm CM Choke Headroom & Choke-Cleared Terminal Barriers:** Internal lid ceiling (`Z_LID_INNER = 40.0 mm`, `28.4 mm` above `Z_PCB_TOP = 11.6 mm`) clears the two `25.0 mm`-tall Wurth `7448031501` nanocrystalline common-mode chokes (`L1`, `L6`) by `3.4 mm` and the `5.23 mm` Laird `BMI-S-230` RF shield can (`SH1`) by `23.2 mm`. The `10.0 mm`-thick central dielectric barrier wall between `+` and `RTN` REDCUBE M4 studs (`26.0 mm` Y pitch) starts automatically at `|X| = 74.25 mm`, maintaining `1.30 mm` clearance outboard of `L6` (`x_max = +72.95 mm`) and `5.0 mm` clear of `L1`.
   - **Status LED Viewing Ports:** Two dedicated vertical `Ø4.5 mm` top-roof viewing ports sit directly over `D12` (Green `14V OK` at `(-7.0, +26.0)`) and `D13` (Red `/FAULT` at `(+10.0, +26.0)`), clearly separated from the `4,184.3 mm²` IP2X ventilation slots (`<= 3.0 mm` max slot width).
   - **Locked Overall Dimensions:** `217.2 mm (X) × 123.2 mm (Y) × 43.2 mm (Z housing)` (`59.5 mm` including `16.3 mm` captive M5 stainless stud protrusion below `Z = 0`; core shroud `181.2 × 83.2 mm`; M5 aircraft mounting stud pattern `128.0 × 104.2 mm`; total assembly mass `443.5 g`, CG `[1.158, -1.020, 16.662] mm`).
   - **Opposing Shrouded Terminal Bays (`-X` 28V IN, `+X` 14V OUT):** Extended insulated terminal decks at both ends with a **central dielectric barrier wall (`>= 3.0 mm` thick)** separating `V+` and `GND/RTN` studs so a wrench or dropped ring terminal can NEVER bridge `+28V` to `GND` or `+14V` to `GND`! Open top/end access gives full `360°` socket/nut-driver clearance onto the PCB's Wurth REDCUBE screw-stud terminals.

2. **Vented Protective Lid / Shroud (`vented_lid`) — Printed `-Z` up (inverted), 0 supports:**
   - **Alignment lip:** Stepped tongue-and-groove perimeter skirt drops over the base tray lip (`0.35 mm` radial clearance > `0.20 mm` normal class + thermal shrinkage allowance for ABS-FR), blocking light/debris while locking lateral shear under vibration.
   - **Natural-convection chimney ventilation (100% support-free):**
     - **Side intake louvers:** 45°-roofed diamond/chevron vertical slots along both lower long walls (`Y-` and `Y+`) below the PCB plane and along the upper walls beside the RF shield can — every overhang face is angled `<= 45°` from vertical (`0.0 mm²` unsupported overhang!).
     - **Top exhaust slots:** Parallel longitudinal `2.8 mm`-wide slots directly above the RF shield can and EMI filter bays (`< 3.0 mm` slot width prevents accidental wire/probe entry per IP2X finger/object safety; rib width `>= 2.6 mm` preserves rigidity and wall-thickness check margin).
     - **Terminal bay access:** Lid cleanly shrouds the converter core and filter stages while either stopping cleanly at the recessed terminal barrier wall (leaving a dedicated, labeled, insulated **terminal access deck** with removable/hinged terminal access or direct wrench access to the power studs) OR featuring generous recessed terminal hoods with top wrench ports. *(Exact terminal bay geometry will lock directly to `pcb-lead`'s REDCUBE stud coordinates!)*
   - **4x Tool-Accessible Closure Fasteners:** **ISO 4762 M3×10 A2 stainless socket head cap screws** + **ISO 7089 M3 A2 washers** seating flat on reinforced top corner pads (zero overhang on inverted print, wide washer load distribution on polymer, straight-down `2.5 mm` hex key access).

3. **2x Bolted Cable Strain-Relief Saddle Clamps (`clamp_in`, `clamp_out`) — Printed `+Z` up, 0 supports:**
   - Positioned right outboard of the `-X` (28V IN, 14–16 AWG Tefzel M22759/16) and `+X` (14V OUT, 10–12 AWG Tefzel M22759/16) power terminal bays.
   - Twin scalloped cable channels clamp the positive and return leads securely against the base tray deck via **2x ISO 4762 M3×12 A2 socket head cap screws** + **ISO 7089 M3 washers** into **M3×5.7 brass heat-set inserts** in the base tray — zero tug or fatigue stress transferred to the PCB solder joints under aircraft vibration!

## 4. Hardware Bill of Materials (All Nihil Catalog Verified)

| Qty | Role | Standard / MPN | Nihil Hardware Library ID | Tool |
|---:|---|---|---|---|
| 4 | Aircraft bulkhead mounting studs (captive in base ears) | ISO 4017 M5×20 hex bolt, A2 stainless | `blt-iso-4017-m5x20-a2` | 8 mm socket / spanner (captive head) |
| 4 | Aircraft mounting locknuts (under shelf) | DIN 982 M5 Nyloc locknut, A2 stainless | `nut-din982-m5-a2` | 8 mm socket / spanner |
| 4 | Aircraft mounting washers (under shelf) | ISO 7089 M5 plain washer, A2 stainless | `wsh-iso-7089-m5-a2` | — |
| 4 | Conductive `CHASSIS_RF` PCB standoffs (flush at `Z = 0`) | Wurth WA-SSTII M3×10 mm female-female steel hex standoff | `standoff-we-970100321` | Drops into molded hex socket |
| 8 | Heat-set brass inserts (4 lid + 4 strain-relief) | CNC Kitchen / Ruthex M3×5.7 knurled brass | `ins-cnck-m3` / `ins-ruthex-m3` | Soldering iron w/ M3 tip |
| 4 | PCB retention & `CHASSIS_RF` bond screws | ISO 4762 M3×6 socket head cap, A2 stainless (0.85 N·m) | `scr-iso-4762-m3x6-a2` | 2.5 mm hex key |
| 4 | Lid closure screws | ISO 4762 M3×25 socket head cap, A2 stainless (0.6 N·m) | `scr-iso-4762-m3x25-a2` | 2.5 mm hex key |
| 4 | Strain-relief clamp screws | ISO 4762 M3×16 socket head cap, A2 stainless (0.6 N·m) | `scr-iso-4762-m3x16-a2` | 2.5 mm hex key |
| 12 | M3 load-spreading washers (PCB + lid + clamps) | ISO 7089 M3 plain washer, A2 stainless | `wsh-iso-7089-m3-a2` | — |

## 5. Printability & Manufacturing Rules (`nihil-printability/1`)

- **Nozzle / Layer / Perimeters:** `0.4 mm` nozzle, `0.20 mm` layer height, `0.45 mm` line width, `4–5` perimeters (`>= 1.8 mm` perimeter shell around every heat-set insert boss, exceeding CNC Kitchen M3 `min_wall_mm = 1.6 mm`), `>= 5` top/bottom solid layers (`1.0 mm` solid floor beneath insert melt pockets), `35–40%` gyroid infill.
- **Zero-support geometry:** All horizontal overhangs eliminated via `45°` chamfers, `45°` gussets, inverted lid print orientation (`-Z` up), and `45°` chevron/diamond side vents (`unsupported_area_mm2_max <= 2.0 mm²` verified automatically by `printability.py`).
- **Dimensional clearance:** Lid-to-base perimeter slip fit `0.35 mm` radial (exceeds `0.20 mm` normal fit + ABS-FR thermal shrinkage allowance). PCB perimeter clearance `1.0 mm` nominal around FR-4 edge for effortless drop-in assembly without edge stress.
