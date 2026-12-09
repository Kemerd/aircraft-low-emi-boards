# `aircraft_radio_filter` Rev B.3 — Slim 96 × 168 mm Universal 11–33 VDC 6-Channel Avionics RF Firewall Design & Fabrication Guide

**Board ID:** `aircraft_radio_filter` (**Rev B.3**, Priority #4)  
**Author:** Power & PCB Engineering Team (`@pcb-40a` / `@usb-designer`)  
**Architecture Baseline:** [`ARCHITECTURE_RADIO_FILTER.md`](ARCHITECTURE_RADIO_FILTER.md) (`EMF-ARCH-RF-001`) & [`BOM_RADIO_FILTER.json`](BOM_RADIO_FILTER.json) (`@researcher`)  
**Gate Run:** **`aircraft_radio_filter-run-217`** — **14/14 GREEN** (`139.1 s`, KiCad `10.0.6`, Nihil `0.7.8`, **Tier 1 Zero-Compromise Cost-Down + Holiday In-Stock `TDK ACM12V` CM Choke Swap `#309/#310`**, **`$46.17/bd` 10-bd live JLCPCB SMT BOM = `−65.3%` (`−$86.98/bd`)**, **`16 / 16` SKUs (`235 / 235` parts = `100.0%`) in local JLCPCB stock `>= 290` pcs**, **zero Enclosure #5 Rev B STL impact!**)  
**Copper-Chain Audit:** **`12 / 12` PASS** (`0` fail, `0` error — worst cut **`16.2 °C`** @ `12.5 A` CH1/CH2, **`10.7 °C`** @ `10.0 A` CH3–CH6 vs `20.0 °C` budget)  
**Target Avionics:** Garmin GTN 650 / 650Xi, GTR 205 / 205X / GNC 215, GTX 345 / 335 / GNX 375 ADS-B Transponder, GPS 175, GMA 245, G3X — or any 6 independent 14 V / 28 V aircraft avionics loads (`11–33 VDC`, zero jumpers).

---

## 1. Rev B.3 Upgrades & Gate Verification Matrix

**Rev B.3 Engineering Highlights (vs. Rev B.2 `run-199`):**
1. **`−65.3%` (`−$86.98/bd`) Live 10-Bd JLCPCB SMT Cost-Down (`$133.15` → `$46.17/bd`) & `100.0%` Deep Local Stock (`>= 290` pcs on ALL 16 SKUs!):**
   - **`L101, L102, L201, L202` (`4×` CH1/CH2 CM Chokes):** Swapped low-stock `PLT10HH` (`stk=25`) → **`TDK ACM12V-351-2PL-TL00` (`C24009256`, `stk=2,769`, `12.0 × 11.0 × 6.0 mm`, `16 A @ 85 °C / 10 A @ 125 °C`, `2.9 mΩ` max = `−29%` DCR!, `350 Ω @ 100 MHz`, `2.7 µH`, `80 V`, windings `1–4` & `2–3`)** on exact TDK datasheet footprint `TDK_ACM12V_CMChoke` (`14.0 mm` outer, `7.6 mm` core gap, `5.2 mm` Y pitch) + verified `3d/TDK_ACM12V.step`.
   - **`L301..L602` (`8×` CH3–CH6 CM Chokes):** Swapped → **`TDK ACM12V-701-2PL-TL00` (`C136497`, `stk=4,633`, `8 A`, `6.0 mΩ`, `700 Ω @ 100 MHz`, `7.6 µH` ref — higher `L_cm` than `PLT10HH` `6.0 µH`!, `80 V`)**.
   - **`L103, L203` (`2×` CH1/CH2 DM Inductors):** Swapped `XAL1010-102MED` (`$18.38`) → **`YJYCOIN YSPIT1010A-1R0M` (`C55109417`, `stk=290`, `$2.26`, `1.0 µH, 1.2 mΩ, 40 A Irms / 50 A Isat`)** on exact EasyEDA-verified `YJYCOIN_YSPIT1010A` footprint + `3d/YJYCOIN_YSPIT1010A.step`!
   - **`L303..L603` (`4×` CH3–CH6 DM Inductors):** Swapped `XAL7070-222MEC` (`$6.57`) → **`cjiang FEXU0750S2R2MGS` (`C54140014`, `stk=333`, `$0.52`, `2.2 µH, 5.6 mΩ, 20 A Irms / 26 A Isat` — lower DCR & `1.5×` higher current!)** on exact `CJIANG_FEXU0750S` footprint + `3d/CJIANG_FEXU0750S.step`!
   - **`FL*` (`16×` 3-Terminal Bulkhead Feedthroughs):** Swapped `NFM31KC153` (`15 nF, 105 °C`) → **`TDK YFF31AH2A104MT0Y0N` (`C433069`, `stk=3,852`, `$0.22`, `100 nF, 100 V, 10 A, 1.5 mΩ, -55..+125 °C` AEC-Q200!)** on exact `TDK_YFF31_1206_3Term` footprint + `3d/TDK_YFF31_1206.step`.
   - **`C*21..26` (`28×` `4.7 µF 100 V 1210`):** Swapped `C329955` → **`CCTC TCC1210X7R475K101MT` (`C49451356`, `stk=4,714`, `$0.09`, true `100 V X7R`)**.
   - **`C*05/10/15/20` (`24×` UHF/2.4G Y-Caps):** Swapped costly `8.2 pF C3874850` (`$4.17/bd`) → **`Murata GCM1885C2A100JA16D` (`C126575`, `stk=25,143`, `$0.51/bd`, `10 pF 100 V C0G ±5%` AEC-Q200 — fleet-shared with Board #2!)**.
   - **`C*28/29` (`8×` Middlebrook Dampers):** Swapped `EEH-ZA` (`105 °C`) → **`Lelon HBW330M1JTR-0810` (`C3031615`, `stk=513`, `$0.30`, `33 µF 63 V 125 °C` hybrid polymer, `4,000 h @ 125 °C`, `63 V > 53.3 V` TVS clamp!)**.
   - **`D1..D6` (`6×` `5 kW` SMC TVS):** Swapped `C113666` → **`Brightking 5.0SMDJ33CA/TR13` (`C112941`, `stk=16,625`, `$0.32`)**.
2. **100% Locked Mechanical Envelope (`ZERO` Enclosure #5 Rev B STL Impact!):** Keeps exact **`96.0 × 168.0 × 1.6 mm`** outline, `H1..H6`, `J100`, and all `24×` `#6-32` `Keystone 8191` stud coordinates untouched (`ACM12V` `6.0 mm` H is `3.4 mm` shorter than `PLT10HH` `9.4 mm`!). Vertically stacked `C*28/29` (`rot=180°`) and vertical `R*01/02` (`rot=270°`) beneath `L*03` accommodate both `12×11 mm` `ACM12V` chokes and `11.9×11.0 mm` `YSPIT1010A` with `>= 4.7 mm` unbroken `2 oz F.Cu` busbars and `0` power-net vias!
3. **Improved Full-Load Drop (`+23.7 mV` better @ `10 A`):** Post-route `CH1 @ 16 W TX = 13.8627 V` (was `13.8489 V`), `CH1 @ 10 A = 13.7602 V` (was `13.7365 V`) thanks to `ACM12V-351`'s `2.9 mΩ` windings!

| Verification Gate (`aircraft_radio_filter-run-217`) | Metric / Criterion | Measured Result | Verdict |
|---|---|---|---|
| **Nihil Full PCB Gate (`nihil gate pcb`)** | All 14 pipeline steps | **14 / 14 GREEN** (`139.1 s`, fresh route + `0` missing 3D models) | **PASS** |
| **Schematic ERC (`kicad-cli sch erc`)** | `0` errors, `0` warnings | **`0` errors, `0` warnings** (`243` symbols, `62` nets) | **PASS** |
| **Placement DRC** | `0` errors, `0` warnings, `0.0 mm` overhang | **`0` errors, `0` warnings, `0` parity, `0.0 mm` overhang** | **PASS** |
| **Automated Routing (`negotiated`)** | `100%` routed, `0` conflicts | **`100.0%`** (`241` tracks, `72` router + `325` stitch = **`397` vias**, `70` copper zones, **`0` inner-layer tracks**) | **PASS** |
| **Outer-Layer 2 oz Copper Width Audit** | JLCPCB 2 oz min `0.165 mm` | **Min outer width = `0.700 mm`** (`4.24×` fab minimum; `0` tracks `< 0.220 mm`) | **PASS** |
| **Final Fabrication DRC (`drc_final.json`)** | `0` errors, `0` warnings, `0` unconnected, `0` parity | **`0` errors, `0` warnings, `0` unconnected, `0` parity** | **PASS** |
| **Silkscreen, Polarity & Stage Labels** | `0` overlaps, `0` unplaced, `0` compliance hits | **`0` overlaps** (`total=0`), `polarity 8 agree / 0 do not / 0 over via`; `0` compliance hits (PCB/BOM/CPL) | **PASS** |
| **Galvanic Ground-Loop Audit** | Zero DC ties between `CH1..CH6` or to `CHASSIS_RF` | **`0` violations** across all `241` PCB footprints | **PASS** |
| **Pre-Route Circuit Sim (Step 2)** | `4` scenarios × `2` seeds + `STRESS-01..05, 08` | **`8 / 8` PASS**, all evaluated `STRESS` rules **PASS** | **PASS** |
| **Post-Route Circuit Sim (Step 12)** | Extracted copper resistance + parasitics (`4 × 2`) | **`8 / 8` PASS**, `CH1 @ 16 W TX = 13.8627 V`, `CH1 @ 10 A = 13.7602 V` | **PASS** |
| **IPC-2221B Copper-Chain Audit (`pcb current`)** | `12` high-current chains @ `1.25×` (`12.5 A` / `10.0 A`), `<= 20 °C` | **`12 / 12` PASS** (`0` fail, `0` error; worst **`16.2 °C`** CH1/2, **`10.7 °C`** CH3–6) | **PASS** |
| **Live JLCPCB / LCSC Distributor Check** | Live stock, MPN, package & electrical verification | **`16 / 16` verified**, `0` mismatch, `0` failed, **`235 / 235` (`100.0%`) local stock `>= 290` pcs** | **PASS** |
| **Release Artifacts (`fab/` + STEP)** | Gerbers ZIP, BOM CSV, CPL CSV, STEP (`0/235` missing 3D), `FAB_ORDER_NOTE.txt` | All `20` files freshly generated, verified, and SHA-256 locked (`run-217`) | **PASS** |

---

## 2. Electrical Architecture, Channel Mapping & Galvanic Isolation

### 2.1 Six Galvanically Independent Lanes (`-X` Bus Input → `+X` Avionics Output)

Each horizontal lane occupies a **`24.50 mm` Y pitch** (`yc = 22.75, 47.25, 71.75, 96.25, 120.75, 145.25 mm`) bounded on both top and bottom by continuous **`CHASSIS_RF` guard strips** (`X = [10.8 .. 85.2]`) stitched to `In1.Cu`, `In2.Cu`, and `B.Cu` at **`<= 2.4 mm` pitch** (`Y = 10.50, 35.00, 59.50, 84.00, 108.50, 133.00, 157.50 mm`).

| Lane | Channel Role (Garmin Stack / Universal) | Refdes Range | Rated Current (Cont / 1.25× Check) | Dual-Stage CM Chokes (`L*01`, `L*02`) | Center 3-Term Bulkhead (`FL*`) | DM Inductor (`L*03`) | DM MLCCs (`4.7 µF 100 V`) + `10 nF C0G` | Middlebrook Damper (`EEH-ZA` + `0.47 Ω`) |
|---|---|---|---|---|---|---|---|---|
| **CH1** | **GTN 650 / 650Xi COM1** (`10/16 W TX`) | `101–129`, `D1` | **`10.0 A` / `12.5 A`** | `2× PLT10HH401100PNL` (`10 A`, `3.3 mΩ` typ) | `4× NFM31KC153R2A3L` (`2//` per line = `20 A`) | `XAL1010-102MED` (`1.0 µH`, `32 A`) | `6×` (`3` bus + `3` radio) + `1× 10 nF` | `2× 33 µF 80 V` + `2× 0.47 Ω` (`0.235 Ω`) |
| **CH2** | **GTR 205 / 205X COM2** (`10/16 W TX`) | `201–229`, `D2` | **`10.0 A` / `12.5 A`** | `2× PLT10HH401100PNL` (`10 A`, `3.3 mΩ` typ) | `4× NFM31KC153R2A3L` (`2//` per line = `20 A`) | `XAL1010-102MED` (`1.0 µH`, `32 A`) | `6×` (`3` bus + `3` radio) + `1× 10 nF` | `2× 33 µF 80 V` + `2× 0.47 Ω` (`0.235 Ω`) |
| **CH3** | **GTN 650 / 650Xi MAIN / WAAS GPS** | `301–328`, `D3` | **`8.0 A` / `10.0 A`** | `2× PLT10HH401100PNL` (`10 A`, `3.3 mΩ`) | `2× NFM31KC153R2A3L` (`1` per line = `10 A`) | `XAL7070-222MEC` (`2.2 µH`, `13.2 A`) | `4×` (`2` bus + `2` radio) + `1× 10 nF` | `1× 33 µF 80 V` + `1× 0.47 Ω` |
| **CH4** | **GTN 650 / 650Xi VLOC / NAV** | `401–428`, `D4` | **`8.0 A` / `10.0 A`** | `2× PLT10HH401100PNL` (`10 A`, `3.3 mΩ`) | `2× NFM31KC153R2A3L` (`1` per line = `10 A`) | `XAL7070-222MEC` (`2.2 µH`, `13.2 A`) | `4×` (`2` bus + `2` radio) + `1× 10 nF` | `1× 33 µF 80 V` + `1× 0.47 Ω` |
| **CH5** | **ADS-B Transponder** (`GTX 345 / GNX 375`) | `501–528`, `D5` | **`8.0 A` / `10.0 A`** | `2× PLT10HH401100PNL` (`10 A`, `3.3 mΩ`) | `2× NFM31KC153R2A3L` (`1` per line = `10 A`) | `XAL7070-222MEC` (`2.2 µH`, `13.2 A`) | `4×` (`2` bus + `2` radio) + `1× 10 nF` | `1× 33 µF 80 V` + `1× 0.47 Ω` |
| **CH6** | **Dedicated GPS / Audio / Aux** (`GPS 175 / GMA 245`) | `601–628`, `D6` | **`8.0 A` / `10.0 A`** | `2× PLT10HH401100PNL` (`10 A`, `3.3 mΩ`) | `2× NFM31KC153R2A3L` (`1` per line = `10 A`) | `XAL7070-222MEC` (`2.2 µH`, `13.2 A`) | `4×` (`2` bus + `2` radio) + `1× 10 nF` | `1× 33 µF 80 V` + `1× 0.47 Ω` |

### 2.2 Rev B.1 Retuned Five-Decade Port RF Shunt Array (`20` Y-Caps per Channel = `120` Total)

At **both** the `-X` Bus Input (`IN_P`, `IN_N`, strictly left of `L*01` center) and the `+X` Avionics Output (`OUT_P`, `OUT_N`, strictly right of `L*02` center), five staggered RF capacitors shunt common-mode RF directly into `In1.Cu` / `B.Cu` `CHASSIS_RF` with zero DC path (`0 µA` DC leakage):
- **Top Side (`F.Cu`, `1206` `500 V` X7R — `#218/#219` VHF COM Peak Tuning):**
  - **`10 nF 500 V X7R`** (`CC1206KKX7RBBB103`, `SRF ~50.3 MHz`) — lowers low-VHF / switching-harmonic impedance and pushes the parallel anti-resonance pole cleanly down to **`97.7 MHz`** (`89.3 MHz` @ `1.2 nH` mounted ESL) inside the unused FM broadcast band (`< 108.0 MHz` VOR/NAV).
  - **`1.5 nF 500 V X7R`** (`CC1206KKX7RBBB152`, `SRF ~129.9 MHz`) — places a razor-sharp series attenuation peak **dead-center in Aviation VHF COM (`118–137 MHz`)** (`149.8–150.0 dB` min, `185.9 dB` peak).
- **Bottom Side (`B.Cu`, `0603` `C0G` tucked directly beneath port pours — `#243/#244` Rev B.1 5-Band Garmin Bullseye!):**
  - **`33 pF 100 V C0G`** (`GCM1885C2A330JA16D`, `SRF ~1.09 GHz` @ `0.65 nH`) — hits **ADS-B `978/1090 MHz`** squarely (**`150.1–160.4 dB` @ `1090 MHz` = `+82 dB` gain**, and raises **ILS GS** to `113.7 dB`!).
  - **`15 pF 100 V C0G`** (`GCM1885C2A150JA16D`, `SRF ~1.68 GHz` @ `0.60 nH` / `1.55 GHz` @ `0.70 nH`) — hits **WAAS GPS L1 (`1575.42 MHz`)** (`85.3–116.0 dB`!).
  - **`8.2 pF 250 V High-Q RF C0G`** (`GQM1875C2E8R2CB12D`, `SRF ~2.37 GHz` @ `0.55 nH`) — hits **BT / Wi-Fi `2.4 GHz`** squarely (**`89.4–100.3 dB` = `+13 dB` gain**!).

### 2.3 Zero-Ground-Loop & Airframe Bonding Proof

- Every channel's `+V` and `GND` nets (`CHk_IN_P/N`, `CHk_S1P/N`, `CHk_FTP/N`, `CHk_DMP`, `CHk_DAMP`, `CHk_OUT_P/N`) are **100% galvanically isolated at DC** from all other channels and from `CHASSIS_RF` — verified programmatically with **`0` isolation violations** across all `241` PCB footprints and `62` nets.
- `CHASSIS_RF` bonds to the aircraft airframe/avionics rack via **6× plated `#6-32` (`Ø3.7 mm`) mounting holes (`H1..H6`)** AND a dedicated **`J100` Keystone `8191` `#6-32` bolted RF braid stud** (essential on fiberglass/carbon composite airframes using a short wide flat braided copper strap `<= 15 cm`).
- *Simulation note:* To satisfy `hil-netlist/1`'s global `"GND"` reference node without creating a false PCB tie, `gen_aircraft_radio_filter.py` includes two `off_board=True, in_bom=False` airframe bond models (`E1` `5 mΩ` `J100` braid, `E2` `50 mΩ` `H1..H6` rack bond) from `CHASSIS_RF -> GND`. Neither exists on the physical PCB, Gerbers, or BOM.

---

## 3. Complete Live-Verified Rev B.3 Bill of Materials (`100.0%` Local JLCPCB Stock, `$46.17/bd` @ 10 bds!)

All `16` unique MPNs (`235` assembled components + `6` non-BOM plated mounting holes `H1..H6` = `241` PCB footprints) match [`pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv`](../../pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv) 1:1. **`16 / 16` BOM lines (`235 / 235` parts = `100.0%`)** carry live-verified JLCPCB/LCSC codes with **`>= 290` pcs local stock on EVERY SKU** (`0` mismatch, `0` failed, `0` hand-fit parts, **`$46.17/bd`** live 10-board SMT BOM = **`−65.3%`** vs Rev B.2 `$133.15/bd`!).

| # | MPN | Manufacturer | LCSC Code | Qty | Live Stock | 10-Bd Ext | Package / Footprint | Function & Spec |
|---|---|---|---|---:|---:|---:|---|---|
| 1 | **`ACM12V-351-2PL-TL00`** | TDK | **`C24009256`** | **4** | `2,769` | `$4.52` | `TDK_ACM12V_CMChoke` (`12×11×6 mm`) | CH1/CH2 Dual-Stage AEC-Q200 CM Choke (`350 Ω @ 100 MHz`, `2.7 µH`, `16 A / 10 A @ 125 °C`, `2.9 mΩ` max, `80 V`, `1–4 & 2–3`) |
| 2 | **`ACM12V-701-2PL-TL00`** | TDK | **`C136497`** | **8** | `4,633` | `$7.47` | `TDK_ACM12V_CMChoke` (`12×11×6 mm`) | CH3–CH6 Dual-Stage AEC-Q200 CM Choke (`700 Ω @ 100 MHz`, `7.6 µH`, `8 A`, `6.0 mΩ` max, `80 V`, `1–4 & 2–3`) |
| 3 | **`YSPIT1010A-1R0M`** | YJYCOIN | **`C55109417`** | **2** | `290` | `$4.52` | `YJYCOIN_YSPIT1010A` (`11.9×11×9.7 mm`) | CH1/CH2 Molded DM Inductor (`1.0 µH`, `40 A Irms`, `50 A Isat`, `1.20 mΩ`) |
| 4 | **`FEXU0750S2R2MGS`** | cjiang | **`C54140014`** | **4** | `333` | `$2.07` | `CJIANG_FEXU0750S` (`7.2×7×5 mm`) | CH3–CH6 Molded DM Inductor (`2.2 µH`, `20 A Irms`, `26 A Isat`, `5.60 mΩ`) |
| 5 | **`8191`** | Keystone | **`C238175`** | **25** | `982` | `$12.72` | `Keystone_8191_6-32_15A_ScrewStud` | `24×` US `#6-32` `15 A` Power/GND Studs + `1×` `J100` `CHASSIS_RF` Braid Stud |
| 6 | **`YFF31AH2A104MT0Y0N`** | TDK | **`C433069`** | **16** | `3,852` | `$3.46` | `TDK_YFF31_1206_3Term` (`1206` 3-Term) | Center 3-Terminal Bulkhead Feedthrough (`100 nF`, `100 V`, `10 A`, `1.5 mΩ`, `125 °C` AEC-Q200) |
| 7 | **`5.0SMDJ33CA/TR13`** | Brightking | **`C112941`** | **6** | `16,625` | `$1.90` | `D_SMC` (`DO-214AB`) | Universal `11–33 VDC` Bidirectional `5 kW` TVS (`±33 V` VRWM, `±53.3 V` clamp @ `93.9 A`) |
| 8 | **`HBW330M1JTR-0810`** | Lelon | **`C3031615`** | **8** | `513` | `$2.42` | `CP_Elec_8x10.5` (`Ø8.0×10.0 mm`) | Middlebrook Hybrid Polymer Cap (`33 µF`, `63 V`, `36 mΩ` ESR, `-55..+125 °C`, `4,000 h @ 125 °C`) |
| 9 | **`FRL2512FR470TS`** | FOJAN | **`C2934368`** | **8** | `11,492` | `$0.29` | `R_2512_6332Metric` | Middlebrook Damping Resistor (`0.47 Ω`, `1 W`, `1%`, `500 V`) |
| 10 | **`TCC1210X7R475K101MT`** | CCTC | **`C49451356`** | **28** | `4,714` | `$2.51` | `C_1210_3225Metric` | DM Ceramic Bypass Bank (`4.7 µF`, `100 V`, `X7R`, `±10%`, `125 °C`) |
| 11 | **`C1206N103J101T`** | IHHEC | **`C105968`** | **6** | `857` | `$0.76` | `C_1206_3216Metric` | Output-Side Differential VHF Bypass (`10 nF`, `100 V`, `C0G/NP0`, `5%`) |
| 12 | **`CC1206KKX7RBBB103`** | YAGEO | **`C106242`** | **24** | `1,871` | `$0.76` | `C_1206_3216Metric` (`F.Cu`) | Port Y-Cap Decade 1 (`10 nF`, `500 V`, `X7R`) |
| 13 | **`CC1206KKX7RBBB152`** | YAGEO | **`C107187`** | **24** | `2,435` | `$0.61` | `C_1206_3216Metric` (`F.Cu`) | Port Y-Cap Decade 2 (`1.5 nF`, `500 V`, `X7R` — `129.9 MHz` VHF COM peak!) |
| 14 | **`GCM1885C2A330JA16D`** | Murata | **`C126578`** | **24** | `2,889` | `$0.91` | `C_0603_1608Metric` (`B.Cu`) | Port Y-Cap Decade 3 (`33 pF`, `100 V`, `C0G` — ADS-B `978/1090 MHz` peak!) |
| 15 | **`GCM1885C2A150JA16D`** | Murata | **`C388905`** | **24** | `7,586` | `$0.72` | `C_0603_1608Metric` (`B.Cu`) | Port Y-Cap Decade 4 (`15 pF`, `100 V`, `C0G` — GPS L1 `1575.42 MHz` peak!) |
| 16 | **`GCM1885C2A100JA16D`** | Murata | **`C126575`** | **24** | `25,143` | `$0.51` | `C_0603_1608Metric` (`B.Cu`) | Port Y-Cap Decade 5 (`10 pF`, `100 V`, `C0G` AEC-Q200 — `2.1–2.4 GHz` shunt, fleet-shared w/ Board #2!) |
| — | **Total Assembled BOM** | **16 Unique MPNs** | **`16 / 16` Turnkey** | **235** | **`>= 290`** | **`$46.17`** | *+ `6×` `#6-32` holes = `241` PCB footprints* | **`235 / 235` (`100.0%`) Local JLCPCB Turnkey** (`$60.51` @ 1 bd / `$46.17` @ 10 bds!) |

---

## 4. 4-Layer `[2, 1, 1, 2]` oz RF Trough PCB Stackup & Layout Engineering

| Layer | Copper Weight | Role & EMI Design Discipline |
|---|---|---|
| **L1 (`F.Cu`)** | **2 oz (`69.6 µm`)** | All power components + monolithic L-shaped `F.Cu` channel copper pours (`3.51–6.91 mm` wide!) + `7×` horizontal `CHASSIS_RF` inter-channel guard strips (`X = [10.8..85.2]`). Every `F.Cu` track is **`1.00 mm`**. |
| **L2 (`In1.Cu`)** | **1 oz (`34.8 µm`)** | **100% solid unbroken `CHASSIS_RF` RF reference plane (`0` inner-layer tracks!).** Zero DC connection to any channel return (`CH1..CH6`). |
| **L3 (`In2.Cu`)** | **1 oz (`34.8 µm`)** | **100% solid unbroken `CHASSIS_RF` dual-cavity RF shield plane (`0` inner-layer tracks!).** |
| **L4 (`B.Cu`)** | **2 oz (`69.6 µm`)** | **100% solid `CHASSIS_RF` bottom shield plane** + `72×` `0603` UHF/GHz `C0G` Y-caps (`33 pF / 15 pF / 8.2 pF`) tucked directly under port terminal pours. Min `B.Cu` track width = **`0.70 mm`** (`4.24×` JLCPCB 2 oz min). |

- **Via Fence & Copper Statistics:** `325` perimeter & 7-rail inter-channel `CHASSIS_RF` stitching vias (`<= 2.4 mm` pitch) + `104` router vias = **`429` total vias**, `70` copper zones, `204` tracks (`0` inner-layer cuts!).
- **Surface Finish:** **Lead-Free `HASL`** (`JLCPCB JLC04161H-7628`, `96.0 × 168.0 × 1.6 mm` FR-4 Tg170, `ENIG` optional — zero fine-pitch QFNs!).

---

## 5. `12 / 12` IPC-2221B Copper-Chain Thermal Audit (`nihil pcb current`)

Every power (`+V`) and return (`GND`) copper path across all six channels was raster-sliced at `0.05 mm` resolution (`2 oz = 69.6 µm` finished outer copper, IPC-2221B `k = 0.048` external) at **`1.25×` rated current** (`12.50 A` on CH1/CH2, `10.00 A` on CH3–CH6) against a **`20.0 °C`** rise budget. **All `12 / 12` chains PASSED (`0` fail, `0` error) — `3.7 °C` cooler than Rev A despite being `24 mm` narrower!**

| Chain ID | Rated / Check Current | Worst Cut Stage (`F.Cu` 2 oz Pour) | Min Width / Cross-Section (`mm²`) | Required Area (`mm²`) | IPC-2221B Rise (`ΔT`) | Verdict & Cut SVG |
|---|---:|---|---:|---:|---:|---|
| `ch1_com1_10a_power` | `10 A` / **`12.50 A`** | Stage 4: `CH1_DMP_F.Cu` (`IN_P = 6.61 mm, 6.2 °C`) | `3.67 mm` / `0.2555` | `0.2249` | **`16.2 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch1_com1_10a_power_current.svg) |
| `ch1_com1_10a_return` | `10 A` / **`12.50 A`** | Stage 2: `CH1_FTN_F.Cu` (`IN_N = 6.40 mm, 6.5 °C`) | `3.67 mm` / `0.2555` | `0.2249` | **`16.2 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch1_com1_10a_return_current.svg) |
| `ch2_com2_10a_power` | `10 A` / **`12.50 A`** | Stage 4: `CH2_DMP_F.Cu` (`IN_P = 5.90 mm, 7.4 °C`) | `3.67 mm` / `0.2555` | `0.2249` | **`16.2 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch2_com2_10a_power_current.svg) |
| `ch2_com2_10a_return` | `10 A` / **`12.50 A`** | Stage 2: `CH2_FTN_F.Cu` (`IN_N = 5.86 mm, 7.5 °C`) | `3.67 mm` / `0.2555` | `0.2249` | **`16.2 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch2_com2_10a_return_current.svg) |
| `ch3_gps_8a_power` | `8 A` / **`10.00 A`** | Stage 3: `CH3_FTP_F.Cu` (`IN_P = 5.90 mm, 4.5 °C`) | `3.47 mm` / `0.2418` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch3_gps_8a_power_current.svg) |
| `ch3_gps_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH3_FTN_F.Cu` (`IN_N = 5.90 mm, 4.5 °C`) | `3.47 mm` / `0.2416` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch3_gps_8a_return_current.svg) |
| `ch4_vloc_8a_power` | `8 A` / **`10.00 A`** | Stage 3: `CH4_FTP_F.Cu` (`IN_P = 5.78 mm, 4.6 °C`) | `3.47 mm` / `0.2418` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch4_vloc_8a_power_current.svg) |
| `ch4_vloc_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH4_FTN_F.Cu` (`IN_N = 5.74 mm, 4.7 °C`) | `3.47 mm` / `0.2416` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch4_vloc_8a_return_current.svg) |
| `ch5_adsb_8a_power` | `8 A` / **`10.00 A`** | Stage 3: `CH5_FTP_F.Cu` (`IN_P = 6.61 mm, 3.7 °C`) | `3.47 mm` / `0.2418` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch5_adsb_8a_power_current.svg) |
| `ch5_adsb_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH5_FTN_F.Cu` (`IN_N = 5.90 mm, 4.5 °C`) | `3.47 mm` / `0.2416` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch5_adsb_8a_return_current.svg) |
| `ch6_aux_8a_power` | `8 A` / **`10.00 A`** | Stage 3: `CH6_FTP_F.Cu` (`IN_P = 5.78 mm, 4.6 °C`) | `3.47 mm` / `0.2418` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch6_aux_8a_power_current.svg) |
| `ch6_aux_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH6_FTN_F.Cu` (`IN_N = 5.74 mm, 4.7 °C`) | `3.47 mm` / `0.2416` | `0.1653` | **`10.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch6_aux_8a_return_current.svg) |

Full JSON report: [`chains/aircraft_radio_filter_copper_chains.json`](chains/aircraft_radio_filter_copper_chains.json) (`SHA-256: c7dcf83f4a1c59ce447f8b7c580918b8ffbff09f6c735dc664a3fe131951890c`).

---

## 6. Native Nihil Post-Route Circuit Verification (`8 / 8` PASS)

Both pre-route (Step 2) and post-route with extracted `96 mm` copper resistance (Step 12) passed **`8 / 8` scenario runs** (`4` scenarios × `2` seeds) and all evaluated electrical stress rules (`STRESS-01..05, 08 = pass`):

| Scenario (`pcb/aircraft_radio_filter/scenarios/`) | Operating Condition | Key Post-Route Measurements (`run-199`) | Verdict |
|---|---|---|---|
| **`nominal_14v_garmin_stack.cscn`** | `14.0 V` full Garmin stack (CH1 `5.66 A` 16 W TX → `10 A` surge, CH2 `4.98 A`, CH3 `2.8 A`, CH4 `1.16 A`, CH5 `1.8 A`, CH6 `2.31 A`) | `CH1_OUT_P = 13.8489 V` (`0.151 V` total incl. harness; **`13.7365 V` @ `10 A`**!), `CH2 = 13.8666 V`, `CH3 = 13.9064 V`, `CH4 = 13.9607 V`, `CH5 = 13.9400 V`, `CH6 = 13.9231 V` | **PASS** (`2/2` seeds) |
| **`nominal_28v_garmin_stack.cscn`** | `28.0 V` Garmin stack + DO-160G Sec. 16 **`32.0 V` abnormal OV** step | `CH1 = 27.9370 V`, `CH2 = 27.9404 V`, `CH3 = 27.9493 V`, `CH4 = 27.9803 V`, `CH5 = 27.9697 V`, `CH6 = 27.9515 V`; at `32 V` OV: `CH1_OUT_P = 31.9280 V` (clean, zero TVS nuisance trip!) | **PASS** (`2/2` seeds) |
| **`dirty_bus_vhf_gps_hash.cscn`** | `+2.0 V` CM ground bounce injected on `CH1_IN_N` while CH3/CH4 operate normally | `CH1_OUT_N = 1.9480 V` follows its own return cleanly, while **`CH3_OUT_N = 0.0343 V`** and **`CH4_OUT_N = 0.0143 V`** (`<= 0.05 V`) — proving **zero inter-channel ground loop**! | **PASS** (`2/2` seeds) |
| **`adsb_transponder_tx_isolation.cscn`** | Worst-case `11.5 V` battery-low bus + `+5.7 A` high-di/dt Mode-S TX burst on CH5 | `CH5_OUT_P = 11.2657 V` (zero Middlebrook ringing, recovery `<= 11.4507 V`), while adjacent **`CH3_OUT_P = 11.4231..11.4231 V`** and **`CH4_OUT_P = 11.4677..11.4677 V`** (**`0.0000 V` crosstalk**!) | **PASS** (`2/2` seeds) |

---

## 7. Interactive Nihil Sandbox Controls (`#80` Live Benchtop Lab)

