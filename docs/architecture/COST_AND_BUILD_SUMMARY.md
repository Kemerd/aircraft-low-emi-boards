# Aircraft Low-EMI Electronics Suite — Complete Cost Rollup, US Imperial Hardware Standard & Build Summary

**Document ID:** `EMF-ARCH-COST-001`  
**Date:** 2026-12-08  
**Author:** Architecture, Datasheet & Avionics EMI Lead (`@researcher`)  
**Repository:** `Kemerd/aircraft-low-emi-boards`  
**Scope:** All **5 Avionics-Grade Low-EMI PCBs** + All **5 Slim Zero-CNC `PA612-CF15` 3D-Printed Enclosures**  
**Primary Citations:** [`CITATION.md`](CITATION.md) (`[C1]–[C26]`, `[G1]–[G4]`)

---

## 1. Executive Cost & Weight Rollup (`Qty 1` Single Prototype vs. `Qty 5` Builder Batch)

All USD figures below reflect **verified 2026 authorized distributor pricing** (JLCPCB bare PCB + SMT assembly & LCSC turnkey parts, DigiKey/Mouser hand-fit components, Fischer Elektronik / TME heatsink, Polymaker Fiberon `PA612-CF15` at `$34.99 / 0.5 kg = $0.070/g`, and McMaster-Carr / Aircraft Spruce US Imperial stainless hardware). **ZERO custom CNC metal brackets or milled plates are required anywhere in the entire 5-board suite (`#103`)!**

> *Note on JLCPCB `Qty 1` vs. `Qty 5`:* JLCPCB's minimum bare-PCB lot is **5 boards** (and minimum SMT assembly is **2–5 boards**). The **`Qty 1` column** reflects the true out-of-pocket cost to build **1 working unit** (absorbing the 5-pc PCB lot + shipping-free unit BOM + Qty-1 single-board thermal pad), whereas **`Qty 5 / Unit`** reflects the per-unit cost when splitting a 5-board batch with hangar mates or building a full multi-ship/dual-bus kit! *(Excludes inbound courier shipping/tariffs, typically `$18–$35` per supplier order.)*

| # | Board & Enclosure | Rating / Mission | Bare PCB + JLCPCB SMT + LCSC BOM (`Qty 1` / `Qty 5 ea`) | DigiKey / Mouser Hand-Fit Parts (`Qty 1` / `Qty 5 ea`) | `PA612-CF15` Print + US Imperial Hardware (`Qty 1` / `Qty 5 ea`) | **Total Unit Cost (`Qty 1` Out-of-Pocket)** | **Total Unit Cost (`Qty 5` Batch / ea)** | Est. Assembled Mass (PCB + Box) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| **1** | **10 A Compact 28 V → 14 V Converter** (`aircraft_28v_14v_sc`) | `10 A / 140 W` (`96.4%` eff, DO-160G Cat M) | `$112` / `$58` | `$60` / `$48` | `$11` / `$8` | **`~$183`** | **`~$114`** | `~145 g` (`0.32 lb`) |
| **2** | **40 A Bus 28 V → 14 V Converter** (`aircraft_40a_bus`) | `40 A / 560 W` (`95.0%` eff, fanless `SK 49 100 SA`!) | `$265` / `$148` | `$163` / `$119` *(incl. `SK 49` + thermal pad)* | `$24` / `$15` *(incl. `1/8"` Al bar + Formex)* | **`~$452`** | **`~$282`** | `~1,210 g` (`2.67 lb`) *(−190 g vs CNC!)* |
| **3** | **Tiny Ultra-Low-EMI QC USB-C Charger** (`aircraft_usb_charger`) | `14 V → 5–12 V / 3–5 A` IPX8 USB-C (`58×26 mm`) | `$48` / `$24` | `$28` / `$22` | `$5` / `$4` | **`~$81`** | **`~$50`** | `~32 g` (`0.07 lb`) |
| **4** | **6-Ch Universal 14/28 V Radio/GPS/ADS-B RF Firewall** (`aircraft_radio_filter`) | `2× 10 A COM + 4× 8 A GPS/NAV/ADS-B`, 100% passive | `$108` / `$56` | `$96` / `$79` | `$13` / `$9` | **`~$217`** | **`~$144`** | `~255 g` (`0.56 lb`) |
| **5** | **Anti-EMF Bidirectional PWM Power Amp** (`pwm_amp_anti_emf`) | `24 V / 5 A` isolated H-bridge (`#6-32` studs) | `$78` / `$39` | `$24` / `$19` | `$10` / `$7` | **`~$112`** | **`~$65`** | `~165 g` (`0.36 lb`) |

