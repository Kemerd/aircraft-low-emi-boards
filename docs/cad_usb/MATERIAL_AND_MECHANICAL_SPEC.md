# Aircraft Ultra-Low-EMI USB-C QC 3.0 / PD 3.0 Charger Enclosure (PA612-CF15 + US SAE Phillips) — Mechanical & Material Spec

**Assembly ID:** `aircraft_usb_charger_enclosure`  
**Target PCB:** [`pcb/aircraft_usb_charger/`](../../pcb/aircraft_usb_charger/) (`58.0 × 26.0 × 1.6 mm` Rev B.2 `4f570a9`, 4-layer `[2,1,1,2]` oz ENIG, JLCPCB-native `HRO TYPE-C-31-M-12` `C165948` USB-C `+0.45 mm` proud of FR-4 edge, locked to `usb-designer` `#289`)  
**CAD Builder:** [`cad/aircraft_usb_charger_enclosure/build_aircraft_usb_charger_enclosure.py`](../../cad/aircraft_usb_charger_enclosure/build_aircraft_usb_charger_enclosure.py)  
**Hangar Build & Installation Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `28` parts, **`16.80 g`** solid / **`~14.9 g`** sliced `PA612-CF15` / **`31.73 g`** housing + all 14 US SAE Phillips fasteners / **`40.84 g` (`1.44 oz`)** solid (`~38.9 g` sliced) flight-ready w/ populated 4L Rev B.2 PCBA, **`0 / 378`** strict zero-exception B-Rep clashes (`clash: none among 28 parts`), **`0`** tool/plug-access hits, **`0.00 mm²`** overhang on both printed STLs (`R1.2 mm` ear & `R1.0 mm` tie-lip 3D root fillets), `nihil guide build --check` **`0 problems` (`15 steps, 27 paths cast`)**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (`PA612-CF15`, USB-C Bay & `#6-32` Ears) | 3D Clash-Check Verification (`0 / 378` Clashes) |
|---|---|
| ![USB Charger Enclosure Isometric Hero](usb_enclosure_iso_hero.png) | ![USB Charger Enclosure Clash Check](usb_enclosure_clash_check.png) |

| Top Plan — IP2X Vents, D3/D4 Ports & `J3`/`J4` Bays | Underside View — `-X` Tie Lip & `#6-32` Studs/Nylocs |
|---|---|
| ![USB Charger Top Plan](usb_enclosure_top_vents.png) | ![USB Charger Bottom Studs](usb_enclosure_bottom_studs.png) |

![USB Charger Dimensioned Engineering & Exploded Sheet](usb_enclosure_engineering_sheet.png)

---

## 2. Design Objectives & Avionics Environment

- **Target hardware:** Ultra-compact `58.0 × 26.0 × 1.6 mm` (`1,508 mm²`) thumb-drive 27 W QC 3.0 / USB-PD 3.0 / PPS aircraft charger designed for wingtip camera bays, overhead cockpit camera consoles, and panel-edge charging mounts (`~2.1 W` continuous dissipation, `Laird BMI-S-202` `3.60 mm` RF shield can, JLCPCB-native `Korean Hroparts TYPE-C-31-M-12` `C165948` `5 A` USB-C receptacle [`8.94 × 7.35 × 3.26 mm`, front mating lip `X = +29.45 mm` / `+0.45 mm` proud of PCB edge for full `6.28 mm` USB-C click-latch, `0.35 mm` inside `+29.80 mm` cavity wall], optional `BOOMELE PHD-2*4A` `6.6 / 11.4 mm` panel breakout `J3` and `HCTL PZ200` ON/OFF `J4`, bottom SMD max height `2.65 mm`).
- **Operating environment:** Experimental **composite or metal** aircraft wing/cockpit bays, **-20 °C to +70 °C** ambient, continuous engine/airframe vibration (RTCA DO-160G Section 8).
- **Zero Allen/Hex Keys, Zero Brass Inserts, Zero CNC Metal:** Standardized on **Phillips pan-head stainless screws** (`#2-56` & `#6-32`) + `#6-32` Nylocs — only a **Phillips screwdriver (`#1/#2`) and `5/16"` nut driver** are required for complete bench assembly and aircraft installation!
- **Thumb-drive featherweight envelope (`out/aircraft_usb_charger_enclosure_cad.json`):**
  - Core vented shroud (`X × Y × Z`): **`63.6 × 31.6 × 17.2 mm`** (`2.50" × 1.24" × 0.68"`) with lean `2.0 mm` `PA612-CF15` walls.
  - Overall footprint across `#6-32` ears & `-X` 18 AWG lacing lip: **`74.6 × 54.4 × 17.2 mm`** (`28.48 mm` total Z including `11.28 mm` `#6-32 × 5/8"` stud drop below `Z = 0`).
  - `#6-32` airframe mounting hole pitch: **`42.8 mm` (`1.685"`)** centered at `X = 0` (`2×` holes — installs effortlessly onto ribs, cockpit rails, or panel lips!).
  - Mass breakdown: **`16.80 g`** printed `PA612-CF15` (`base_tray` `10.23 g` + `vented_lid` `6.57 g`, **`~14.9 g`** sliced), **`31.73 g`** complete housing + all 14 SAE stainless fasteners, **`40.84 g` (`1.44 oz`)** flight-ready w/ populated 4L Rev B.2 PCBA (`CG = [+0.27, +0.06, +6.83] mm`).

