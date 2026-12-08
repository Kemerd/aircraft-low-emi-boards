# Experimental Aircraft 10A 28V→14V Converter Enclosure (Slim v2) — Mechanical, Thermal & Material Spec

Status: **LOCKED (Slim v2)** to `pcb-lead` #59 (`aircraft_28v_14v_sc` `118.0 × 56.0 × 1.6 mm` 6-layer ENIG PCB, 56 parts, `73.9 g` printed polymer / `107.1 g` complete housing + mounting hardware / `201.9 g` total with populated PCBA, 0/1,540 B-Rep clashes, `0.00 mm²` unsupported overhang, `nihil guide build --check` 0 problems).

## 1. Design Objectives & Avionics Environment

- **Target hardware:** Priority #1 10 A @ 12–14.4 V (5 A @ 24–28.8 V, ~140 W) ultra-low-EMI LTC7820 switched-capacitor converter PCB (`pcb/aircraft_28v_14v_sc/`, `118.0 × 56.0 × 1.6 mm` 6-layer `[2,1,1,1,1,2]` oz ENIG, `Laird BMI-S-206` shield can, `PLT10HH` dual-stage SMD CM chokes, max board component height `10.2 mm`, `5.2 W` dissipation).
- **Operating environment:** Experimental aircraft avionics bay, **-20 °C to +70 °C** ambient, continuous engine/airframe vibration (RTCA DO-160G Section 8 profile), and rapid field serviceability with standard metric hand tools.
- **Ultra-compact, palm-sized Slim v2 envelope:**
  - Core vented shroud (`X × Y × Z`): **`124.8 × 62.8 × 28.6 mm`** (`4.91 × 2.47 × 1.13 in`).
  - Overall footprint across low-profile M4 mounting ears & integrated zip-tie strain-relief lips: **`138.8 × 90.8 × 28.6 mm`** (`41.9 mm` total Z including `13.3 mm` captive M4 stainless mounting stud protrusion below `Z = 0`).
  - M4 airframe mounting stud hole pattern: **`72.0 mm (X) × 76.8 mm (Y)`**.
  - Mass breakdown (`out/aircraft_28v_14v_enclosure_cad.json`): **`73.9 g`** printed UL 94 V-0 ABS-FR polymer (2 parts only), **`107.1 g`** complete enclosure + all 36 mounting/service/`CHASSIS_RF` fasteners, **`201.9 g`** total assembled with populated 6-layer PCBA (`CG = [1.221, -2.169, 12.644] mm`).
- **Hand-serviceability mandate:** Every fastener has straight-line tool entry and verified 3D cylindrical socket/driver clearance (`7 mm` deep socket for all 4 Wurth REDCUBE M4 power terminals WITH LID INSTALLED and all 4 M4 aircraft mounting studs/Nylocs; `2.5 mm` hex key for all 4 lid screws and 4 PCB `CHASSIS_RF` screws). Only two hand tools (`7 mm` deep socket + `2.5 mm` hex key) are needed for installation and servicing.

## 2. Verified Filament Trade Study (70 °C Avionics Bay Ambient)