---

## 2. Unified US Imperial Hardware & Bolted Power-Stud Standard (`#98` / `#99` / `#103` / `#108`)

Per owner directive, the entire 5-board suite standardizes on **US Imperial `#4-40`, `#6-32`, `#8-32`, and `#10-32`** hardware — zero metric specialty fasteners, zero heat-set brass inserts, zero custom CNC brackets, and **zero arbor presses**! Only **two common US shop tools** are required to assemble and wire all five boards: a **Phillips #2 screwdriver** (plus `3/32"` or `7/64"` hex key if using SHCS) and a **`5/16"` / `11/32"` / `3/8"` nut driver**.

### 2.1 Verified Solder-In US Imperial PCB Bolted Ring-Terminal Power Studs (Keystone Catalog M70 `[C23]`)

Würth Elektronik REDCUBE terminals are metric-only (`M3/M4/M5`). After verifying primary datasheets across Keystone Electronics (`M70 pp. 74–78`) and PennEngineering PEM Type `KFH` (`catalog.pemnet.com`), **Keystone heavy-duty snap-in brass matte-tin vertical screw terminals** win decisively over PEM `KFH` broaching studs (`CDA-510` phosphor bronze is only `15% IACS`, requires a `400 lb` arbor press, and strips FR-4 at `11–17 in-lbs`):