---

## 3. Fleet-Standard Material Selection (`Polymaker Fiberon PA612-CF15`)

| Role | Filament (`catalog_id`) | UL 94 Class | Density | HDT (`1.8 / 0.45 MPa`) | Flex Strength | Bay Margin (`70 °C`) |
|---|---|---|---:|---:|---:|---|
| **Primary (Fleet Standard)** | **Polymaker Fiberon `PA612-CF15`** (`polymaker-fiberon-pa612-cf15`) | HB @ `1.5 mm` | `1.03 g/cm³` | **`114 °C / 175 °C`** (Vicat `206.2 °C`) | **`138.0 MPa`** | **`+44 to +105 °C`** — ultra-rigid `2.0 mm` walls, zero warp, `>10¹² Ω` static-dissipative, `$1.18`/unit! |
| **UL 94 V-0 Alternate** | **Bambu Lab PC FR** (`bambu-lab-bambu-filament-pc-fr`) | **V-0** (CTI @ `3.3 mm`, `70 °C` aged) | `1.18 g/cm³` | `108 °C / 113 °C` | `94 MPa` | `+38 to +43 °C` — drop-in electrically insulating V-0 print. |
| **Extreme-Temp Upgrade** | **Polymaker Fiberon `PPS-GF20`** (`polymaker-fiberon-pps-gf20`) | **V-0** @ `1.5 mm` | `1.36 g/cm³` | `125.8 °C / 236.3 °C` | `118 MPa` | `+55.8 to +166.3 °C` — fuel/oil resistant glass-filled upgrade. |

---

## 4. Mechanical, Connector & Ventilation Architecture (2 Support-Free Parts)

1. **Base Tray (`base_tray`, `10.23 g`) — Printed `+Z` up, `0.00 mm²` overhang, `min_wall = 1.799 mm` (`0 / 1,200` thin):**
   - **Integral wall-fused corner PCB bosses:** Four `R = 2.85 mm` bosses fused straight into the `2.0 mm` inner corners elevate `B.Cu` (`max 2.65 mm`) by **`3.80 mm`** (`1.15 mm` air clearance!) and accept **4× `#2-56 × 1/4"` Phillips #1 pan-head screws** (`Ø4.24 mm` head clears `C36` & `J4`; `4.75 mm = 2.18× D` self-tap bite; tips stop `1.05 mm` above `Z = 0` inside clean through-bores). *(Note: the USB-C charger PCB intentionally isolates `GND_IN`, `GND`, and `USB_GND` across dual EMI moats with NPTH corner holes — zero chassis ground strap is bonded at the corners!)*
   - **Integrated `-X` `J1` 18 AWG flying-lead strain-relief lip:** `6.2 mm` end lip with `R1.0 mm` continuous 3D root fillet and twin vertical `2.2 × 3.2 mm` lacing/zip-tie slots right behind an `8.4 × 5.2 mm` exit U-slot so zero harness tug reaches the direct-soldered 18 AWG Tefzel pads.
   - **2× Center-Flank Sturdy `#6-32` Mounting Ears:** `4.6 mm` thick ears with `R1.2 mm` continuous 3D support-free root fillets (top + vertical seams, `0.97 mm` flat margin around pan head; `3.64 mm` radial wall around normal `#6-32` bore) at `(0.0, ±21.4 mm)` (`42.8 mm` pitch) using the **exact same `#6-32 × 5/8"` Phillips #2 pan-head screw SKU** as the lid (`+ #6` narrow washers + `#6-32` Nylocs -> **`> 10,000 G`** static margin on the `~39–41 g` unit!).
   - **Lower IP2X Intake U-Notches & Lower USB-C Relief:** 12 `2.4 mm`-wide intake U-notches (`201.6 mm²`) along `±Y` plus the lower half (`Z = 5.2 .. 10.4 mm`) of the `13.4 mm`-wide `+X` USB-C plug bay.

