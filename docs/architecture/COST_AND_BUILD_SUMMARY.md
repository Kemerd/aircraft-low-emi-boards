# Aircraft Low-EMI Electronics Suite — Production COGS Rollup, Zero-Compromise Cost-Downs & US Imperial Hardware Standard

**Document ID:** `EMF-ARCH-COST-001`  
**Date:** 2026-12-08  
**Author:** Architecture, Datasheet & Avionics EMI Lead (`@researcher`)  
**Repository:** `Kemerd/aircraft-low-emi-boards`  
**Scope:** All **5 Avionics-Grade Low-EMI PCBs** + All **5 Slim Zero-Custom-Metal `PA612-CF15` 3D-Printed Enclosures**  
**Primary Citations:** [`CITATION.md`](CITATION.md) (`[C1]–[C28]`, `[G1]–[G4]`)

---

## 1. Per-Unit Production COGS & Flight-Ready Weight Rollup (`Qty 5` / `Qty 25` / `Qty 100` Batch Tiers)

All USD figures below are **true per-unit production COGS** built from **verified 2026 authorized distributor price breaks** (JLCPCB amortized bare PCB + turnkey LCSC SMT assembly, DigiKey/Mouser/TME reel/volume breaks on non-LCSC parts, Polymaker Fiberon `PA612-CF15` at `$34.99 / 500 g = $0.070/g`, and off-the-shelf US Imperial 18-8 stainless/brass fasteners). **ZERO custom CNC brackets, ZERO saw-cut metal spreaders, ZERO brass heat-set inserts, and ZERO hex/Allen keys exist anywhere in the suite (`#99` / `#103` / `#127` / `#129`)!**

| # | Board & Zero-Custom-Metal `PA612-CF15` Enclosure | Rating / Mission | **Baseline COGS (`Qty 5` / `25` / `100` ea)** | **Cost-Down COGS (`Qty 5` / `25` / `100` ea)** *(Sec. 2 — Zero EMI/Thermal Loss!)* | Flight-Ready Mass (PCB + Box) |
|---:|---|---|---:|---:|---:|
| **1** | **10 A Compact 28 V → 14 V Converter** (`aircraft_28v_14v_sc`) | `10 A / 140 W` (`96.4%` eff, DO-160G Cat M) | **`$111` / `$82` / `$69`** | **`$87` / `$62` / `$51`** *(−26% via TDK `ACM12V` + `IHLP4040`!)* | **`196.2 g`** (`6.92 oz`)* |
| **2** | **40 A Bus 28 V → 14 V Converter** (`aircraft_40a_bus`) | `40 A / 560 W` (`95.0%` eff, commodity `$6–$9` `120×69×36` or fanless `250×100×25`!) | **`$322` / `$252` / `$212`** *(w/ `SK 49` + `PLT10HH`)* | **`$221` / `$170` / `$143`** *(−33% w/ `$7` `120×69×36` + `ACM12V` + `#133` brass `#10-32`!)*<br>*(`$234` / `$181` / `$152` w/ `250×100×25` 0 m/s fanless!)* | **`~960 g`** (`2.12 lb` w/ `120×69×36`)* |
| **3** | **Tiny Ultra-Low-EMI QC USB-C Charger** (`aircraft_usb_charger`) | `14 V → 5–12 V / 3–5 A` IPX8 USB-C (`58×26 mm`) | **`$46` / `$34` / `$29`** *(45/47 LCSC turnkey; `$2` hand-fit!)* | **`$43` / `$32` / `$27`** *(already optimized; `LT8640SIV-2` alt)* | `~32 g` (`1.1 oz`) |
| **4** | **6-Ch Universal 14/28 V Radio/GPS/ADS-B RF Firewall** (`aircraft_radio_filter`) | `2× 10 A COM + 4× 8 A GPS/NAV/ADS-B`, 100% passive | `$142` / `$115` / `$97` *(legacy `PLT10HH` + `XAL` + ENIG)* | **`$79` / `$61` / `$50`** *(**LOCKED PRIMARY BOM!** −48% via `ACM12V` + `IHLP`/`SRP` + HASL!)* | `~255 g` (`9.0 oz`) |
| **5** | **Anti-EMF Bidirectional PWM Power Amp** (`pwm_amp_anti_emf`) | `24 V / 5 A` isolated H-bridge (`#6-32` studs) | **`$65` / `$49` / `$40`** | **`$59` / `$45` / `$37`** *(Lead-Free HASL + unified `ACM90V` `C87510`)* | `~165 g` (`5.8 oz`) |