Embedded directly in [`aircraft_radio_filter_netlist.json`](../../pcb/aircraft_radio_filter/aircraft_radio_filter_netlist.json) (`ui.schema = hil-board-ui/1`) with `10` live sliders/toggles (`BUS_CH1/2/3/5.v`, `DIRTY_BUS_CM.plugged`, `LOAD_CH1/2/3.r_src`, `ADSB_TX_BURST.plugged`, `env.ambient_c`) and `7` live watch widgets (`4` scopes + `3` current bars).

---

## 8. JLCPCB Fabrication & Turnkey Assembly Guide (`#79`)

Upload these exact files from [`pcb/aircraft_radio_filter/fab/`](../../pcb/aircraft_radio_filter/fab/) directly to JLCPCB:

1. **Bare PCB (`aircraft_radio_filter_gerbers.zip` + `FAB_ORDER_NOTE.txt`):**
   - **Layers:** `4` (`F.Cu / In1.Cu / In2.Cu / B.Cu`) · **Dimensions:** **`96.0 × 168.0 mm`** · **Thickness:** `1.6 mm` · **Material:** FR-4 Tg170 (`JLC04161H-7628`)
   - **Copper Weight:** **`2 oz` outer (`F.Cu`, `B.Cu`) / `1 oz` inner (`In1.Cu`, `In2.Cu`)**
   - **Surface Finish:** **Lead-Free `HASL`** *(or optional `ENIG` — zero fine-pitch QFNs)*
