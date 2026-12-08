# Aircraft Low-EMI Electronics Suite — Production COGS Rollup, Zero-Choke-Compromise Sourcing & US Imperial Hardware Standard

**Document ID:** `EMF-ARCH-COST-001`  
**Date:** 2026-12-08  
**Author:** Architecture, Datasheet & Avionics EMI Lead (`@researcher`)  
**Repository:** `Kemerd/aircraft-low-emi-boards`  
**Scope:** All **5 Avionics-Grade Low-EMI PCBs** + All **5 Slim Zero-Custom-Metal `PA612-CF15` 3D-Printed Enclosures**  
**Primary Citations:** [`CITATION.md`](CITATION.md) (`[C1]–[C28]`, `[G1]–[G4]`)

---

## 1. Per-Unit Production COGS & Flight-Ready Weight Rollup (`Qty 5` / `Qty 25` / `Qty 100` Batch Tiers)

Per owner directive (`#138`), **100% of all full-spec Murata `PLT10HH`, Vishay `ICMS2321`, and Coilcraft `XAL` EMI magnetics remain completely UNTOUCHED** — zero compromise on DO-160G Category M VHF/NAV/GPS/ADS-B/Wi-Fi filtering! All cost reductions below come strictly from **equivalent LCSC/JLCPCB Basic & Extended passives/TVS/MOSFETs, direct/reel supplier arbitrage (Coilcraft Direct, Mouser reels, LCSC ICs), Lead-Free HASL on non-QFN boards, `#133` captive male `#10-32` brass studs, and the `#134` `$6–$9` Amazon/AliExpress commodity aluminum heatsink (`$0` custom metal, `$0` CNC, zero hex/Allen keys!)**:

| # | Board & Zero-Custom-Metal `PA612-CF15` Enclosure | Rating / Mission | Bare PCB + JLCPCB Turnkey SMT & LCSC BOM (`5` / `25` / `100` ea) | Full-Spec Magnetics, Shield & Reel ICs (`5` / `25` / `100` ea) | `PA612-CF15` Box + Commodity Thermal + SAE HW (`5` / `25` / `100` ea) | **Unit COGS `Qty 5`** | **Unit COGS `Qty 25`** | **Unit COGS `Qty 100`** | Flight-Ready Mass (PCB + Box) |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| **1** | **10 A Compact 28 V → 14 V Converter** (`aircraft_28v_14v_sc`) | `10 A / 140 W` (`96.4%` eff, DO-160G Cat M) | `$46` / `$31` / `$24` | `$56` / `$47` / `$41` *(full `PLT10HH` + `XAL`!)* | `$7` / `$5` / `$5` | **`~$109`** | **`~$83`** | **`~$70`** | **`196.5 g`** (`6.93 oz`)* |
| **2** | **40 A Bus 28 V → 14 V Converter** (`aircraft_40a_bus`) | `40 A / 560 W` (`95.0%` eff, `$7` `120×69×36` heatsink!) | `$118` / `$84` / `$66` | `$107` / `$91` / `$80` *(full `ICMS2321` + `PLT10HH` + `XAL`!)* | `$24` / `$21` / `$18` *(`$36/$31/$27` w/ `250×100×25` 0 m/s fanless!)* | **`~$249`** *(`$261` 0 m/s)* | **`~$196`** *(`$206` 0 m/s)* | **`~$164`** *(`$172` 0 m/s)* | **`~960 g`** (`2.12 lb`)* |
| **3** | **Tiny Ultra-Low-EMI QC USB-C Charger** (`aircraft_usb_charger`) | `14 V → 5–12 V / 3–5 A` IPX8 USB-C (`58×26 mm`) | `$39` / `$30` / `$25` *(45/47 LCSC turnkey!)* | `$2` / `$2` / `$1` *(shield can + wire ONLY!)* | `$2` / `$2` / `$2` | **`~$44`** | **`~$34`** | **`~$28`** | **`41.3 g`** (`1.46 oz`)* |
| **4** | **6-Ch Universal 14/28 V Radio/GPS/ADS-B RF Firewall** (`aircraft_radio_filter`) | `2× 10 A COM + 4× 8 A GPS/NAV/ADS-B`, 100% passive | `$42` / `$29` / `$22` *(HASL + 25× `8191` LCSC!)* | `$87` / `$74` / `$63` *(full `12× PLT10HH` + `6× XAL`!)* | `$8` / `$7` / `$6` | **`~$137`** | **`~$110`** | **`~$90`** | `~255 g` (`9.0 oz`) |
| **5** | **Anti-EMF Bidirectional PWM Power Amp** (`pwm_amp_anti_emf`) | `24 V / 5 A` isolated H-bridge + `4×` PTCs (`#137`) | `$35` / `$25` / `$20` *(HASL + 4× `8191` LCSC!)* | `$20` / `$16` / `$14` *(full `PLT10HH` + `XAL`!)* | `$6` / `$5` / `$4` | **`~$60`** | **`~$46`** | **`~$37`** | `~165 g` (`5.8 oz`) |