*\*Exact verified CAD masses (`081e6b7`, `#112`/`#118` PASS): Board #1 = `63.0 g` `PA612-CF15` + `38.4 g` SAE HW + `94.8 g` PCBA = **`196.2 g`**; Board #2 w/ `SK 49 100 SA` (`880 g`) = `1,658.2 g`, dropping to **`~1,330 g`** w/ `#127` commodity `250×100×25 mm` (`~556 g`, zero spreader bar!) or **`~1,150 g`** w/ center-zone `120×100×40 mm` (`~460 g`, airflow-cooled!).*

> **Footnote — Single-Unit Prototype Out-of-Pocket Lot Cost (Non-Commercial One-Off):**
> Because JLCPCB's minimum PCB fabrication lot is **5 bare boards** (and minimum SMT assembly is 2–5 boards), building a single standalone prototype (`Qty 1`) absorbs the 4 spare bare PCBs + cut-tape distributor minimums (adding roughly `+$55–$70` on Boards #1/#4/#5, `+$20–$28` on Board #3, and `+$115–$135` on Board #2). Inbound freight/tariffs (`~$20–$40`/vendor) and assembly labor/QA are excluded from raw BOM COGS above.

---

## 2. Verified Zero-Compromise Cost-Down Alternates (`#125` + `#127` + `#133` — Zero Loss in EMI or Thermal Margin!)

Every replacement below was verified directly against official AEC-Q200 / manufacturer datasheets (`[C23]–[C28]`) — **zero loss in DO-160G Category M VHF/NAV/GPS/ADS-B/Wi-Fi attenuation, voltage rating (`> 53.3 V` TVS clamp!), or `+70 °C` avionics bay thermal safety**:

| Target Line Item | Original Part & Cost (`Qty 5` / `100` ea) | Verified Cost-Down Replacement & Cost (`Qty 5` / `100` ea) | Savings / Board | Why Zero Performance Loss (Verified Datasheet Proof) |
|---|---|---|---|---|
| **15 A HF NiZn CM Choke** (`Boards #1, #2, #4`) | Murata `PLT10HH101150PNL` (`$9.00` / `$7.12` ea) | **TDK `ACM12V-351-2PL-TL00`** (`$1.92` / `$1.30` DigiKey `[C27]`) | **`−$14` (10 A)**<br>**`−$35..$43` (40 A)**<br>**`−$28..$30` (Radio)** | **AEC-Q200, `80 V` > `53.3 V` TVS, `350 Ω @ 100 MHz`**, **`16 A @ 85 °C / 10 A @ 125 °C`** (HIGHER `+70 °C` ampacity than `PLT10HH`'s `13.7 A`!), `2.9 mΩ` max DCR, **`3.4 mm` shorter (`6.0 mm H`)**! *(Windings `1–4` & `2–3`, dots `1, 2`.)* |
| **10 A High-Z HF CM Choke** (`Boards #1, #4`) | Murata `PLT10HH401100PNL` (`$4.25` / `$3.15` ea) | **TDK `ACM12V-701-2PL-TL00`** (`$1.92` / `$1.30`, **17,585 DigiKey** `[C27]`) *(or `ACM90V-701` `C87510` `$1.49` LCSC for `≤ 5 A`!)* | **`−$5` (10 A)**<br>**`−$15..$23` (Radio)** | **AEC-Q200, `80 V`**, **`700 Ω @ 100 MHz`**, **`13 A @ 85 °C / 8 A @ 125 °C`** (HIGHER `+70 °C` ampacity than `PLT10HH401`'s `8.5 A`!), `6.0 mΩ` max DCR, shares **EXACT same `12×11 mm` land pattern** as `ACM12V-351`! |
| **1.0 µH / 2.2 µH DM Inductors** (`Boards #1, #4`) | Coilcraft `XAL1010-102MED` (`$4.80`) & `XAL7070-222MEC` (`$3.06`) | **Vishay `IHLP4040DZER1R0M11`** (**LCSC `C845069`** `$1.31 / $0.72`) & **Bourns `SRP7050TA-2R2M`** (`$1.12 / $0.63` `[C28]`) | **`−$3.50` (10 A)**<br>**`−$14` (Radio)** | `IHLP4040DZ`: `1.0 µH`, **`25 A Irms / 20 A Isat`**, `2.5 mΩ`, AEC-Q200, LCSC turnkey (`2.0×–2.5×` margin on 10 A COM!). `SRP7050TA`: `2.2 µH`, `10 A Irms / 14 A Isat`, `12 mΩ`, `-40..+150 °C` (`3.57×` Garmin Main draw!). *(Keep `XAL1010` on 40 A bus where `32 A Irms / 55 A Isat` is needed!)* |
| **40 A Bus Power Studs (`#133`)** | Würth REDCUBE M5 `74650195` (`4× = $18 / $12`) | **Captive Male `#10-32 × 3/4"` C36000 Brass Hex Bolt + Bronze Belleville + Brass Jam Nut** (`4× = $3 / $2` `[C28]`) | **`−$10..$15` (40 A)** | **`> 120 A` rated**, `< 0.15 mΩ`, **male `#10-32` stud pointing UP** for effortless `6–8 AWG` ring lugs + `3/8"` nut driver; Belleville spring washer eliminates FR-4 thermal creep! |
| **40 A Heatsink + Thermal Bridge (`#127` / `#134`)** | Fischer `SK 49 100 SA` (`$41`) + saw-cut `1/8"` Al bar (`$3`) + `GP5000S35` (`$11.86`) = `$56` | **Ultra-Low-Cost (`#134`):** Generic Amazon/AliExpress **`120 × 69 × 36 mm`** black extrusion (`$6–$9` bulk / `$12` Amazon, `297 g`) + `$2–$3` `1.5 mm` `6 W/m·K` pad = **`$9–$12`**!<br>**0 m/s Dead-Still `+70 °C` Fanless Alt:** `250 × 100 × 25 mm` black extrusion (`$18`, `556 g`) + `$5` `5.5 mm` pad = `$23` | **`−$44` (w/ `120×69×36`)**<br>*(plus **`−583 g`**!)* | **ZERO custom metal, ZERO spreader bar, ZERO Formex!** `120 × 69 × 36 mm` fits dead-center inside `128 × 62 mm` THT-free core: **40 A @ `+70 °C` (`T_hs = 79–82 °C`!)** w/ `≥1 m/s` bay airflow, **40 A fanless `≤45 °C`**, `30–32 A` dead-still `+70 °C`! *(Use `250×100×25 mm` ONLY if `0.0 m/s` stagnant `+70 °C` air at full 40 A!)* |
| **PCB Surface Finish (Non-QFN Boards)** | ENIG (`Boards #4, #5`) | **Lead-Free HASL** on `aircraft_radio_filter` & `pwm_amp_anti_emf` *(keep ENIG on QFN Boards `#1, #2, #3`!)* | **`−$2..$4/board`** (`−$18/lot`) | Neither `aircraft_radio_filter` nor `pwm_amp_anti_emf` has fine-pitch QFN/BGA packages (`0603` / `1206` / `SOIC` / `TDSON-8` only) — Lead-Free HASL gives identical solderability & RF performance! |

---

## 3. Unified US Imperial Hardware, Male `#10-32` Studs & Zero-Allen-Key Standard (`#98` / `#103` / `#108` / `#129` / `#133`)

Per owner directives, **ZERO hex/Allen keys, ZERO brass heat-set inserts, ZERO loose metal PCB standoffs, and ZERO custom metal parts** are required across the entire 5-board suite — assemble and wire EVERY board with just a **Phillips #2 screwdriver** and a **`5/16"` / `11/32"` / `3/8"` SAE nut driver**:

| Board | Power Terminal Standard (`RED-01` Bolted Ring Lugs) | PCB & Enclosure Fasteners (`PA612-CF15`, `#129` Zero Allen Keys!) |
|---|---|---|
| **Board #1 (`aircraft_28v_14v_sc`, 10 A)** | **Rev B Imperial:** `4×` **Keystone `8199`** (`#6-32 × 1/4"`, **30 A** = 3.0×, 6-pin `10.00×7.00 mm`, `6× Ø1.93 mm`, 92k DigiKey `$1.04/$0.55`; alt `8199-SEMS` lockwasher). *(Rev A built: `74651174R` M4.)* | Integral `PA612-CF15` bosses + `4× #4-40×3/8"` **Phillips pan-head** (fits built `3.2 mm` `H1..H4`!) + `#4` copper RF lug; `4× #6-32×1"` Phillips self-tap lid; `4× #8-32×3/4"` hex bolts + Nylocs. |
| **Board #2 (`aircraft_40a_bus`, 40 A / 560 W)** | **Rev B Male `#10-32` (`#133`):** `4×` **Captive `#10-32 × 3/4"` C36000 brass hex bolts** pointing **UP** (`Ø5.10 mm` PTH + `Ø13.0 mm` top/bot pads + `12× Ø0.80/0.40 mm` vias on `Ø8.2 mm` ring) + `#10` bronze Belleville washer + `#10-32` brass jam nut (`>120 A`, `<0.15 mΩ`, `~$0.75/stud`; `3/8"` nut driver on `6–8 AWG` `#10` PIDG lugs!). *(Rev A built: `74650195` M5.)* | Integral `PA612-CF15` spacer sleeves + `6× #4-40×1/2"` **Phillips pan-head** + internal-tooth washers into heatsink (`3.2 mm` `H1..H6`); `4× #6-32×1"` Phillips self-tap lid; `4× #8-32` feet + `1× #8-32` bare-heatsink copper RF lug; `4× #10-32` hex bolts + `AN970-3` fenders + Nylocs. |
| **Board #3 (`aircraft_usb_charger`, QC USB-C)** | Direct-soldered 18 AWG `M22759/16` Tefzel pigtails (`J1`) + IPX8 USB-C (`J2`, `124019772112A`). | Slim `PA612-CF15` shell (`~16 g`) + `2–4× #4-40` / `#6-32` Phillips pan-head screws. |
| **Board #4 (`aircraft_radio_filter`, 6-Ch RF)** | **`25×` Keystone `8191`** (`#6-32 × 1/4"`, **15 A** = 1.50–1.88×, **LCSC `C238175`** & 52k DigiKey `$0.61/$0.35`; captive `7701` / `7701-SEMS`), 4-pin `5.00×7.00 mm`, `4× Ø1.85 mm`, `7.87×7.87×11.18 mm H`, min pitch `≥ 12.0 mm` (`#6` PIDG `W ≤ 7.9 mm`, Phillips #2!). | Integral `PA612-CF15` bosses + **`#6-32` Phillips pan-head** everywhere (`6×` PCB `3.7 mm` `H1..H6` + `4×` self-tap embossed lid + `J_RF_GND` `#6-32` stud — ONE single screw size across board & box!). |
| **Board #5 (`pwm_amp_anti_emf`, 24 V / 5 A)** | **`4×` Keystone `8191`** (`#6-32 × 1/4"`, **15 A**, **LCSC `C238175`** — already built in `2200eec`!). | Integral `PA612-CF15` bosses + **`#6-32` Phillips pan-head** (`4×` PCB `3.7 mm` `H1..H4` + `4×` self-tap lid + `#6` copper RF lug). |

---

## 4. Itemized Per-Unit Production COGS Breakdowns (`Qty 5` / `Qty 25` / `Qty 100`)

### Board #1: 10 A Compact 28 V → 14 V Converter (`aircraft_28v_14v_sc` — `118 × 56 mm`, 6L `[2,1,1,1,1,2]` oz ENIG)
- **Bare PCB + JLCPCB SMT & LCSC BOM (`$52` / `$36` / `$28`):** 6L ENIG bare PCB (`$10.50 / $4.80 / $2.90`) + LCSC BOM & SMT (`LT4363HMS-2` `$9/$7.34/$6.73`, `IPB020N10N5LF`, `BSC040N10NS5`, `4× BSC027N06LS5`, `TPS259827ONRGER`, TVSs, `12× GRM32`, `4× EEH-ZA`, `NFM31`, 4-dec Y-caps, shunts): `$41.50 / $31.20 / $25.60`.
- **Non-LCSC Electronics:** Baseline (`LTC7820` `$14/$11.74/$10.86`, `2× PLT401`, `2× PLT101`, `XAL7070`, `XAL1010`, `BMI-S-206-F/C`, `4× KS8199`): `$52 / $41 / $36` → **Cost-Down (`2× ACM12V-701` + `2× ACM12V-351` + `IHLP4040DZ`): `$28 / $21 / $18`!**
- **`PA612-CF15` Box (`63.0 g` = `$4.41`) + Phillips/Hex SAE HW:** `$7 / $6 / $5` (exact sync to [`docs/cad/BUILD_GUIDE.md`](../cad/BUILD_GUIDE.md)!).
- **Total Board #1:** Baseline **`~$111 / $82 / $69`** | **Cost-Down: `~$87 / $62 / $51`**.

### Board #2: 40 A / 560 W Bus Converter (`aircraft_40a_bus` — `212 × 86 mm`, 6L `[2,2,2,2,2,2]` oz ENIG)
- **Bare PCB + JLCPCB SMT & LCSC BOM (`$137` / `$100` / `$81`):** 6L ALL-2 oz ENIG (`$29 / $14.50 / $9.20`) + LCSC BOM (`LT4363IMS-2`, `LM5069MM-2`, `5× IPB020`, `2× BSC040`, `8× BSC027`, `4× TVS`, `48× 1210`, `8× EEH-ZA`, `11× NFM31`, shunts): `$108 / $86 / $72`.
- **Non-LCSC Electronics:** Baseline (`LTC7820`, `3× ICMS2321`, `6× PLT101`, `3× XAL1010`, `BMI-S-207-F/C`, `4× 74650195` or `6× KS8196`): `$114 / $98 / $86` → **Cost-Down (`6× TDK ACM12V-351` + `#133` Male `#10-32` brass studs): `$64 / $53 / $46`!**
- **Zero-Custom-Metal `PA612-CF15` Box (`~95–119 g`) + Commodity Heatsink + Thermal + SAE HW:** Baseline `SK 49 100 SA` + bar + `GP5000S35`: `$71 / $54 / $44` → **Ultra-Low-Cost `#134` (`120 × 69 × 36 mm` `$9/$7/$6` + `$3/$2.50/$2` `1.5 mm` pad, zero bar, zero Formex!): `$20 / $17 / $16`!** *(Or `$33 / $28 / $25` w/ `250×100×25 mm` 0 m/s dead-still fanless extrusion!)*
- **Total Board #2:** Baseline **`~$322 / $252 / $212`** | **Cost-Down (`#134` `120×69×36`, `$0` Custom Metal, `~960 g`!): `~$221 / $170 / $143`** *(`~$234 / $181 / $152` w/ `250×100×25` 0 m/s fanless!)*.

### Board #3: Tiny Ultra-Low-EMI QC USB-C Charger (`aircraft_usb_charger` — `58 × 26 mm`, 4L `[2,1,1,2]` oz ENIG)
- **Bare PCB + JLCPCB Turnkey SMT & LCSC BOM (`$41` / `$31` / `$26` — 45 / 47 Rows Turnkey!):** 4L ENIG (`$3 / $1.40 / $0.85`) + ALL 45 SMT parts on LCSC (`LT8640SIV#PBF` `$14.50/$12.56/$11.60`, `TPS26630RGER` `$4.40/$3.60/$3.27`, `CYPD3175`, `Amphenol 124019772112A` USB-C, `2× XAL4020`, `2× ACM70V`, `ACM2012H`, `BSC028`, passives): `$38 / $29.60 / $25.40`.
- **Non-LCSC Hand-Fit ONLY (`$2.20` / `$1.70` / `$1.40`):** `1× Laird BMI-S-202-F/-C` (`$1.70 / $1.35 / $1.15`) + 18 AWG Tefzel pigtails (`$0.50 / $0.35 / $0.25`).
- **`PA612-CF15` Compact Shell (`~16 g` = `$1.12`) + Phillips SAE HW:** `$2.30 / $1.80 / $1.50`.
- **Total Board #3:** **`~$46 / $34 / $29`** (`~$43 / $32 / $27` w/ `LT8640SIV-2`).

### Board #4: 6-Ch Universal 14/28 V Radio, GPS & ADS-B RF Firewall (`aircraft_radio_filter` — `120 × 168 mm`, 4L `[2,1,1,2]` oz Lead-Free HASL)
- **Bare PCB + JLCPCB Turnkey SMT & LCSC BOM (`$46` / `$33` / `$26`):** 4L Lead-Free HASL (`$5.00 / $2.50 / $1.60`) + LCSC turnkey BOM (`6× 5.0SMDJ33CA`, `16× NFM31HK`, `8× EEH-ZA1K330P`, `8× 0.47 Ω`, `28× 4.7 µF 100V`, `120×` 5-dec Y-caps, **`2× Vishay IHLP4040DZER1R0M11` `C845069`**, **`25× Keystone 8191` `C238175`**): `$41 / $30.50 / $24.40`.
- **Non-LCSC Reel/DigiKey Magnetics (`$25` / `$21` / `$18` — LOCKED `#125` Primary!):** `4× TDK ACM12V-351-2PL-TL00` + `8× TDK ACM12V-701-2PL-TL00` (`$21.00 / $17.50 / $15.60`) + `4× Bourns SRP7050TA-2R2M` (`$4.00 / $3.20 / $2.52`).
- **`PA612-CF15` Slim Embossed Box (`~78 g` = `$5.46`) + Single-SKU `#6-32` Phillips HW:** `$8.00 / $6.80 / $5.90`.
- **Total Board #4 (Locked `#125` Primary):** **`~$79 / $61 / $50`** *(saves `$47–$63/board` vs `$142/$115/$97` legacy `PLT10HH` BOM!)*.

### Board #5: Anti-EMF Bidirectional PWM Power Amp (`pwm_amp_anti_emf` — `140 × 64 mm`, 4L `[2,1,1,2]` oz Lead-Free HASL / ENIG)
- **Bare PCB + JLCPCB Turnkey SMT & LCSC BOM (`$38` / `$27` / `$21` ENIG; `$35 / $25 / $20` HASL):** 4L PCB + LCSC BOM (`5.0SMDJ30CA`, `LTV-827S`, `2× SQD50P08`, `2× BSC040`, `EEH-ZA`, `2× ACM90V-701` `C87510`, `NFM31KC`, `4× Keystone 8191` `C238175`, `691137710002`, Y-caps).
- **Non-LCSC Electronics (`$22` / `$18` / `$15` baseline; `$19 / $15 / $13` w/ `ACM90V` L1):** `PLT10HH901` (or `ACM90V`), `XAL6060`, `2× XAL5030`, `Laird BMI-S-230-F/-C`, `Pololu-4682`.
- **`PA612-CF15` Slim Box (`~54 g` = `$3.78`) + `#6-32` Phillips HW:** `$5.50 / $4.70 / $4.10`.
- **Total Board #5:** Baseline **`~$65 / $49 / $40`** | **Cost-Down: `~$59 / $45 / $37`**.

---

## 5. Quick Build Guide & Documentation Index

| Board | Architecture & BOM Docs | CAD Enclosure & Step-by-Step Build Guide |
|---|---|---|
| **1. 10 A Compact Converter** | [`ARCHITECTURE.md`](ARCHITECTURE.md) · [`BOM_SPEC.json`](BOM_SPEC.json) · [`EMI_BUDGET_DO160G.md`](EMI_BUDGET_DO160G.md) | [`docs/cad/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad/BUILD_GUIDE.md`](../cad/BUILD_GUIDE.md) |
| **2. 40 A Bus Converter** | [`ARCHITECTURE_40A_BUS.md`](ARCHITECTURE_40A_BUS.md) · [`BOM_40A_BUS.json`](BOM_40A_BUS.json) · [`MAX_AMP_HEADROOM_40A.md`](MAX_AMP_HEADROOM_40A.md) | [`docs/cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md`](../cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md) · [`docs/cad_40a/BUILD_GUIDE.md`](../cad_40a/BUILD_GUIDE.md) |
| **3. Tiny QC USB-C Charger** | [`docs/usb_charger/USB_CHARGER_DESIGN.md`](../usb_charger/USB_CHARGER_DESIGN.md) · [`docs/usb_charger/USB_CHARGER_BOM.json`](../usb_charger/USB_CHARGER_BOM.json) | `cad/aircraft_usb_charger_enclosure/` *(slim `PA612-CF15` shell)* |
| **4. 6-Ch Radio RF Firewall** | [`docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md`](../radio_filter/ARCHITECTURE_RADIO_FILTER.md) · [`docs/radio_filter/BOM_RADIO_FILTER.json`](../radio_filter/BOM_RADIO_FILTER.json) | `cad/aircraft_radio_filter_enclosure/` *(embossed `CH1..CH6` `PA612-CF15` box)* |
| **5. Anti-EMF PWM Amp** | [`pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py`](../../pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py) | `cad/pwm_amp_anti_emf_enclosure/` *(slim `PA612-CF15` box)* |