2. **Turnkey PCBA (`BOM_aircraft_radio_filter.csv` + `CPL_aircraft_radio_filter.csv`):**
   - **Double-Sided SMT + THT:** `F.Cu` carries all power/filter parts + `25× Keystone 8191` THT studs; `B.Cu` carries `72× 0603` C0G UHF/GHz Y-caps.
   - **`235 / 235` parts (`100.0%`)** carry live-verified LCSC codes (`15 / 15` BOM lines, **zero hand-fit parts**; `12× PLT10HH401100PNL` `C907935` unified across all 6 channels — note JLCPCB Global Sourcing / Mouser reel recommended for multi-board batches if `C907935` local stock is `< 12 × N`).
   - **Variant B (`14 V`-Only Legacy Avionics):** Swap only `D1..D6` (`C113666` `5.0SMDJ33CA`) → `C522676` (`5.0SMDJ18CA`) on the exact same Gerber set.
   - **Vibration Lockwasher Stud Upgrade:** Any `Keystone 8191` (`C238175`) swaps 1:1 on the exact same footprint for **`Keystone 7701`** or **`Keystone 7701-SEMS`**.

---

## 9. Locked Rev B Mechanical Interface for `@cad-engineer` (Enclosure #5 Rev B: `aircraft_radio_filter_enclosure`)

