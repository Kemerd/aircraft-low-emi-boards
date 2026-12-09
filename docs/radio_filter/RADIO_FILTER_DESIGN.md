# `aircraft_radio_filter` Rev B.2 — Slim 96 × 168 mm Universal 11–33 VDC 6-Channel Avionics RF Firewall Design & Fabrication Guide

**Board ID:** `aircraft_radio_filter` (**Rev B.2**, Priority #4)  
**Author:** Companion Hardware & PCB Engineer (`@usb-designer`)  
**Architecture Baseline:** [`ARCHITECTURE_RADIO_FILTER.md`](ARCHITECTURE_RADIO_FILTER.md) (`EMF-ARCH-RF-001`) & [`BOM_RADIO_FILTER.json`](BOM_RADIO_FILTER.json) (`@researcher`)  
**Gate Run:** **`aircraft_radio_filter-run-199`** — **14/14 GREEN** (`132.8 s`, KiCad `10.0.6`, Nihil `0.7.8`, frozen-route bit-for-bit identical copper & CPL vs Rev B `1ba0f9a`; `#249` JLCPCB-neutral silkscreen; **`#278` `100.0%` JLCPCB LCSC turnkey via unified `12× PLT10HH401100PNL` / `LCSC C907935`**)  
**Copper-Chain Audit:** **`12 / 12` PASS** (`0` fail, `0` error — worst cut **`13.7 °C`** @ `12.5 A` CH1/CH2, **`10.5 °C`** @ `10.0 A` CH3–CH6 vs `20.0 °C` budget, 100% unchanged)  
**Target Avionics:** Garmin GTN 650 / 650Xi, GTR 205 / 205X / GNC 215, GTX 345 / 335 / GNX 375 ADS-B Transponder, GPS 175, GMA 245, G3X — or any 6 independent 14 V / 28 V aircraft avionics loads (`11–33 VDC`, zero jumpers).

---

## 1. Rev B / Rev B.1 Upgrades & Gate Verification Matrix

**Rev B / Rev B.1 Engineering Highlights (vs. Rev A `0de4ce5`):**
1. **`24.0 mm` (`-20.0%`) Narrower PCB Footprint (`120.0 × 168.0 mm` → `96.0 × 168.0 × 1.6 mm`):** Rotated all `24×` `#6-32` power/ground studs (`Keystone 8191`) to `rot=0°` (aligning the `5.0 mm` drill pitch in X and centering `H1/H4` & `H3/H6` directly on the stud columns at `X = 5.4 / 90.6 mm`), vertically stacked the bus-side `1210` DM ceramic bank (`-5.4 mm`), and reclaimed the output choke-to-stud bay while keeping **100% of full-spec components untouched** and **strict RF isolation across both `L1` and `L2`**.
2. **Full 5-Band Garmin Avionics RF Retune (`#218` / `#219` / `#243` / `#244`, Rev B.1):** Retuned all 5 staggered port Y-caps to **`10 nF` (`CC1206KKX7RBBB103`, `C106242`, `500 V`) // `1.5 nF` (`CC1206KKX7RBBB152`, `C107187`, `500 V`) // `33 pF` (`GCM1885C2A330JA16D`, `C126578`, `100 V C0G`) // `15 pF` (`GCM1885C2A150JA16D`, `C388905`, `100 V C0G`) // `8.2 pF` (`GQM1875C2E8R2CB12D`, `C3874850`, `250 V` High-Q RF `C0G`)** — aligning series SRF peaks squarely onto **VHF COM (`129.9 MHz`, `150 dB` min / `186 dB` peak)**, **ADS-B `1090 MHz` (`150–160 dB`, `+82 dB` gain!)**, **GPS L1 (`85–116 dB`)**, and **`2.4 GHz` (`89–100 dB`, `+13 dB` gain!)**, raising **ILS GS to `113.7 dB` (`+5 dB`)**, while pushing every parallel anti-resonance dip cleanly into unused non-aviation gaps (`97.7 MHz` FM, `~680 MHz`, `~1350 MHz`, `~2000 MHz`) with `> 40 dB` everywhere across `0.55–0.85 nH` ESL!
3. **`-3.7 °C` Cooler High-Current Copper (`17.4 °C` → `13.7 °C` @ `12.5 A`):** Flipped bidirectional `D1..D6` (`5.0SMDJ33CA`) to `rot=270°` so Pad 1 (`IN_P`) sits inside `IN_P` and Pad 2 (`IN_N`) sits inside `IN_N`, eliminating opposite-net cutouts and slashing `CH1_IN_P` rise from `17.4 °C` → **`5.7 °C` (`6.91 mm` unbroken 2 oz copper)**!
4. **Batch-Production Deep-Stock Damper (`#165`):** Upgraded `R*01/R*02` from low-stock (`11` pcs) `C21097` to **`11,492`-pc FOJAN `FRL2512FR470TS` (`C2934368`, `0.47 Ω, 1 W, ±1%, 500 V, ±300 ppm/°C`)**.
5. **`100.0%` JLCPCB LCSC Turnkey CM-Choke Unification (`#278`, Rev B.2):** Unified `L101, L102, L201, L202` (CH1/CH2) from Mouser-only `PLT10HH101150PNL` → **`Murata PLT10HH401100PNL` (`LCSC C907935`, exact same `12.9 × 6.6 × 9.4 mm` footprint, `10 A`, `3.3 mΩ` typ / `4.1 mΩ` max, `400 Ω @ 10 MHz` / `950 Ω @ 100 MHz`)** — eliminating all 4 hand-fit chokes (`235 / 235 = 100.0%` LCSC turnkey, `~$28/board` cheaper!), boosting CH1/CH2 VHF CM impedance `4×`, with **zero copper, CPL, or enclosure change**!

| Verification Gate (`aircraft_radio_filter-run-199`) | Metric / Criterion | Measured Result | Verdict |
|---|---|---|---|
| **Nihil Full PCB Gate (`nihil gate pcb`)** | All 14 pipeline steps | **14 / 14 GREEN** (`132.8 s`, frozen route vs `1ba0f9a`) | **PASS** |
| **Schematic ERC (`kicad-cli sch erc`)** | `0` errors, `0` warnings | **`0` errors, `0` warnings** (`243` symbols, `62` nets) | **PASS** |
| **Placement DRC** | `0` errors, `0` warnings, `0.0 mm` overhang | **`0` errors, `0` warnings, `0` parity, `0.0 mm` overhang** | **PASS** |
| **Automated Routing (`negotiated`)** | `100%` routed, `0` conflicts | **`100.0%`** (`204` tracks, `104` router + `325` stitch = **`429` vias**, `70` copper zones, **`0` inner-layer tracks**) | **PASS** |
| **Outer-Layer 2 oz Copper Width Audit** | JLCPCB 2 oz min `0.165 mm` | **Min outer width = `0.70 mm`** (`4.24×` fab minimum; `F.Cu = 1.00 mm`, `B.Cu = 0.70–2.00 mm`) | **PASS** |
| **Final Fabrication DRC (`drc_final.json`)** | `0` errors, `0` warnings, `0` unconnected, `0` parity | **`0` errors, `0` warnings, `0` unconnected, `0` parity** | **PASS** |
| **Silkscreen & Stage Labels** | `0` overlaps, `0` unplaced | **`0` overlaps** (`label_label/pad/body/edge = 0`), `no slot []`, stages exit `0`; `0` compliance hits | **PASS** |
| **Galvanic Ground-Loop Audit** | Zero DC ties between `CH1..CH6` or to `CHASSIS_RF` | **`0` violations** across all `241` PCB footprints | **PASS** |
| **Pre-Route Circuit Sim (Step 2)** | `4` scenarios × `2` seeds + `STRESS-01..05, 08` | **`8 / 8` PASS**, all evaluated `STRESS` rules **PASS** | **PASS** |
| **Post-Route Circuit Sim (Step 12)** | Extracted copper resistance + parasitics (`4 × 2`) | **`8 / 8` PASS**, `CH1 @ 16 W TX = 13.8489 V`, `CH1 @ 10 A = 13.7365 V` | **PASS** |
| **IPC-2221B Copper-Chain Audit (`pcb current`)** | `12` high-current chains @ `1.25×` (`12.5 A` / `10.0 A`), `<= 20 °C` | **`12 / 12` PASS** (`0` fail, `0` error; worst **`13.7 °C`** CH1/2, **`10.5 °C`** CH3–6) | **PASS** |
| **Live JLCPCB / LCSC Distributor Check** | Live stock, MPN, package & electrical verification | **`15 / 15` verified**, `0` mismatch, `0` failed, **`235 / 235` (`100.0%`) LCSC turnkey** | **PASS** |
| **Release Artifacts (`fab/` + STEP)** | Gerbers ZIP, BOM CSV, CPL CSV, STEP, `FAB_ORDER_NOTE.txt` | All generated, verified, and SHA-256 locked (CPL bit-for-bit identical!) | **PASS** |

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

## 3. Complete Live-Verified Rev B.2 Bill of Materials (`100.0%` JLCPCB LCSC Turnkey)

All `15` unique MPNs (`235` assembled components + `6` non-BOM plated mounting holes `H1..H6` = `241` PCB footprints) match [`pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv`](../../pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv) 1:1. **`15 / 15` BOM lines (`235 / 235` parts = `100.0%`)** carry live-verified LCSC codes (`0` mismatch, `0` failed, `0` unverified, **zero hand-fit parts**!).

| # | MPN | Manufacturer | LCSC Code | Qty | Package / Footprint | Function & Spec | Sourcing Mode |
|---|---|---|---|---:|---|---|---|
| 1 | **`PLT10HH401100PNL`** | Murata | **`C907935`** | **12** | `Murata_PLT10HH_CMChoke` (`12.9×6.6×9.4 mm`) | Unified CH1–CH6 Dual-Stage High-Z CM Choke (`400 Ω @ 10 MHz`, `950 Ω @ 100 MHz`, `10 A`, `3.3 mΩ` typ / `4.1 mΩ` max, `100 V`) | **JLCPCB Live Verified** *(Unified `#278`; Volume: Mouser/Global reel)* |
| 3 | **`XAL1010-102MED`** | Coilcraft | **`C3911537`** | **2** | `L_Coilcraft_XAL1010-XXX` (`11.3×10.0×10.0 mm`) | CH1/CH2 DM Inductor (`1.0 µH`, `32 A`, `55 A Isat`, `1.10 mΩ`) | **JLCPCB Live Verified** *(Volume: Coilcraft Direct `$1.46–$2.80`)* |
| 4 | **`XAL7070-222MEC`** | Coilcraft | **`C3911470`** | **4** | `L_Coilcraft_XAL7070-XXX` (`7.5×7.2×7.0 mm`) | CH3–CH6 DM Inductor (`2.2 µH`, `13.2 A`, `19.6 A Isat`, `6.33 mΩ`) | **JLCPCB Live Verified** *(Volume: Coilcraft Direct `$0.87–$1.90`)* |
| 5 | **`8191`** | Keystone | **`C238175`** | **25** | `Keystone_8191_6-32_15A_ScrewStud` (`7.87×7.87×11.18 mm`) | `24×` US `#6-32` `15 A` Power/GND Studs + `1×` `J100` `CHASSIS_RF` Braid Stud *(Pin-compat w/ `7701` / `7701-SEMS`)* | **JLCPCB Live Verified** |
| 6 | **`NFM31KC153R2A3L`** | Murata | **`C2650927`** | **16** | `Murata_NFM31KC_1206_3Term` (`1206` 3-Term) | Center 3-Terminal Bulkhead Feedthrough Cap (`15 nF`, `100 V`, `10 A`) | **JLCPCB Live Verified** |
| 7 | **`5.0SMDJ33CA`** | Littelfuse / Brightking | **`C113666`** | **6** | `D_SMC` (`DO-214AB`) | **Variant A (Universal `11–33 VDC`)** Bidirectional `5 kW` TVS (`±33 V` standoff, `±53.3 V` clamp). *Variant B 14V-only drop-in: `5.0SMDJ18CA` (`C522676`, `±29.2 V` clamp).* | **JLCPCB Live Verified** |
| 8 | **`EEHZA1K330P`** | Panasonic | **`C128469`** | **8** | `CP_Elec_8x10.5` (`Ø8.0×10.2 mm`) | Middlebrook Damping Hybrid Polymer Cap (`33 µF`, `80 V`, `36 mΩ` ESR, AEC-Q200) | **JLCPCB Live Verified** |
| 9 | **`FRL2512FR470TS`** | FOJAN | **`C2934368`** | **8** | `R_2512_6332Metric` | Middlebrook Damping Resistor (`0.47 Ω`, `1 W`, `1%`, `500 V`, `±300 ppm/°C`, `11.4k` stock — `2//` = `0.235 Ω` on CH1/2, `1×` on CH3–6) | **JLCPCB Live Verified** |
| 10 | **`CGA6M3X7S2A475KT0Y0N`** | TDK | **`C329955`** | **28** | `C_1210_3225Metric` | DM Ceramic Bypass Bank (`4.7 µF`, `100 V`, `X7S`, AEC-Q200, `>= 3.03×` derated @ `33 V`) | **JLCPCB Live Verified** |
| 11 | **`C1206N103J101T`** | Walsin | **`C105968`** | **6** | `C_1206_3216Metric` | Radio-Side Differential VHF Bypass (`10 nF`, `100 V`, `C0G/NP0`, `5%`) | **JLCPCB Live Verified** |
| 12 | **`CC1206KKX7RBBB103`** | YAGEO | **`C106242`** | **24** | `C_1206_3216Metric` (`F.Cu`) | **Rev B Retuned** Port Y-Cap Decade 1 (`10 nF`, `500 V`, `X7R` — shifts pole to `97.7 MHz` FM band!) | **JLCPCB Live Verified** |
| 13 | **`CC1206KKX7RBBB152`** | YAGEO | **`C107187`** | **24** | `C_1206_3216Metric` (`F.Cu`) | **Rev B Retuned** Port Y-Cap Decade 2 (`1.5 nF`, `500 V`, `X7R` — `129.9 MHz` dead-center VHF COM peak!) | **JLCPCB Live Verified** |
| 14 | **`GCM1885C2A330JA16D`** | Murata | **`C126578`** | **24** | `C_0603_1608Metric` (`B.Cu`) | **Rev B.1 Retuned** Port Y-Cap Decade 3 (`33 pF`, `100 V`, `C0G` — ADS-B `978/1090 MHz` peak & ILS GS `113.7 dB`!) | **JLCPCB Live Verified** |
| 15 | **`GCM1885C2A150JA16D`** | Murata | **`C388905`** | **24** | `C_0603_1608Metric` (`B.Cu`) | **Rev B.1 Retuned** Port Y-Cap Decade 4 (`15 pF`, `100 V`, `C0G` — WAAS GPS L1 `1575.42 MHz` peak!) | **JLCPCB Live Verified** |
| 16 | **`GQM1875C2E8R2CB12D`** | Murata | **`C3874850`** | **24** | `C_0603_1608Metric` (`B.Cu`) | **Rev B.1 Retuned** Port Y-Cap Decade 5 (`8.2 pF`, `250 V`, High-Q RF `C0G` — `2.4 GHz` BT/Wi-Fi peak!) | **JLCPCB Live Verified** |
| — | **Total Assembled BOM** | **15 Unique MPNs** | **`15 / 15` Turnkey** | **235** | *+ `6×` `#6-32` holes = `241` PCB footprints* | **`235 / 235` (`100.0%`) JLCPCB LCSC Turnkey** · Zero hand-fit parts! | **VERIFIED** |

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
| `ch1_com1_10a_power` | `10 A` / **`12.50 A`** | Stage 4: `CH1_DMP_F.Cu` (`IN_P = 6.91 mm, 5.7 °C`!) | `4.13 mm` / `0.2873` | `0.2249` | **`13.4 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch1_com1_10a_power_current.svg) |
| `ch1_com1_10a_return` | `10 A` / **`12.50 A`** | Stage 2: `CH1_FTN_F.Cu` (`IN_N = 6.04 mm, 7.1 °C`!) | `4.07 mm` / `0.2833` | `0.2249` | **`13.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch1_com1_10a_return_current.svg) |
| `ch2_com2_10a_power` | `10 A` / **`12.50 A`** | Stage 4: `CH2_DMP_F.Cu` (`IN_P = 5.85 mm, 7.5 °C`) | `4.13 mm` / `0.2873` | `0.2249` | **`13.4 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch2_com2_10a_power_current.svg) |
| `ch2_com2_10a_return` | `10 A` / **`12.50 A`** | Stage 2: `CH2_FTN_F.Cu` (`IN_N = 5.90 mm, 7.4 °C`) | `4.07 mm` / `0.2833` | `0.2249` | **`13.7 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch2_com2_10a_return_current.svg) |
| `ch3_gps_8a_power` | `8 A` / **`10.00 A`** | Stage 2: `CH3_S1P_F.Cu` (`IN_P = 6.02 mm, 4.3 °C`) | `3.74 mm` / `0.2604` | `0.1653` | **`9.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch3_gps_8a_power_current.svg) |
| `ch3_gps_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH3_FTN_F.Cu` (`IN_N = 6.05 mm, 4.3 °C`) | `3.51 mm` / `0.2440` | `0.1653` | **`10.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch3_gps_8a_return_current.svg) |
| `ch4_vloc_8a_power` | `8 A` / **`10.00 A`** | Stage 2: `CH4_S1P_F.Cu` (`IN_P = 6.00 mm, 4.4 °C`) | `3.74 mm` / `0.2604` | `0.1653` | **`9.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch4_vloc_8a_power_current.svg) |
| `ch4_vloc_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH4_FTN_F.Cu` (`IN_N = 6.91 mm, 3.4 °C`) | `3.51 mm` / `0.2440` | `0.1653` | **`10.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch4_vloc_8a_return_current.svg) |
| `ch5_adsb_8a_power` | `8 A` / **`10.00 A`** | Stage 2: `CH5_S1P_F.Cu` (`IN_P = 5.87 mm, 4.5 °C`) | `3.74 mm` / `0.2604` | `0.1653` | **`9.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch5_adsb_8a_power_current.svg) |
| `ch5_adsb_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH5_FTN_F.Cu` (`IN_N = 6.02 mm, 4.3 °C`) | `3.51 mm` / `0.2440` | `0.1653` | **`10.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch5_adsb_8a_return_current.svg) |
| `ch6_aux_8a_power` | `8 A` / **`10.00 A`** | Stage 2: `CH6_S1P_F.Cu` (`IN_P = 6.02 mm, 4.3 °C`) | `3.74 mm` / `0.2604` | `0.1653` | **`9.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch6_aux_8a_power_current.svg) |
| `ch6_aux_8a_return` | `8 A` / **`10.00 A`** | Stage 2: `CH6_FTN_F.Cu` (`IN_N = 5.79 mm, 4.6 °C`) | `3.51 mm` / `0.2440` | `0.1653` | **`10.5 °C`** (`<= 20 °C`) | **PASS** · [SVG](chains/aircraft_radio_filter_ch6_aux_8a_return_current.svg) |

Full JSON report: [`chains/aircraft_radio_filter_copper_chains.json`](chains/aircraft_radio_filter_copper_chains.json) (`SHA-256: 383d60192664d02392e3da58a70f25d32dd69ce32645f024fb20d1edba9094b9`).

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

## 10. Rev B.2 Release Artifact Inventory, SHA-256 Checksums & Renders

| Artifact | Size | Exact SHA-256 (`aircraft_radio_filter-run-199`) |
|---|---:|---|
| [`pcb/aircraft_radio_filter/fab/aircraft_radio_filter_gerbers.zip`](../../pcb/aircraft_radio_filter/fab/aircraft_radio_filter_gerbers.zip) | `287,089 B` | `f067459331837ec1ce99665f9a8e5409a7440145eef56f62e8cc9f63849f5758` |
| [`pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv`](../../pcb/aircraft_radio_filter/fab/BOM_aircraft_radio_filter.csv) | `3,415 B` | `b3b28e6523bcd876073f5602a7bc0c1607d33284d2c4b32f6d95530303d062c8` *(100% LCSC turnkey!)* |
| [`pcb/aircraft_radio_filter/fab/CPL_aircraft_radio_filter.csv`](../../pcb/aircraft_radio_filter/fab/CPL_aircraft_radio_filter.csv) | `8,739 B` | `da1279c6566676db67a3679b3cf14cb0ee76e6426c97cfcb942726918ef5b4c7` *(100% bit-for-bit identical to Rev B `1ba0f9a`!)* |
| [`pcb/aircraft_radio_filter/fab/aircraft_radio_filter.step`](../../pcb/aircraft_radio_filter/fab/aircraft_radio_filter.step) | `782,892 B` | `ddea1a8f1a60a062010fc5a403cdd4554c532761765f50beea052f4452a01b4d` |
| [`pcb/aircraft_radio_filter/fab/FAB_ORDER_NOTE.txt`](../../pcb/aircraft_radio_filter/fab/FAB_ORDER_NOTE.txt) | `1,409 B` | `c7837f3280c4f8bb9141b0aac1836460d57a1bdc16613f1f9280e99e0d63ee8d` *(100% bit-for-bit identical to Rev B `1ba0f9a`!)* |
| [`pcb/aircraft_radio_filter/aircraft_radio_filter_netlist.json`](../../pcb/aircraft_radio_filter/aircraft_radio_filter_netlist.json) | `2,990,427 B` | `6530eacd7e6353355f187dce8d43da7c880986037215d31959a8c4352400da9c` |
| [`docs/radio_filter/chains/aircraft_radio_filter_copper_chains.json`](chains/aircraft_radio_filter_copper_chains.json) | `402,658 B` | *(12/12 PASS unchanged `<= 13.7 °C`)* |

### Visual Inspection Renders (Rev B `96 × 168 mm`)

- **Top 3D Render:** ![Top 3D Render](aircraft_radio_filter_top.png)
- **Bottom 3D Render:** ![Bottom 3D Render](aircraft_radio_filter_bottom.png)
- **Isometric 3D Render:** ![3D Isometric Render](aircraft_radio_filter_3d_iso.png)
- **Schematic Vector:** [`aircraft_radio_filter.svg`](aircraft_radio_filter.svg)
- **4-Layer Layout Vector:** [`aircraft_radio_filter_layout.svg`](aircraft_radio_filter_layout.svg)