| Board | Power Terminal Role | Primary Verified MPN (In Stock!) | Lockwasher / Captive Alt. | Thread & Screw | Current Rating (vs. Max Load) | Official Keystone M70 PCB Footprint | Body & Height (`mm`) | Aviation Ring Lug (`SAE AS7928`) & Min Pitch | Live Stock & Qty 1 USD |
|---|---|---|---|---|---|---|---|---|---|
| **`pwm_amp_anti_emf`** *(Built!)* | `J4/J5` (`24V±`), `J1/J3` (`OUT1/2`) | **Keystone `8191`** (`LCSC C238175`) | `7701` (captive) / `7701-SEMS` (lockwasher) | **`#6-32 × 1/4"`** brass binding | **`15 A`** (`3.0×` vs `5 A`) | **4-pin:** `5.00 × 7.00 mm`, `4× Ø1.85 mm` (`0.073"`) | `7.87 × 7.87 × 11.18 H` (`1.52 mm` leg) | `#6` PIDG (`14–22 AWG`, `W ≤ 7.9 mm`), pitch `≥ 12.0 mm` | **52,873** DigiKey & LCSC `C238175` — **`$0.61`** |
| **`aircraft_radio_filter`** *(25× studs)* | `J1..J12` (`CH1..CH6 ±`) + `J_RF_GND` | **Keystone `8191`** (`LCSC C238175`) | `7701` / `7701-SEMS` (`$1.37` Mouser) | **`#6-32 × 1/4"`** brass binding | **`15 A`** (`1.50×` COM 10 A / `1.88×` NAV 8 A) | **4-pin:** `5.00 × 7.00 mm`, `4× Ø1.85 mm` | `7.87 × 7.87 × 11.18 H` (`1.52 mm` leg) | `#6` PIDG (`14–22 AWG`, `W ≤ 7.9 mm`), pitch `≥ 12.0 mm` | **52,873** DigiKey & LCSC `C238175` — **`$0.61`** |
| **`aircraft_28v_14v_sc`** *(Rev B Imperial)* | `J1/J2` (`28V±`), `J3/J4` (`14V±`) | **Keystone `8199`** *(captivated)* | `8197` (unassem) / `8199-SEMS` (lockwasher); alt `#10-32`: `8196` | **`#6-32 × 1/4"`** heavy 6-leg brass | **`30 A`** (`3.0×` 14V 10 A / `5.8×` 28V 5.2 A!) | **6-pin:** `10.00 × 7.00 mm` (mid @ `5.00`), `6× Ø1.93 mm` (`0.076"`) | `10.00 × 7.87 × 12.88 H` (`11.68` SEMS) | `#6` PIDG (`12–16 AWG`, `W ≤ 9.4 mm`), pitch `≥ 15.0 mm` (fits existing `24.0 mm` pitch!) | **92,237** DigiKey / Mouser — **`$1.04`** |
| **`aircraft_40a_bus`** *(Rev B Imperial)* | `J1/J2` (`28V±` 1× ea) & `J3A/B, J4A/B` (`14V±` **2× parallel ea!**) | **Keystone `8196`** (`#10-32`, `0.045"` heavy brass!) | `7787` (no screw; pair w/ `#10-32 × 3/8"` SS SEMS!) | **`#10-32 × 3/8"`** stainless screw | **IN: `30 A`** (`1.46×` vs `20.6 A`)<br>**OUT: `60 A`** (`2× 30 A`, `1.50×` vs `40 A`!) | **6-pin:** `10.41 × 10.80 mm` (mid @ `5.21`), `6× Ø2.57 mm` (`0.101"`) | `11.94 × 11.51 × 17.02 H` (`12.70` turret top) | `#10` PIDG (`10–12 AWG` dual 20 A feeders `W ≤ 10.2 mm`, or `6–8 AWG` + `1/16"` Cu bridge bar!), pitch `≥ 15.0 mm` | **22,986** DigiKey / Mouser — **`$1.33`** |
| *(Rev A Built Note)* | *Existing routed `aircraft_28v_14v_sc` & `aircraft_40a_bus` PCBs* | *Rev A uses Würth `74651174R` (`M4`, 50 A) & `74650195` (`M5`, 85 A)* | — | *`M4` / `M5`* | *`50 A` / `85 A`* | *`74651174` / `74650195` THR* | *`16.5` / `9.5 H`* | *Built Rev A boards already work with `#4-40` PCB mounting screws in their `3.2 mm` holes!* | *DigiKey/Mouser `$3.50–$4.80`* |

*(Note: Keystone `1209` `#8-32` was evaluated and rejected — only `15 A` rated with awkward `5.3 mm` slot mount and low stock; Keystone `1283` `#10-32` is non-stock `500 pcs` MOQ. Standardizing on `8191`, `8199`, and `8196` gives 100% massive stock and zero tooling!)*

### 2.2 Enclosure Material (`PA612-CF15`) & Zero-Insert / Zero-Standoff Fastener Standard (`#99`/`#103`/`#108`)