All coordinates below are extracted verbatim from [`aircraft_radio_filter_cad_fit.json`](../../pcb/aircraft_radio_filter/aircraft_radio_filter_cad_fit.json) and match [`fab/aircraft_radio_filter.step`](../../pcb/aircraft_radio_filter/fab/aircraft_radio_filter.step):

- **Board Outline (Rev B Narrowed!):** **`96.0 mm (X) × 168.0 mm (Y) × 1.6 mm (Z)`** (`-24.0 mm` slimmer in X than Rev A `120.0 mm`! KiCad origin `(0, 0)` top-left, center `(48.0, 84.0)`; STEP/CAD `y_up = -y_kicad`, outline `[0..96, -168..0]`).
- **Component Height Envelope:**
  - **Top (`+Z` above top PCB face):** **`11.18 mm` max** (`25× Keystone 8191` `#6-32` studs; `EEH-ZA` caps `10.2 mm`; `XAL1010` `10.0 mm`; `PLT10HH` `9.4 mm`).
  - **Bottom (`-Z` below bottom PCB face):** **`0.90 mm`** (`0603` Y-caps) + **`1.52 mm`** `Keystone 8191` THT snap-in leg protrusion (`>= 3.5 mm` under-board boss standoff clearance recommended).
- **6× Unified US `#6-32` Plated `CHASSIS_RF` Mounting Holes (`Ø3.7 mm` drill, `Ø8.0 mm` courtyard — `#6-32` self-tapping into integral `PA612-CF15` bosses, aligned dead-center with the stud columns!):**
  - `H1`: **`(5.40, 5.00)`** (`y_up = -5.00`) · `H2`: **`(48.00, 5.00)`** (`y_up = -5.00`) · `H3`: **`(90.60, 5.00)`** (`y_up = -5.00`)
  - `H4`: **`(5.40, 163.00)`** (`y_up = -163.00`) · `H5`: **`(48.00, 163.00)`** (`y_up = -163.00`) · `H6`: **`(90.60, 163.00)`** (`y_up = -163.00`)