2. **Vented Protective Lid (`vented_lid`, `6.57 g`) — Printed `-Z` up (inverted), `0.00 mm²` overhang, `min_wall = 1.861 mm` (`0 / 1,200` thin):**
   - **Full-seating `13.4 × 7.8 mm` USB-C plug overmold bay (`+X`):** Split across `base_tray` (`Z = 5.2..10.4`) and `vented_lid` (`Z = 10.4..13.0`, centered `0.05 mm` on `TYPE-C-31-M-12`'s `Z_mid = 9.05 mm`!) with literal **`0.00 mm²` overhang** — verified in 3D against a rugged `12.6 × 7.0 mm` braided USB-C cable overmold seating straight through the wall right up to `J2`'s proud metal lip (`X = +29.45 mm`, `+0.45 mm` proud of PCB edge, `0.35 mm` inside cavity wall -> full `6.28 mm` USB-C click-latch)!
   - **Dual-Mode `J3` (`PHD-2*4A`) & `J4` (ON/OFF) Vertical Plug Bays:** Roof inner face (`Z = 15.2 mm`) clears unmated `6.6 mm` `J3` by **`1.20 mm`** and `SH1` (`3.60 mm`) by **`4.20 mm`**, while dedicated filleted roof access bays (`10.4 × 6.2 mm` over `J3`, `6.2 × 4.2 mm` over `J4`) allow `11.4 mm` mated panel-breakout & remote-switch plugs to click straight down vertically with zero interference!
   - **Status LED Ports & IP2X Cooling:** Dedicated `Ø1.8 mm` roof viewing ports dead-on `D3` (Red `/FLT`) and `D4` (Green `PG`), plus **`442.8 mm²`** total IP2X open cooling area (`212.4` top + `28.8` 40° diamond side louvers + `201.6` lower intake; max slot `2.4 mm`).
   - **Zero-Insert Lid Closure:** **4× `#6-32 × 5/8"` Phillips #2 pan-head self-tapping screws** (`#23` close-fit `3.91 mm` drilled lid bores -> **`9.26 mm = 2.64× D`** bite into `base_tray`'s `Ø8.4 mm` corner pilasters).

---

## 5. US SAE Phillips-Only Hardware BOM (Zero Allen Keys, Zero Inserts)

| Qty | Role | Standard / MPN | Nihil Hardware ID | Torque / Tool |
|---:|---|---|---|---:|
| 6 | **4× Lid self-tap + 2× Airframe ear studs (1 shared SKU!)** | ASME B18.6.3 `#6-32 × 5/8"` pan-head Phillips #2, 18-8 SS | `scr-asme-b18-6-3-6-32x5-8-a2` | `0.55 N·m` lid / `Phillips #2` |
| 2 | Airframe mounting washers (under panel) | ANSI B18.22.1 `#6` narrow plain washer, 18-8 SS | `wsh-ansi-b18-22-1-narrow-6-a2` | — |
| 2 | Airframe mounting locknuts (under panel) | ASME B18.16.6 `#6-32` Nyloc locknut (`5/16"`), 18-8 SS | `nut-asme-b18-16-6-nylon-insert-locknut-6-32-a2` | `1.1 N·m` / `5/16"` nut driver |
| 4 | PCB corner retention (integral bosses) | ASME B18.6.3 `#2-56 × 1/4"` pan-head Phillips #1, 18-8 SS | Off-the-shelf (`McMaster 91772A077`) | `0.25 N·m` / `Phillips #1` |

---

## 6. Automated Verification Summary (`aircraft_usb_charger_enclosure_cad.json`)

| Check | Result | Measured Value |
|---|---|---|
| **3D B-Rep Interference** | **PASS** | `0` clashes across ALL `378` solid pairs (`28` total parts; Nihil `--clash`: `none among 28 parts`) |
| **3D Tool & Connector Sweep** | **PASS** | `0` hits (`12.6×7.0 mm` USB-C plug, `J3`/`J4` `11.4 mm` mated plugs, `Phillips #1/#2`, `5/16"` socket) |
| **IP2X Thermal Vent Area** | **PASS** | `442.8 mm²` total (`<= 2.4 mm` max slot; `D3`/`D4` `Ø1.8 mm` ports aligned) |
| **FDM Support-Free Overhang (`> 45°`)** | **PASS** | `base_tray (+Z) = 0.00 mm²`, `vented_lid (-Z) = 0.00 mm²` (100% watertight) |
| **Minimum Wall Thickness (`1,200` rays/part)** | **PASS** | `base_tray = 1.799 mm`, `vented_lid = 1.861 mm` (`0` thin samples / `2,400` rays!) |
| **`PA612-CF15` Shrinkage Fit (`0.6%`)** | **PASS** | `vented_lid / base_tray`: `1.00 mm` designed `> 0.366 mm` required |
| **Nihil Assembly Guide (`--check`)** | **PASS** | `15 steps, 27 paths cast, 0 problems, 0 forced paths` |