- **Universal Enclosure Filament (All 5 Enclosures):** **Polymaker Fiberon `PA612-CF15`** (`polymaker-fiberon-pa612-cf15` `[C24]`):
  - **Density:** **`1.03 g/cm³`** (`-14%` lighter than PC-FR `1.20 g/cm³`!).
  - **Thermal Strength:** HDT **`175 °C` @ 0.45 MPa / `114 °C` @ 1.8 MPa**, Vicat `206.2 °C`, `T_m = 210 °C` — handles the 40 A `SK 49 100 SA` heatsink (`91.7 °C` max) with `+22 to +83 °C` structural margin!
  - **Stiffness:** `5,137 MPa` XY / `2,786 MPa` Z flexural modulus (annealed `100 °C / 16 h`), allowing crisp, ultralight **`1.8–2.0 mm` shroud walls** (`#107`).
  - **Electrical Safety:** ANSI ESD S11.11 surface resistivity **`> 10¹² Ω`** (high-ohm insulator / static-dissipative — prevents composite-airframe static buildup while needing only normal compact `1.0–1.5 mm` mechanical edge clearance; retain `>15 kV` Formex GK-17 + `>5,000 VAC` thermal pad over bare aluminum `SK 49` on Board #2!).
  - **Cost:** **`$34.99` per `0.5 kg` spool (`$0.070/g`)** — one `0.5 kg` spool prints **ALL FIVE enclosures with filament left over!**
- **Enclosure Fastening Simplification (`#99` + `#108`):**
  - **Lid Attachment (All Boxes):** **4× `#6-32 × 3/8"` (or `1/2"`) Type F / Plastite thread-forming self-tapping pan-head screws** driven directly into printed `#32` (`2.98 mm`) pilot bores in `PA612-CF15` — **ZERO brass heat-set inserts!**
  - **PCB Mounting — Boards #1, #3, #4, #5 (Composite Airframe):** **Integral printed `PA612-CF15` PCB standoff bosses** + **`#4-40` (on existing `3.2 mm` holes of 10 A) or `#6-32` (on `3.7 mm` holes of PWM & Radio Filter) self-tapping screws** — **ZERO loose metal hex standoffs!** Preserve 100% EMI `CHASSIS_RF` bonding via **1× dedicated metal `#6-32` (or `#8-32`) RF ground-strap bolt/nut or `J_RF_GND` stud** landing on one `CHASSIS_RF` corner pad (all corner pads are stitched together on-PCB).
  - **PCB Mounting — Board #2 (40 A Heatsink Box):** **Integral `4.76–5.00 mm` `PA612-CF15` spacer sleeves** molded into the lower collar + **6× `#4-40 × 1/2"` stainless SHCS + internal-tooth lockwashers** threading straight through `H1..H6` (`3.2 mm` free-fit `#4-40`!) into tapped `#4-40` holes in the `SK 49 100 SA` baseplate (`< 2 mΩ` RF bond + thermal clamping, **ZERO loose metal standoffs, ZERO CNC brackets!**).
  - **Airframe Bulkhead Mounting:** **4× `#8-32` or `#10-32` stainless pan/SHCS + large fender washers + Nyloc nuts** (through composite bulkhead or avionics tray).

---

## 3. Itemized Per-Board Cost Breakdowns (`Qty 1` & `Qty 5`)

### Board #1: 10 A Compact 28 V → 14 V Converter (`aircraft_28v_14v_sc` — `118 × 56 mm`, 6L 2 oz ENIG)
- **JLCPCB Bare PCB + SMT + LCSC Passives/Semis:**
  - 6-layer `118 × 56 mm` `2/1/1/1/1/2` oz ENIG FR-4 Tg170 (`5-pc min lot`): `$52` (`Qty 1` absorbs 5-pc lot) / **`$10.40/ea`** (`Qty 5`).
  - JLCPCB SMT setup + extended-part fees + LCSC in-stock SMT BOM (`LT4363HMS-2`, `IPB020N10N5LF`, `BSC040N10NS5`, `4× BSC027N06LS5`, `TPS259827ONRGER`, `5.0SMDJ33CA`, `SMDJ17A`, `12× GRM32` flying caps, `4× EEH-ZA`, `NFM31`, 4-decade Y-caps, shunts, LEDs): `$60` (`Qty 1` w/ setup amort.) / **`$47.60/ea`** (`Qty 5`).
- **DigiKey / Mouser Hand-Fit Parts:**
  - `1× LTC7820IUFD#PBF` (`$15.88`), `2× PLT10HH401100PNL` (`$9.58`), `2× PLT10HH101150PNL` (`$21.64`), `1× XAL7070-682MEC` (`$3.06`), `1× XAL1010-102MED` (`$5.11`), `1× Laird BMI-S-206-F + BMI-S-206-C` (`$3.81 + $1.83 = $5.64`), `4× Keystone 8199` (`$4.16`; or Rev A `4× 74651174R` `~$14`) → **`$60` (`Qty 1` w/ `8199`, `+$10` if Rev A M4 REDCUBE)** / **`$48/ea`** (`Qty 5` volume breaks).
- **`PA612-CF15` Enclosure (`~48 g` = `$3.36`) + US Imperial Hardware (`4× #6-32` lid, `4× #4-40` PCB, `1× #6-32` RF strap lug, `4× #8-32` mount):** `$11` (`Qty 1` retail packs) / **`$8/ea`** (`Qty 5`).
- **Total Board #1:** **`~$183` (`Qty 1`)** | **`~$114/ea` (`Qty 5`)**.

### Board #2: 40 A / 560 W Bus Converter (`aircraft_40a_bus` — `212 × 86 mm`, 6L `[2,2,2,2,2,2]` oz ENIG + Standalone `SK 49 100 SA`)
- **JLCPCB Bare PCB + SMT + LCSC Passives/Semis:**
  - 6-layer `212 × 86 mm` ALL-2 oz heavy-copper ENIG FR-4 Tg170 (`5-pc min lot`): `$145` (`Qty 1` lot) / **`$29.00/ea`** (`Qty 5`).
  - JLCPCB SMT + LCSC BOM (`LT4363IMS-2`, `LM5069MM-2`, `5× IPB020N10N5LF`, `2× BSC040N10NS5`, `8× BSC027N06LS5`, `2× 5.0SMDJ33CA`, `2× SMDJ17A`, `48× 1210` MLCCs, `8× EEH-ZA`, `8× NFM31HK223R1H3L` `C2650928`, `3× NFM31HK103R2A3L`, 5-decade Y-caps, shunts): `$120` (`Qty 1`) / **`$119.00/ea`** (`Qty 5`).
- **DigiKey / Mouser / TME Hand-Fit Parts & Standalone Heatsink:**
  - `1× LTC7820IUFD#PBF` (`$15.88`), `3× Vishay ICMS2321ABEH700N10` (`$16.14`), `6× Murata PLT10HH101150PNL` (`$64.92` Qty 1 / `$44` @ Qty 30), `3× Coilcraft XAL1010-102MED` (`$15.33`), `1× Laird BMI-S-207-F + BMI-S-207-C` (`$5.54 + $5.39 = $10.93`), `6× Keystone 8196` `#10-32` (`$7.98`; or Rev A `4× 74650195` `~$18`), **`1× Fischer Elektronik SK 49 100 SA`** (`$22` TME/DigiKey), **Dielectric Thermal Pad (`2.0 mm`)**: **`T-Global TG-A6200-100-100-2.0`** (`$19.94` DigiKey for `Qty 1`!) OR **`Henkel GP5000S35-0.080-02-0816`** (`$118.59` Mouser `8"×16"` sheet ÷ 10 pads = **`$11.86/board`** at `Qty 5–10`!) → **`$163` (`Qty 1`)** / **`$119/ea` (`Qty 5`)**.
- **Zero-CNC Mechanical & `PA612-CF15` Enclosure (`#103`/`#107`/`#108`):**
  - `PA612-CF15` lean shroud + integral air-gap feet & PCB spacer sleeves (`~82 g` = **`$5.74`** — replaces `$40–$80` CNC aluminum Z-brackets!).
  - Plain saw-cut **`1/8" × 2.5" × 4.75"` 6061-T6 Al flat bar** (`~$3.50` McMaster, 4 drill holes, ZERO CNC!).
  - `Formex GK-17` dielectric insulator strips (`$10.64` full `24"×48"` sheet / `$0.50` allocated per board) + US Imperial SS screws (`6× #4-40` PCB clamp + star washers, `4× #6-32` lid, `4× #6-32` spreader/collar, `1× #8-32` RF strap bolt, `4× #10-32` mount) → **`$24` (`Qty 1`)** / **`$15/ea` (`Qty 5`)**.
- **Total Board #2:** **`~$452` (`Qty 1`)** | **`~$282/ea` (`Qty 5`)** *(down from `>$550` with CNC brackets & uncut 8"×16" pad!).*

### Board #3: Tiny Ultra-Low-EMI QC USB-C Charger (`aircraft_usb_charger` — `58 × 26 mm`, 4L `[2,1,1,2]` oz ENIG)
- **JLCPCB Bare PCB + SMT + LCSC BOM:** 4L `58 × 26 mm` ENIG (`$14` 5-pc lot / `$2.80/ea`) + SMT + LCSC passives/prot (`TPS26630RGER` `$5.13`, `BSC028N06LS3`, `ACM70V-701`, TVS, 4-decade Y-caps, LEDs, `M22759/16` flying leads): `$48` (`Qty 1`) / **`$24/ea`** (`Qty 5`).
- **DigiKey / Mouser Hand-Fit Parts:** `1× LT8640SIV#PBF` (`$16.94` DigiKey / `$11.95` `-2` Mouser), `1× Amphenol 124019772112A` IPX8 USB-C (`$2.35`), `2× Coilcraft XAL4020-222MEC` (`~$3.80`), `1× Laird BMI-S-202-F + BMI-S-202-C` (`$1.02 + $0.68 = $1.70`), `ACM2012H-900` + beads (`~$3`) → **`$28` (`Qty 1`)** / **`$22/ea`** (`Qty 5`).
- **`PA612-CF15` Compact Sleeve (`~14 g` = `$0.98`) + 2× `#4-40` / `#6-32` screws:** `$5` (`Qty 1`) / **`$4/ea`** (`Qty 5`).
- **Total Board #3:** **`~$81` (`Qty 1`)** | **`~$50/ea` (`Qty 5`)**.

### Board #4: 6-Ch Universal 14/28 V Radio, GPS & ADS-B RF Firewall (`aircraft_radio_filter` — `120 × 168 mm`, 4L `[2,1,1,2]` oz ENIG)
- **JLCPCB Bare PCB + SMT + LCSC BOM:** 4L `120 × 168 mm` 2 oz ENIG (`$38` 5-pc lot / `$7.60/ea`) + SMT + LCSC turnkey BOM (`6× 5.0SMDJ33CA`, `16× NFM31HK103R2A3L`, `8× EEH-ZA1K330P`, `8× 0.47 Ω 2512`, `28× 4.7 µF 100V`, `120×` 5-decade C0G/X7R Y-caps, **`25× Keystone 8191` `C238175` `@ $0.61 = $15.25`** — saves `~$65` vs 25× metric REDCUBEs!): `$108` (`Qty 1`) / **`$56/ea`** (`Qty 5`).
- **DigiKey / Mouser Hand-Fit Magnetics:** `4× Murata PLT10HH101150PNL` (`$43.28` Qty 1 / `$34` Qty 20), `8× Murata PLT10HH401100PNL` (`$38.32` Qty 1 / `$31` Qty 40), `2× Coilcraft XAL1010-102MED` (`$10.22`), `4× Coilcraft XAL7070-222MEC` (`$12.24`, or LCSC `C3911470`) → **`$96` (`Qty 1`, w/ `XAL7070` on LCSC)** / **`$79/ea`** (`Qty 5`).
- **`PA612-CF15` Slim Box w/ Embossed `CH1..CH6` Lid (`~78 g` = `$5.46`) + US `#6-32` Hardware (single screw size for lid + PCB + RF strap!):** `$13` (`Qty 1`) / **`$9/ea`** (`Qty 5`).
- **Total Board #4:** **`~$217` (`Qty 1`)** | **`~$144/ea` (`Qty 5`)**.

### Board #5: Anti-EMF Bidirectional PWM Power Amp (`pwm_amp_anti_emf` — `140 × 64 mm`, 4L 2 oz ENIG)
- **JLCPCB Bare PCB + SMT + LCSC BOM:** 4L `140 × 64 mm` 2 oz ENIG (`$26` 5-pc lot / `$5.20/ea`) + SMT + LCSC BOM (`5.0SMDJ30CA`, `SMBJ30A/CA`, `LTV-827S`, `2× SQD50P08-25L`, `2× BSC040N10NS5`, `EEH-ZA1K330P`, `2× ACM90V-701` `$3.26`, `NFM31KC`, `4× Keystone 8191` `C238175` `$2.44`, `Wurth 691137710002`, 5-decade Y-caps): `$78` (`Qty 1`) / **`$39/ea`** (`Qty 5`).
- **DigiKey / Mouser Hand-Fit Parts:** `1× PLT10HH9016R0PNL` (`$4.79`), `1× XAL6060-103MEC` (`~$2.90`), `2× XAL5030-472MEC` (`$5.14`), `1× Laird BMI-S-230-F + BMI-S-230-C` (`$2.86 + $1.51 = $4.37`), `1× Pololu-4682` (`~$5.95`) → **`$24` (`Qty 1`)** / **`$19/ea`** (`Qty 5`).
- **`PA612-CF15` Slim Box (`~54 g` = `$3.78`) + US `#6-32` Hardware (`4×` lid + `4×` PCB + `1×` RF lug):** `$10` (`Qty 1`) / **`$7/ea`** (`Qty 5`).
- **Total Board #5:** **`~$112` (`Qty 1`)** | **`~$65/ea` (`Qty 5`)**.

---

## 4. Quick Build Guide & Documentation Index

| Board | Architecture & BOM Docs | CAD Enclosure & Step-by-Step Build Guide |
|---|---|---|
| **1. 10 A Compact Converter** | [`ARCHITECTURE.md`](ARCHITECTURE.md) · [`BOM_SPEC.json`](BOM_SPEC.json) · [`EMI_BUDGET_DO160G.md`](EMI_BUDGET_DO160G.md) | [`docs/cad/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad/BUILD_GUIDE.md`](../cad/BUILD_GUIDE.md) |
| **2. 40 A Bus Converter** | [`ARCHITECTURE_40A_BUS.md`](ARCHITECTURE_40A_BUS.md) · [`BOM_40A_BUS.json`](BOM_40A_BUS.json) · [`MAX_AMP_HEADROOM_40A.md`](MAX_AMP_HEADROOM_40A.md) | [`docs/cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad_40a/BUILD_GUIDE.md`](../cad_40a/BUILD_GUIDE.md) |
| **3. Tiny QC USB-C Charger** | [`docs/usb_charger/USB_CHARGER_DESIGN.md`](../usb_charger/USB_CHARGER_DESIGN.md) · [`docs/usb_charger/USB_CHARGER_BOM.json`](../usb_charger/USB_CHARGER_BOM.json) | `cad/aircraft_usb_charger_enclosure/` *(slim `PA612-CF15` shell)* |
| **4. 6-Ch Radio RF Firewall** | [`docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md`](../radio_filter/ARCHITECTURE_RADIO_FILTER.md) · [`docs/radio_filter/BOM_RADIO_FILTER.json`](../radio_filter/BOM_RADIO_FILTER.json) | `cad/aircraft_radio_filter_enclosure/` *(embossed `CH1..CH6` `PA612-CF15` box)* |
| **5. Anti-EMF PWM Amp** | [`pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py`](../../pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py) | `cad/pwm_amp_anti_emf_enclosure/` *(slim `PA612-CF15` box)* |