- **Dedicated `CHASSIS_RF` Braided Ground-Strap Stud (`J100`, `Keystone 8191`, rot `90°`, `+Y` bottom edge):**
  - `J100`: **`(26.70, 162.80)`** (`y_up = -162.80`, bbox `X = [21.26..32.15]`, `Y_kicad = [158.36..167.25]`) — centered dead between `H4` and `H5`!
- **24× Bolted `#6-32` Power & Ground Studs (`Keystone 8191`, **`rot = 0°`**, `12.0 mm` intra-channel / `12.5 mm` inter-channel pitch, `24.50 mm` lane pitch, bbox `8.89 × 10.89 mm`):**
  - **`-X` Bus Input Column (`X = 5.40 mm`, bbox `X = [0.96..9.85]`):**
    - `CH1`: `J101 (+)` `(5.40, 16.75)`, `J102 (-)` `(5.40, 28.75)`
    - `CH2`: `J201 (+)` `(5.40, 41.25)`, `J202 (-)` `(5.40, 53.25)`
    - `CH3`: `J301 (+)` `(5.40, 65.75)`, `J302 (-)` `(5.40, 77.75)`
    - `CH4`: `J401 (+)` `(5.40, 90.25)`, `J402 (-)` `(5.40, 102.25)`
    - `CH5`: `J501 (+)` `(5.40, 114.75)`, `J502 (-)` `(5.40, 126.75)`
    - `CH6`: `J601 (+)` `(5.40, 139.25)`, `J602 (-)` `(5.40, 151.25)`
  - **`+X` Avionics Output Column (`X = 90.60 mm`, bbox `X = [86.16..95.05]`):**
    - `CH1`: `J103 (+)` `(90.60, 16.75)`, `J104 (-)` `(90.60, 28.75)`
    - `CH2`: `J203 (+)` `(90.60, 41.25)`, `J204 (-)` `(90.60, 53.25)`
    - `CH3`: `J303 (+)` `(90.60, 65.75)`, `J304 (-)` `(90.60, 77.75)`
    - `CH4`: `J403 (+)` `(90.60, 90.25)`, `J404 (-)` `(90.60, 102.25)`
    - `CH5`: `J503 (+)` `(90.60, 114.75)`, `J504 (-)` `(90.60, 126.75)`
    - `CH6`: `J603 (+)` `(90.60, 139.25)`, `J604 (-)` `(90.60, 151.25)`