*\*Exact verified CAD masses (`8de86c0` / `081e6b7`): Board #1 = `63.0 g` `PA612-CF15` + `38.7 g` Phillips/hex SAE HW + `94.8 g` PCBA = **`196.5 g`**; Board #3 = `16.8 g` `PA612-CF15` + `14.9 g` SAE HW + `9.6 g` PCBA = **`41.3 g`**; Board #2 drops from `1,658.2 g` (`SK 49` baseline) to **`~960 g` (`2.12 lb`)** with `#134` `120 × 69 × 36 mm` (`297 g`) commodity extrusion, or `~1,330 g` with `250 × 100 × 25 mm` (`556 g`) 0 m/s dead-still fanless extrusion.*

> **Footnote — Single-Unit Prototype Out-of-Pocket Lot Cost (Non-Commercial One-Off):**
> Because JLCPCB's minimum bare-PCB lot is **5 boards** (and minimum SMT assembly is 2–5 boards), building a single standalone prototype (`Qty 1`) absorbs the 4 spare bare PCBs + cut-tape distributor minimums (adding roughly `+$50–$65` on Boards #1/#4/#5, `+$20–$28` on Board #3, and `+$110–$130` on Board #2). Inbound freight/duties (`~$20–$40`/vendor) and assembly/QA labor are excluded from raw BOM COGS above.

---

## 2. Verified Zero-Compromise Cost-Down & Supplier Arbitrage Playbook (`#127` / `#133` / `#134` / `#138`)

Every single saving below preserves **100% identical electrical, EMI, and thermal specifications** — keeping **every Murata `PLT10HH`, Vishay `ICMS2321`, and Coilcraft `XAL` choke completely untouched**:

| Category & Target Parts | Retail / Baseline Price | Zero-Compromise Optimized Sourcing / Equivalent | Savings / Board | Engineering Verification (Zero Spec Loss!) |
|---|---|---|---|---|
| **1210 10 µF 50 V X7R Flying & Output Caps** (`48×` on 40 A, `16×` on 10 A) | DigiKey Murata `GRM32ER71H106KA12L` (`$0.52` ea) | **LCSC Samsung `CL32B106KBJNNNE`** (`$0.26` Qty 1 → **`$0.12–$0.15`** @ 100–1k pcs) | **`−$14..$18`** (40 A)<br>**`−$5..$6`** (10 A) | Identical `1210`, `10 µF`, `50 V`, **true `X7R` (`−55..+125 °C`)** *(strictly reject `X5R` `85 °C` `C13585` for `+70 °C` avionics!)*. |
| **1210 4.7 µF 100 V X7R Bus Caps** (`20×` on 40 A, `28×` on Radio Filter) | DigiKey TDK `CGA6P3X7S2A475K200AE` (`$0.80–$1.10` ea) | **LCSC Murata `GRM32ER72A475KE14L` (`C162515` `$0.22`)** or **Samsung `CL32B475KCJNNNE` (`$0.21`)** | **`−$11..$17`** (40 A & Radio) | Identical `1210`, `4.7 µF`, `100 V`, `X7R` (`−55..+125 °C`, `3.47×` derating @ 28.8 V!). |
| **TVS Diodes, Hybrid Polymer Caps & JLCPCB Basic Passives** (All 5 boards) | DigiKey Littelfuse TVS (`$1.60`), Panasonic `EEH-ZA` (`$1.80`), Extended `0603/1206` resistors (`$3` feeder fee ea) | **LCSC:** `5.0SMDJ33CA` (`$0.20–$0.33`), `SMDJ17A` (`C310108` `$0.18–$0.26`), `EEHZA1K330P` (`C128469` `$0.58/$0.43`), `EEHZA1H101P` (`C109086` `$0.62/$0.45`), **JLCPCB Basic** `SS34` (`C8678` `$0.02`), `1N5819WS` (`C191023` `$0.02`), `MMBT5551` (`C2145`), UNI-ROYAL Basic resistors (`$0` feeder fees!) | **`−$12..$22`** (Boards #1, #2, #4) | Identical ratings (`5 kW` SMC TVS, Panasonic 10,000 h @ `105 °C` hybrid caps, AEC-Q200/Basic diodes); eliminates `$30–$45`/batch in JLCPCB extended-part feeder fees! |
| **MOSFET Reel Consolidation (100% Linear-FET SOA!)** (`Boards #1, #2`) | DigiKey Qty-1 `IPB020N10N5LF` (`$11.43`), `BSC027N06LS5` (`$1.83`) | **Consolidate ALL `5×` 40 A eFuse FETs (`Q11/Q12` + `Q14..Q16`) onto `IPB020N10N5LFATMA1` Linear FETs** — hitting Mouser **`$4.47` @ 10+ pcs (`$22.35/bd` @ Qty 5) / `$4.10` @ 100+ pcs (`$20.50/bd` @ Qty 25)** *(DigiKey `$4.56/$4.19`, thousands in stock!)*! Buy `BSC027N06LS5` at 100-pc reel (`$0.78–$0.87`, or LCSC `PSMN2R6-60YS` / `AONS66614` `$0.65`)! | **`−$34..$38`** (40 A vs Qty-1)<br>**`−$4`** (10 A) | **ZERO SOA COMPROMISE!** Standard trench `IPB020N08N5` is explicitly rejected on `Q14..Q16` due to Spirito hot-spot instability during `LM5069` `10.35 ms` linear short-circuit (`C34 = 220 nF`); consolidating all 5× onto `IPB020N10N5LF` hits the 25/100-pc Mouser break immediately AND cuts one BOM feeder! |
| **Coilcraft Direct & Mouser Full Reels (IDENTICAL Premium Chokes!)** | DigiKey/LCSC markup: `XAL1010` `$5.96`, `XAL7070` `$6.02` LCSC, `PLT10HH101` `$10.82` | **Order `XAL1010-102MED` (`$1.46–$2.80`) & `XAL7070-222MEC/682MEC` (`$0.87–$1.90`) DIRECT from `coilcraft.com`** + **Mouser 125/250-pc full reels** on `PLT10HH101150PNL` (`$7.12 / $6.49`) & `PLT10HH401100PNL` (`$3.15`)! | **`−$16..$28`** (40 A & Radio)<br>**`−$8..$12`** (10 A) | **EXACT SAME Murata & Coilcraft MPNs!** Eliminates `2×–4×` DigiKey Marketplace / LCSC middleman markups! |
| **IC Supplier Arbitrage (Pin-for-Pin Identical ADI/TI Silicon!)** | DigiKey Qty-1 `LT4363HMS-2` (`$12.88`), `LT8640SIV#PBF` (`$16.94`), `LTC7820` (`$15.88`) | **`LT4363IMS-2#TRPBF` on LCSC** (`$6.33`, 3,040 in stock!), **`LT8640SEV#PBF` on DigiKey** (`$12.28` @ 10 / `$10.58` @ 100, 15k+ in stock — or `LT8640SIV#PBF` for 100% factory `-40 °C` cold-test; **NEVER** pin-incompatible `LT8640S-2`!), **`LTC7820EUFD#TRPBF`** 25/100 reel (`$11.74 / $10.86`)! | **`−$5..$11`** (Boards #1, #2, #3) | **100% pin-for-pin identical ADI silicon** (`LT8640SEV` & `LT8640SIV` share identical Silent Switcher 2 internal-cap die & `LQFN-24` pinout, `-40..+125 °C`; `LT8640S-2` rejected — drops internal caps & changes pinout!). |
| **40 A Power Studs (`#133`) & Commodity Heatsink (`#127`/`#134`)** | `4×` REDCUBE M5 (`$18`) + Fischer `SK 49` (`$41`) + Al bar (`$3`) + `GP5000S35` (`$12`) = `$74` | **`4×` Male `#10-32 × 3/4"` C36000 brass hex bolts + bronze Belleville + brass jam nuts (`$3`)** + **Amazon/AliExpress `"120x69x36 aluminum heatsink"` (`$6–$9` bulk, `297 g`) + `$2–$3` `1.5 mm` `6 W/m·K` pad** = **`$12–$15`**! | **`−$58`** (40 A!)<br>*(plus **`−698 g`**!)* | **`>120 A` male `#10-32` stud pointing UP** (Belleville prevents FR-4 creep!); `120×69×36 mm` sits dead-center in `128×62 mm` THT-free core (**ZERO custom metal, ZERO Formex!** — `79–82 °C` @ 40 A / 70 °C w/ `≥1 m/s` bay air, 40 A fanless `≤45 °C`, `30–32 A` dead-still `+70 °C`; use `250×100×25 mm` `$18` + `$5` `5.5 mm` pad if `0.0 m/s` stagnant `+70 °C` 40 A!). |
| **Lead-Free HASL Surface Finish (`Boards #4, #5`)** | ENIG on all 5 boards | **Lead-Free HASL** on `aircraft_radio_filter` & `pwm_amp_anti_emf` *(keep ENIG on QFN Boards `#1, #2, #3`!)* | **`−$2..$4/board`** (`−$18/lot`) | Neither Board #4 nor Board #5 uses fine-pitch QFN/BGA packages — identical RF & soldering reliability at lower PCB cost. |

---

## 3. Unified US Imperial Hardware, Male `#10-32` Studs & Zero-Allen-Key Standard (`#98` / `#103` / `#108` / `#129` / `#133`)

**ZERO hex/Allen keys, ZERO brass heat-set inserts, ZERO loose metal PCB standoffs, and ZERO custom metal parts** across all 5 boards — assemble and wire EVERY unit with just a **Phillips #1/#2 screwdriver** and a **`5/16"` / `11/32"` / `3/8"` SAE nut driver**:

| Board | Power Terminal Standard (`RED-01` Bolted Ring Lugs) | PCB & Enclosure Fasteners (`PA612-CF15`, `#129` Zero Allen Keys!) |
|---|---|---|
| **Board #1 (`aircraft_28v_14v_sc`, 10 A)** | **Rev B Imperial:** `4×` **Keystone `8199`** (`#6-32 × 1/4"`, **30 A** = 3.0×, 6-pin `10.00×7.00 mm`, `6× Ø1.93 mm`, 92k DigiKey `$1.04/$0.55`; alt `8199-SEMS` lockwasher). *(Rev A built: `74651174R` M4.)* | Integral `PA612-CF15` bosses + `4× #4-40×3/8"` **Phillips pan-head** (fits built `3.2 mm` `H1..H4`!) + `#4` copper RF lug; `4× #6-32×1"` Phillips self-tap lid; `4× #8-32×3/4"` hex bolts + Nylocs (`8de86c0`). |
| **Board #2 (`aircraft_40a_bus`, 40 A / 560 W)** | **Rev B Male `#10-32` (`#133`):** `4×` **Captive `#10-32 × 3/4"` C36000 brass hex bolts** pointing **UP** (`Ø5.10 mm` PTH + `Ø13.0 mm` top/bot pads + `12× Ø0.80/0.40 mm` vias on `Ø8.2 mm` ring) + `#10` bronze Belleville washer + `#10-32` brass jam nut (`>120 A`, `<0.15 mΩ`, `~$0.75/stud`; `3/8"` nut driver on `6–8 AWG` `#10` PIDG lugs!). *(Rev A built: `74650195` M5.)* | Integral `PA612-CF15` cradle & bosses + **Phillips pan-head** `#4-40` PCB clamps + `#6-32×1"` Phillips self-tap lid + `#8-32` copper RF strap lug (bonded to `CHASSIS_RF` & heatsink base) + `4× #10-32` hex bolts + `AN970-3` fenders + Nylocs. |
| **Board #3 (`aircraft_usb_charger`, QC USB-C)** | Direct-soldered 18 AWG `M22759/16` Tefzel pigtails (`J1`) + IPX8 USB-C (`J2`, `124019772112A`). | Slim `16.8 g` `PA612-CF15` shell + `4× #2-56×1/4"` Phillips #1 PCB + `6× #6-32×5/8"` Phillips #2 lid & ear studs (`8de86c0`, `41.3 g` total!). |
| **Board #4 (`aircraft_radio_filter`, 6-Ch RF)** | **`25×` Keystone `8191`** (`#6-32 × 1/4"`, **15 A** = 1.50–1.88×, **LCSC `C238175`** & 52k DigiKey `$0.61/$0.35`; captive `7701` / `7701-SEMS`), 4-pin `5.00×7.00 mm`, `4× Ø1.85 mm`, `7.87×7.87×11.18 mm H`, min pitch `≥ 12.0 mm` (`#6` PIDG `W ≤ 7.9 mm`, Phillips #2!). | Integral `PA612-CF15` bosses + **`#6-32` Phillips pan-head** everywhere (`6×` PCB `3.7 mm` `H1..H6` + `4×` self-tap embossed lid + `J_RF_GND` `#6-32` stud — ONE screw size across board & box!). |
| **Board #5 (`pwm_amp_anti_emf`, 24 V / 5 A)** | **`4×` Keystone `8191`** (`#6-32 × 1/4"`, **15 A**, **LCSC `C238175`** — already built in `2200eec`!). | Integral `PA612-CF15` bosses + **`#6-32` Phillips pan-head** (`4×` PCB `3.7 mm` `H1..H4` + `4×` self-tap lid + `#6` copper RF lug). |

---

## 4. Quick Build Guide & Documentation Index

| Board | Architecture & BOM Docs | CAD Enclosure & Step-by-Step Build Guide |
|---|---|---|
| **1. 10 A Compact Converter** | [`ARCHITECTURE.md`](ARCHITECTURE.md) · [`BOM_SPEC.json`](BOM_SPEC.json) · [`EMI_BUDGET_DO160G.md`](EMI_BUDGET_DO160G.md) | [`docs/cad/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad/BUILD_GUIDE.md`](../cad/BUILD_GUIDE.md) |
| **2. 40 A Bus Converter** | [`ARCHITECTURE_40A_BUS.md`](ARCHITECTURE_40A_BUS.md) · [`BOM_40A_BUS.json`](BOM_40A_BUS.json) · [`MAX_AMP_HEADROOM_40A.md`](MAX_AMP_HEADROOM_40A.md) | [`docs/cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad_40a/BUILD_GUIDE.md`](../cad_40a/BUILD_GUIDE.md) |
| **3. Tiny QC USB-C Charger** | [`docs/usb_charger/USB_CHARGER_DESIGN.md`](../usb_charger/USB_CHARGER_DESIGN.md) · [`docs/usb_charger/USB_CHARGER_BOM.json`](../usb_charger/USB_CHARGER_BOM.json) | [`docs/cad_usb/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad_usb/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad_usb/BUILD_GUIDE.md`](../cad_usb/BUILD_GUIDE.md) |
| **4. 6-Ch Radio RF Firewall** | [`docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md`](../radio_filter/ARCHITECTURE_RADIO_FILTER.md) · [`docs/radio_filter/BOM_RADIO_FILTER.json`](../radio_filter/BOM_RADIO_FILTER.json) | `cad/aircraft_radio_filter_enclosure/` *(embossed `CH1..CH6` `PA612-CF15` box)* |
| **5. Anti-EMF PWM Amp** | [`pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py`](../../pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py) | `cad/pwm_amp_anti_emf_enclosure/` *(slim `PA612-CF15` box)* |