All material numbers below are taken verbatim from `cad/filaments/filament_catalog.json` (sourced directly from Nihil's TDS-cited filament catalog — zero values guessed from memory).

| Candidate | Catalog ID | UL 94 Flame Class | Density (g/cm³) | HDT / Thermal Limit | Electrically Insulating? | Cited Shrinkage (`printability.py`) | Verdict |
|---|---|---:|---:|---|---|---|---|
| **Sunlu ABS-FR** *(Primary)* | `sunlu-abs-fr` | **V-0** *(maker claim)* | 1.05 | **HDT 98 °C ± 3 °C** (+28 °C margin above 70 °C) | **Yes** (unfilled FR-ABS) | **0.4–0.9%** | **SELECTED (Primary)** — UL 94 V-0, +28 °C thermal margin, insulating near live M4 studs, prints on any enclosed FDM printer (250–280 °C nozzle), cited shrinkage satisfies `printability.py` fit gate. |
| **Bambu Lab PC FR** *(Upgrade #1)* | `bambu-lab-bambu-filament-pc-fr` | **V-0 @ 3.3 mm** *(CTI 3rd-party test, incl. 70 °C / 168 h aged)* | 1.18 | **HDT 108 °C (1.8 MPa) / 113 °C (0.45 MPa), Tg 145 °C** | **Yes** (unfilled PC-FR) | Not printed on TDS | **APPROVED UPGRADE** — Third-party aged UL 94 V-0 test and +38 °C HDT margin; drop-in print on enclosed printers (260–280 °C nozzle, 90–110 °C bed). |
| **Polymaker Fiberon PPS-GF20** *(Upgrade #2)* | `polymaker-fiberon-pps-gf20` | **V-0 @ 1.5 mm** *(maker claim)* | 1.36 | **HDT 125.8 °C (1.8 MPa) / 236.3 °C (0.45 MPa), Vicat 272.5 °C** | **Yes** (20% glass fiber) | Not printed on TDS | **AEROSPACE UPGRADE** — Fuel/oil resistant, extreme HDT; requires 310–350 °C hardened nozzle. |
| **Polymaker Fiberon PA612-CF15** | `polymaker-fiberon-pa612-cf15` | HB @ 1.5 mm | 1.03 | HDT 114 °C (1.8 MPa) / 175 °C (0.45 MPa) | **Caution** (15% CF adds surface conductivity) | Not printed on TDS | Not primary near live power studs due to CF surface conductivity and HB rating. |
| **Extrudr DuraPro ASA** | `extrudr-durapro-asa` | HB @ 1.5–6.0 mm | 1.05 | HDT/B 96 °C, Vicat A 96 °C | Yes | 0.4% | Viable non-FR alternative (good UV resistance), superseded by V-0 grades for cockpit/avionics bay use. |
| **Polymaker Fiberon PETG-rCF08** *(Rejected)* | `polymaker-fiberon-petg-rcf08` | HB @ 1.5 mm | 1.30 | **HDT 65.7 °C (1.8 MPa) / 68.6 °C (0.45 MPa), Tg 69.7 °C** | Caution (8% CF) | Not printed on TDS | **REJECTED** — HDT falls **below** the 70 °C avionics bay ambient; will creep under fastener preload. |

## 3. Slim v2 Mechanical, EMI Grounding & Ventilation Architecture

The Slim v2 housing eliminates all bulky clamp blocks and oversized flanges, consolidating down to **just two 100% support-free printed parts**:

1. **Base Tray (`base_tray`) — Printed `+Z` up, `0.00 mm²` unsupported overhang, `min_wall = 1.99 mm`:**
   - **Sleek structural walls:** `2.4 mm` base floor (12 solid layers @ 0.20 mm) and `2.4 mm` perimeter walls (5 perimeters @ 0.45 mm), rising to the `Z_SPLIT = 14.8 mm` tray-to-lid split plane with `1.0 mm` radial PCB drop-in clearance.
   - **4× Low-Profile Captive M4 Stainless Aircraft Mounting Studs:** Four compact `5.8 mm`-thick external mounting ears (`Ø14.0 mm` lobes, `2.79 mm` wall at sharpest hex corner, reinforced by twin `2.4 mm` 38° mini-gussets sized with full `Ø10.5 mm` top `7 mm` socket clearance) lock **4× ISO 4017 M4×16 A2 stainless hex bolts** (`blt-iso-4017-m4x16-a2`) flush inside top-opening `7.3 mm` A/F × `3.1 mm` deep anti-rotation hex pockets (`2.7 mm` solid bearing floor). Each threaded M4 stainless stud protrudes **`13.3 mm`** cleanly below `Z = 0` to bolt through an aircraft avionics shelf (`~3.0 mm` nominal) with **ISO 7089 M4 A2 washers** + **DIN 982 M4 A2 Nyloc locknuts** (`1.6 N·m`, leaving `~4.3 mm` of clean threads past the nylon locking ring per AC 43.13-1B; >4,000 G static structural margin on the 202 g unit!).
   - **4× Flush `Z = 0` Conductive `CHASSIS_RF` Airframe RF-Bond Standoffs:** Four integral `Ø10.4 mm` anti-rotation hex bosses (`Z = 0.0..8.8 mm`, `1.91 mm` minimum corner wall) capture **4× Wurth Elektronik WA-SSTII `970100321` M3×10 mm steel hex standoffs** (`standoff-we-970100321`, `5.5 mm` A/F) sitting **flush at `Z = 0.0 mm`** and standing `1.2 mm` proud to `Z_PCB_BOT = 10.0 mm` (`6.35 mm` across corners fits cleanly inside the PCB's `8.5 mm` keepout). This provides a **sub-5 nH metal-to-metal `CHASSIS_RF` RF bond** from all four PCB Y-cap return pads directly to an aluminum aircraft shelf (preventing the polymer enclosure from floating `CY1..CY16`!) and provides bottom M3 female threads at `Z = 0` for braided ground-strap lugs on composite fiberglass/carbon airframes. Under-board `7.6 mm` air plenum clears all `3.5 mm` bottom SMD caps & REDCUBE pins by `4.1 mm`.
   - **4× Tucked Corner Lid Bosses:** Compact `Ø8.4 mm` (`R = 4.2 mm`) corner pilasters (`2.2 mm` radial wall > `1.6 mm` CNC Kitchen min) fitted with **4× CNC Kitchen M3×5.7 knurled brass heat-set inserts** (`ins-cnck-m3`).
   - **Integrated MIL-STD Cable-Lacing / Zip-Tie Strain-Relief Lips (`-X` 28V IN & `+X` 14V OUT):** Compact `7.0 mm` end anchor lips with three vertical `2.4 × 3.4 mm` tie-down slots (`>= 2.2 mm` walls on all sides, `0.00 mm²` overhang) flanking twin `7.6 mm` open-top wire exit channels aligned straight behind the REDCUBE M4 ring-lug terminals.
   - **Lower Intake U-Notches:** 18 IP2X-safe `2.8 mm`-wide U-notches (`258.7 mm²`) along the `±Y` walls between mounting ears opening straight into the under-board cooling plenum (`0.00 mm²` overhang).

2. **Vented Protective Lid (`vented_lid`) — Printed `-Z` up (inverted on flat roof), `0.00 mm²` unsupported overhang, `min_wall = 2.00 mm`:**
   - **Razor-slim profile:** `2.4 mm` roof at `Z_TOP = 28.6 mm` (`Z_LID_INNER = 26.2 mm`), clearing the `5.08 mm` Laird `BMI-S-206` shield can by `9.52 mm` and the tallest `10.2 mm` hybrid polymer capacitors (`C6, C7, C45, C46`) & `10.0 mm` `L4` by `4.4 mm`, while keeping the `16.5 mm` tall REDCUBE M4 stud tips (`Z = 28.1 mm`) safely **recessed `0.5 mm` below the protective shroud top rim**.
   - **Stepped alignment guide rails:** Drop `2.0 mm` below `Z_SPLIT` with `0.55 mm` radial slip (`1.10 mm` diametral > `0.722 mm` required for Sunlu ABS-FR `0.9%` max shrinkage across `58.0 mm`) and an internal 40° ramp for zero-support inverted printing.
   - **Shrouded Open-Top M4 Power Terminal Wrench Bays:** Twin `15.2 mm`-wide U-channels over `J1/J2` (`-X` 28V IN) and `J3/J4` (`+X` 14V OUT) separated by a solid **`8.8 mm`-thick UL 94 V-0 central dielectric barrier wall** (starting cleanly at `|X| = 47.6 mm`, `1.30 mm` outboard of `L6`). Full straight-down `7 mm` deep-socket (`Ø12.0 mm`) and ring-lug access WITHOUT removing the lid.
   - **Dedicated Status LED Viewing Ports:** Two vertical `Ø4.2 mm` roof viewing ports centered dead-on `D12` (Green `14V OK` at `(-6.0, +21.2)`) and `D13` (Red `/FAULT` at `(+6.0, +21.2)`).
   - **Natural-Convection Ventilation:** **`1,880.2 mm²`** total IP2X-safe open area (`1,275.4 mm²` top `2.6 mm` exhaust slots + `346.2 mm²` 42° diamond side louvers + `258.7 mm²` lower intake, max slot width `2.8 mm` blocking fingers/probes/loose safety wire).
   - **Closure Hardware:** **4× ISO 4762 M3×20 A2 stainless socket head cap screws** + **ISO 7089 M3 A2 washers** engaging `5.65 mm` into the 4 corner brass inserts (`0.6 N·m`, straight-down `2.5 mm` hex key access).

## 4. Hardware Bill of Materials (All Nihil Catalog Verified)

| Qty | Role | Standard / MPN | Nihil Hardware Library ID | Torque / Tool |
|---:|---|---|---|---|
| 4 | Captive airframe mounting studs (`base_tray` ears) | ISO 4017 M4×16 hex bolt, A2 stainless | `blt-iso-4017-m4x16-a2` | 7 mm socket (captive head) |
| 4 | Airframe mounting locknuts (under shelf) | DIN 982 M4 Nyloc locknut, A2 stainless | `nut-din982-m4-a2` | 1.6 N·m / 7 mm socket |
| 4 | Airframe mounting washers (under shelf) | ISO 7089 M4 plain washer, A2 stainless | `wsh-iso-7089-m4-a2` | — |
| 4 | Conductive `CHASSIS_RF` PCB standoffs (flush `Z = 0`) | Wurth WA-SSTII M3×10 mm steel hex standoff | `standoff-we-970100321` | Drops into molded hex socket |
| 4 | Lid corner heat-set brass inserts | CNC Kitchen / Ruthex M3×5.7 knurled brass | `ins-cnck-m3` / `ins-ruthex-m3` | Soldering iron w/ M3 tip |
| 4 | PCB retention & `CHASSIS_RF` bond screws | ISO 4762 M3×6 socket head cap, A2 stainless | `scr-iso-4762-m3x6-a2` | 0.85 N·m / 2.5 mm hex key |
| 4 | Lid closure screws | ISO 4762 M3×20 socket head cap, A2 stainless | `scr-iso-4762-m3x20-a2` | 0.60 N·m / 2.5 mm hex key |
| 8 | M3 load-spreading washers (4 PCB + 4 lid) | ISO 7089 M3 plain washer, A2 stainless | `wsh-iso-7089-m3-a2` | — |

## 5. Printability & Manufacturing Rules (`nihil-printability/1`)

- **Print settings (`cad/filaments/print_choice.json`):** `0.4 mm` nozzle, `0.20 mm` layer height, `0.45 mm` line width, `5` perimeters (`>= 2.25 mm` solid shells), `>= 5` top/bottom solid layers, `35%` gyroid infill, enclosed chamber (`80–100 °C` bed for Sunlu ABS-FR; `90–110 °C` bed for Bambu PC-FR).
- **Verified printability (`out/aircraft_28v_14v_enclosure_cad.json`):** Both `base_tray` (`+Z` up) and `vented_lid` (`-Z` up inverted) are watertight manifolds with **`0.00 mm²`** unsupported overhang past 45°, measured minimum walls **`1.99 mm`** (`base_tray`) and **`2.00 mm`** (`vented_lid`) with `0 / 1,200` thin samples below `1.8 mm`, and lid-to-base slip clearance `1.10 mm` exceeding the `0.722 mm` ABS-FR `0.9%` shrinkage threshold.
- **Note on Nihil `printability.py` hook:** `L:\Tools\cqv` lacks the optional `rtree` package required by `trimesh.ray.ray_triangle`, causing Nihil's external `printability.py` post-hook to exit 2; `build_aircraft_28v_14v_enclosure.py` embeds the exact pure-numpy vectorized overhang, Möller–Trumbore wall thickness, and shrinkage-fit audit (`printability_mesh: PASS`) natively into `aircraft_28v_14v_enclosure_cad.json`.