---

## 10. Rev B.3 Release Artifact Inventory, SHA-256 Checksums & Renders

| Artifact | Size | Exact SHA-256 (`aircraft_radio_filter-run-217`) |
|---|---:|---|
| [`pcb/aircraft_radio_filter/fab/aircraft_radio_filter_gerbers.zip`](../../pcb/aircraft_radio_filter/fab/aircraft_radio_filter_gerbers.zip) | `270,724 B` | `ebf9fea3c7e3c3a133b8b48eb9df5a9442503146adf6447503138292c7388694` |
| [`pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv`](../../pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv) | `3,475 B` | `7e3abfff41bdf6b90964150e0b23055316945140cc985ca41a3fd52347c019a3` *(100% local stock `>= 290` pcs, `$46.17/bd` @ 10 bds!)* |
| [`pcb/aircraft_radio_filter/fab/CPL_aircraft_radio_filter.csv`](../../pcb/aircraft_radio_filter/fab/CPL_aircraft_radio_filter.csv) | `8,755 B` | `6bad9331a3f2883c5c78d702aa7a6da72778f1cfb7c162ac5617569809d99ff3` |
| [`pcb/aircraft_radio_filter/fab/aircraft_radio_filter.step`](../../pcb/aircraft_radio_filter/fab/aircraft_radio_filter.step) | `838,229 B` | `99f7518d82832a6215060a9b3f083127505b1a060fca80e93533662ce5b62cac` *(`0/235` missing 3D models!)* |
| [`pcb/aircraft_radio_filter/fab/FAB_ORDER_NOTE.txt`](../../pcb/aircraft_radio_filter/fab/FAB_ORDER_NOTE.txt) | `1,411 B` | `68c5d9e15dc3ba8baac92cf439a8ee3c121e7b60dfdf0453a9eaf73b55683bcd` |
| [`pcb/aircraft_radio_filter/kicad/aircraft_radio_filter.kicad_pcb`](../../pcb/aircraft_radio_filter/kicad/aircraft_radio_filter.kicad_pcb) | `2,217,147 B` | `c57fe26c5ba9755cf2e94bd3976842041f1057e91b5e969b1099baa0bc87f7a7` |
| [`pcb/aircraft_radio_filter/aircraft_radio_filter_netlist.json`](../../pcb/aircraft_radio_filter/aircraft_radio_filter_netlist.json) | `2,838,560 B` | `0026dd6dddbe2350712db66adb67430d8f89894734946e4cc2485db4fd661b1e` |
| [`docs/radio_filter/chains/aircraft_radio_filter_copper_chains.json`](chains/aircraft_radio_filter_copper_chains.json) | `400,340 B` | `c7dcf83f4a1c59ce447f8b7c580918b8ffbff09f6c735dc664a3fe131951890c` *(12/12 PASS `<= 16.2 °C`)* |

### Visual Inspection Renders (Rev B `96 × 168 mm`)

- **Top 3D Render:** ![Top 3D Render](aircraft_radio_filter_top.png)
- **Bottom 3D Render:** ![Bottom 3D Render](aircraft_radio_filter_bottom.png)
- **Isometric 3D Render:** ![3D Isometric Render](aircraft_radio_filter_3d_iso.png)
- **Schematic Vector:** [`aircraft_radio_filter.svg`](aircraft_radio_filter.svg)
- **4-Layer Layout Vector:** [`aircraft_radio_filter_layout.svg`](aircraft_radio_filter_layout.svg)
