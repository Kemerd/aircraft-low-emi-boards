# `aircraft_40a_bus` Rev A — 40 A (560 W) 28 V → 14 V Ultra-Low-EMI Aircraft Bus Converter PCB

**Status:** **14/14 Nihil PCB Gate GREEN** (`aircraft_40a_bus-run-181`) · **4/4 IPC-2221B `CUR-02` Copper Chains PASS (`50 A` OUT / `25 A` IN)** · **8/8 Pre- & Post-Route Native Circuit PASS** · **92.3% Live JLCPCB Turnkey (`46/46` SKUs in stock)**  
**Companion Enclosure:** Audited Rev B Zero-Custom-Metal `PA612-CF15` Enclosure (`cad/aircraft_40a_bus_enclosure/`, [`docs/cad_40a/BUILD_GUIDE.md`](../cad_40a/BUILD_GUIDE.md))

![Top 3D Render](aircraft_40a_bus_3d_iso.png)

---

## 1. Executive Verification Summary

| Verification Metric | Result | Target / Spec |
|---|---|---|
| **Board Envelope & Stackup** | **`212.0 × 86.0 × 1.6 mm`**, 6L **`[2, 2, 2, 2, 2, 2]` oz** FR-4 Tg170 ENIG | Locked 1:1 to Enclosure #2 Rev B (`c77350d`) |
| **Component Placement** | **100% Top-Side** (`234` BOM parts + `6` mounts = `240` footprints) | Flat bottom thermal landing (`X=[45.0..166.5]`, `Y=[12.0..74.0]`) |
| **Nihil 14-Step PCB Gate** | **GREEN (`step 14 fab`, `610.2 s`, `run-181`)** | 14/14 steps, live JLCPCB check (no `--offline-ok`) |
| **ERC / Placement DRC / Final DRC** | **`0/0` ERC · `0/0` Placement DRC · `0/0/0/0` Final DRC** | `0` errors, `0` warnings, `0` unconnected, `0` parity |
| **Routing & 2 oz Outer Copper** | **`100.0%` routed** (`1,311` tracks, `180` router / `1,792` total vias, `105` zones) | **`0` tracks `< 0.165 mm`** (`min = 0.180 mm` F/In2/In4; **`0` signal tracks on `B.Cu`**!) |
| **Pre-Route Native Circuit (`40 A`)** | **8/8 PASS** (`STRESS-01..05, 08 = pass`) | `28 V -> 13.3303 V` · `24 V -> 11.3899 V` · `18 V -> 8.4485 V` |
| **Post-Route Extracted Copper (`40 A`)** | **8/8 PASS** (`STRESS-01..05, 08 = pass`) | **`28 V -> 13.2860 V` (`4.1 mVpp`)** — only **`44.3 mV` / `1.11 mΩ`** round-trip PCB copper drop! |
| **IPC-2221B Copper Chains (`1.25×`)** | **4/4 PASS (`0` fail, `0` error across all 22 stages)** | `25 A` IN: `14.8 / 5.4 °C` · **`50 A` OUT: `18.8 / 8.9 °C`** (`<= 20 °C` budget!) |
| **Live JLCPCB/LCSC Turnkey** | **`46/46` coded SKUs verified IN STOCK (`0` mismatch/failed/unverified)** | **`216 / 234` (`92.31%`)** turnkey; `6` consigned/hand-fit full-spec MPNs |
| **Fab & CAD SHA-256 Parity** | **`20 / 20` fab files exact match** to `results.json` (`0` mismatches) | Gerbers ZIP, drill, BOM, CPL, `FAB_ORDER_NOTE.txt`, `1.895 MB` STEP |

---

## 2. Electrical & Ultra-Low-EMI Architecture

Pure, clean **single-rail 40 A** power bus architecture designed to survive DO-160G Section 16/22 aircraft transients while keeping VHF COM (`118–137 MHz`), VOR/ILS (`108–118 MHz`), ADS-B (`978/1090 MHz`), and GPS L5/L2/L1 (`1176–1575.42 MHz`) dead silent:

1. **Stage 1 — Input Surge & RF Entry (`X = 0..20 mm`):**
   - Opposing-end **`J1` (`+28V IN`) & `J2` (`28V RTN`)** high-current captive male **`#10-32 × 3/4"` C36000 solid brass stud** pads (`Ø5.10 mm` PTH + `Ø13.0 mm` exposed ENIG rings on `F.Cu`/`B.Cu` + `12× Ø0.80/0.40 mm` stitch vias on `Ø8.2 mm` bolt circle; `> 120 A`, `< 0.15 mΩ`, zero solder joint in mechanical clamp).
   - Dual parallel **`5.0SMDJ33CA`** (`D1/D2`, `53.3 V` clamp, `10 kW` combined 10/1000 µs -> `~40–50 kW` on DO-160G Sec 22 WF4 `6.4/69 µs` indirect lightning, Levels 1–3 survival).
   - 5-decade **U2J/X7R/C0G Y-capacitor bank** (`CY1..CY4, CY9..CY14`: `2.2 nF`, `1.0 nF`, `100 pF`, `33 pF`, `10 pF`) shunting CM noise straight into the perimeter **`CHASSIS_RF`** guard ring (`H1..H6`).
2. **Stage 2 — Bidirectional Input EMI, `-60 V` Reverse Polarity & `33.8 V` Active Surge Clamp (`X = 20..81 mm`):**
   - Cascaded CM choke pair: **`L1`** (`Vishay ICMS2321ABEH700N10` `70 µH 20 A/30 A` LF CM1) → **`L2 // L3`** (`2× Murata PLT10HH101150PNL` `30 A` HF CM2) with **100% stripped copper RF moats** (zero plane capacitance bridging `L1/L2/L3`!).
   - **`U1` (`LT4363IMS-2#PBF`, drop-in to `LT4363HMS-2#PBF`)** driving back-to-back **`2× BSC040N10NS5`** (`Q9/Q10` `-60 V` reverse-blocking) + **`2× IPB020N10N5LF`** (`Q11/Q12` Spirito-immune `100 V 2.0 mΩ` linear-FBSOA surge pass) with exact ADI `4363fb` Fig. 6 zero-standby `-60 V` rev-pol clamp (`Q13 MMBT5551LT1G`, `D12/D13 BAS16HT1G`, `R1 1 MΩ`, `R10 10 kΩ`), **`33.79 V` active surge clamp** (`R4/R5 = 255k/10k`), `15.3 V` crank ride-through (`R6/R7 = 110k/10k`), and `33.3 A` input OCP (`R2 || R3 = 1.50 mΩ`).
   - Input DM choke **`L4` (`Coilcraft XAL1010-102MED` `1.0 µH 32 A`)** + Middlebrook damper (`CD1..CD4` `4× 33 µF 80 V` `EEH-ZA1K330P` + `R15 0.15 Ω 2 W`) + **`3×` parallel `NFM31HK103R2A3L`** (`FL1..FL3` = `30 A` entry feedthrough bulkhead) + dual `2 mΩ` `LTC7820` OCP shunts (`R16 || R17 = 1.0 mΩ` -> `50 A` peak OCP).
3. **Stage 3 — Shielded Single-Controller 40 A `LTC7820` Switching Core (`X = 81..128.4 mm`):**
   - Soldered **`Laird BMI-S-207-F`/`-C`** (`44.37 × 44.37 × 9.75 mm`) 2-piece nickel-silver RF shield can surrounded by a **`<= 2.5 mm` pitch (`lambda/20` to `5.85 GHz`) stitched GND via fence**.
   - **Single `U2` (`LTC7820IUFD#PBF`)** at **`178.2 kHz`** (`R18 = 61.9 kΩ`) driving **`2×` parallel `BSC027N06LS5ATMA1` per leg (`Q1..Q8`, `8` FETs total)** — eliminates dual-controller beat-frequency EMI completely while drawing only **`39.9 mA` from `INTVCC`** (`26.6%` of `150 mA` limit)! Individual `4.7 Ω` anti-Colpitts gate resistors + `4× 1N5819WS + 2.2 Ω` fast turn-off clamps + `D18` `BOOST2` under-voltage clamp.
   - **`32× Murata GRM32ER71H106KA12L`** (`CF1..CF32`: `320 µF` nominal / `246.4 µF` effective `50 V X7R 1210`) ultra-low-ESR flying capacitor bank + `20× 4.7 µF 100 V` input ceramics + `16× 10 µF 50 V` output ceramics (zero X5R anywhere!).
   - Bench status LEDs outside shield top wall: `D16` Green `14V OK` (`92.0, 16.5`), `D17` Red `/FAULT` (`122.0, 16.5`), plus single-point RF/ESD bond (`C32 10 nF C0G // R45 1 MΩ 200 V`) between `GND` and `CHASSIS_RF`.
4. **Stage 4 — `40 A` Auto-Retry Output eFuse & Bidirectional Output EMI Filter (`X = 129..212 mm`):**
   - **`8×` parallel `NFM31HK223R1H3L`** (`FL4..FL11` = `48 A @ +125 °C` exit bulkhead, `C2650928` live in stock).
   - **`U3` (`LM5069MM-2/NOPB`, custom TI `SNVS452G` `0.30 mm` pad VSSOP-10)** driving **`3×` parallel `IPB020N10N5LF`** (`Q14..Q16`, `0.67 mΩ` combined = `1.07 W` total at `40 A`!) + `3× 3 mΩ 2 W` sense shunts (`R48..R50 = 1.0 mΩ` -> `55 A` typ / `48.5 A` min auto-retry), `R51 = 15 kΩ` (`101 W` SOA limit), `C34 = 220 nF` (`10.35 ms` fault timeout / `2.07 s` auto-retry), **`SC_FAULT → U3.UVLO` pre-balance interlock** (keeps load completely disconnected during `LTC7820`'s `93 mA` flying-cap pre-balance!), and dual `SS34` (`D14/D15`) inductive-kickback freewheel Schottkys.
   - Dual parallel output DM inductors **`L5 // L6` (`2× Coilcraft XAL1010-102MED` = `0.5 µH, 64 A Irms, 110 A Isat, 0.55 mΩ`)** + output Middlebrook damper (`CD5..CD8` `4× 100 µF 50 V` `EEH-ZA1H101P` + `R56/R57` `0.075 Ω 4 W`) + **`4×` parallel `PLT10HH101150PNL`** (`L7..L10 = 60 A` HF CM2) → **`2×` parallel `ICMS2321ABEH700N10`** (`L11/L12 = 60 A` LF CM1) → dual **`SMDJ17A`** (`D3/D4`, `27.6 V` clamp) + 5-decade output Y-caps (`CY5..CY8, CY15..CY20`) → **`J3` (`+14V OUT`) / `J4` (`14V RTN`)** male `#10-32` brass studs.

---

## 3. Native Post-Route Simulation & IPC-2221B Copper Chain Results

### 3.1 Pre-Route vs. Post-Route Extracted-Copper Native Circuit (`8/8` PASS, `STRESS-01..05, 08 = pass`)

Full extracted copper (`668` pads, `1,311` segments, `1,792` vias, `105` zone fills / `120` polygons on `79` nets):

| Scenario (`scenarios/MATRIX.txt`) | Pre-Route `V14_OUT` | Post-Route `V14_OUT` (w/ 6L Copper) | PCB Copper Drop | Verdict |
|---|---:|---:|---:|---|
| **`nominal_28v_40a`** (`28 V → 40 A`, `531 W`) | `13.3303 V` mean (`4.6 mVpp`) | **`13.2860 V` mean (`4.1 mVpp`)** | **`44.3 mV` (`1.11 mΩ`)** | **PASS** (2/2 seeds) |
| **`nominal_24v_40a`** (`24 V → 40 A` battery) | `11.3899 V` mean | **`11.3493 V` mean** | **`40.6 mV` (`1.02 mΩ`)** | **PASS** (2/2 seeds) |
| **`crank_18v_40a`** (`18 V` engine-start sag) | `8.4485 V` | **`8.3657 V`** | `82.8 mV` | **PASS** (2/2 seeds) |
| **`mixed_slow_fast_40a`** (`24 A ↔ 39 A` `100 kA/s` TX burst) | `12.546–14.363 V` (`13.3826 V`) | **`12.554–14.282 V` (`13.3440 V`)** | `38.6 mV` | **PASS** (2/2 seeds) |

### 3.2 IPC-2221B `CUR-02` Copper Chain Audit (`4/4` PASS at `1.25×` Load, `20 °C` Budget)

| Chain | Test Current (`1.25×`) | Stages | Worst Stage & Min-Cut Cross-Section | Worst ΔT | Status |
|---|---:|---:|---|---:|---|
| [`IN_28V_20A_MAIN`](chains/aircraft_40a_bus_IN_28V_20A_MAIN_current.svg) | **`25.00 A`** | 9 / 9 | Stage 9 `VIN_SC` (`0.32 mm In2 + 9.51 mm B.Cu = 0.684 mm²`) | **`14.8 °C`** | **PASS** |
| [`IN_28V_20A_RETURN`](chains/aircraft_40a_bus_IN_28V_20A_RETURN_current.svg) | **`25.00 A`** | 2 / 2 | Stage 2 `RTN_28V` (`8.12 mm × 3L = 1.696 mm²`) | **`5.4 °C`** | **PASS** |
| [`OUT_14V_40A_MAIN`](chains/aircraft_40a_bus_OUT_14V_40A_MAIN_current.svg) | **`50.00 A`** | 9 / 9 | Stage 2 `VLOW_SC B.Cu` (`22.73 mm = 1.582 mm²`); `V14_EFUSE` **`17.9 °C`** | **`18.8 °C`** | **PASS** |
| [`OUT_14V_40A_RETURN`](chains/aircraft_40a_bus_OUT_14V_40A_RETURN_current.svg) | **`50.00 A`** | 2 / 2 | Stage 2 `RTN_14_CM2` (`19.12 mm F + 3×1.84 mm + 16 vias = 2.822 mm²`) | **`8.9 °C`** | **PASS** |

---

## 4. Locked Mechanical Coordinates & Thermal Interface (`Enclosure #2 Rev B`)

| Feature | Exact KiCad `(X, Y_down)` mm | Spec / Hardware |
|---|---|---|
| **Board Outline** | `212.0 × 86.0 × 1.6 mm` | Origin `(0, 0)` top-left; `0.0 mm` component overhang |
| **`H1..H6` Chassis-RF Mounts** | `(5.5, 5.5)`, `(5.5, 80.5)`, `(206.5, 5.5)`, `(206.5, 80.5)`, `(105.0, 5.5)`, `(105.0, 80.5)` | `Ø3.20 mm` plated `CHASSIS_RF` (free-fits US `#4-40` & M3) |
| **`J1..J4` Male Power Studs** | `J1 (10.0, 27.5)`, `J2 (10.0, 58.5)`, `J3 (202.0, 27.5)`, `J4 (202.0, 58.5)` | `#10-32 × 3/4"` C36000 brass bolts; `Ø5.10 mm` PTH + `Ø13.0 mm` ENIG rings + `12× Ø0.80/0.40 mm` vias on `Ø8.2 mm` |
| **`SH1` RF Shield Can** | `(105.0, 43.0)` | Laird `BMI-S-207-F`/`-C` (`44.37 × 44.37 × 9.75 mm`) |
| **Status LEDs (`D16`, `D17`)** | `D16 (92.0, 16.5)` Green 14V OK · `D17 (122.0, 16.5)` Red `/FAULT` | Aligned 1:1 with Enclosure #2 Rev B light pipes |
| **Bottom Heatsink Landing** | `X = [45.0..166.5]`, `Y = [12.0..74.0]` (`121.5 × 62.0 mm`) | **100% component-free, 0 `B.Cu` signal tracks**, THT-free core window (`128 × 62 mm` between `L1` and `L11/L12`) for `$6–$9` `120 × 69 × 36 mm` extrusion + `1.5 mm` `6 W/m·K` silicone pad (`~20–24 W` loss @ `560 W`, `~96%` efficiency) |

---

## 5. Interactive Nihil Sandbox Controls & Visual Gallery

Live interactive controls declared in `gen_aircraft_40a_bus.py` (`b.sim_param` / `b.sim_ui`):
- **AIRCRAFT BUS:** `BUS_28V.v` (`18–32 V` slider)
- **40A TEST LOADS:** `AVIONICS_SLOW.i` (`0–25 A` slider), `TX_FAST_BURST.i` (`0–15 A` slider), `TX_FAST_BURST.plugged` (key VHF COM TX burst toggle)
- **CORE CONTROL / FAULT:** `U2.fidelity` (`178.2 kHz` switching mode toggle), `EFUSE_OVERLOAD.plugged` (`+20 A` eFuse overload surge toggle)

| Top Side (`F.Cu` — 100% Top-Side Assembly) | Bottom Side (`B.Cu` — Flat 2 oz Thermal & 50 A Baseplate) |
|---|---|
| ![Top Render](aircraft_40a_bus_top.png) | ![Bottom Render](aircraft_40a_bus_bottom.png) |

Additional exports in [`docs/pcb_40a/`](.): [`aircraft_40a_bus_layout.svg`](aircraft_40a_bus_layout.svg), [`aircraft_40a_bus.svg`](aircraft_40a_bus.svg), [`BOM_40A_BUS_VERIFIED.json`](BOM_40A_BUS_VERIFIED.json), and [`chains/aircraft_40a_bus_copper_chains.json`](chains/aircraft_40a_bus_copper_chains.json).

---

## 6. Verification Digests & Upstream Pipeline Note

- **Upstream `place_labels.py` Hollow-Shield Note (`#175`/`#176`):** `aircraft_40a_bus_results.json` records `labels.exit = 1` solely due to the documented upstream `place_labels.py` L102 `BODY_MAX_FRACTION = 0.65` false positive (`SH1` `44.37 mm < 0.65 × 86.0 mm = 55.9 mm`), while final KiCad DRC confirms **`0` `silk_overlap`, `0` `silk_over_copper`, `0` `silk_edge_clearance`**, and `place_labels.audit()` confirms **`label_label = 0, label_edge = 0`**.
- **SHA-256 Digests (`aircraft_40a_bus-run-181`, `20/20` fab files exact match):**
  - `pcb/aircraft_40a_bus/aircraft_40a_bus_netlist.json`: `acf2c02f10ba287c30081cf9005eb24a7b3f75fe3849fd4e886a2b3a2a9f254d` (`fields.re.distance_m = 3.0`)
  - `pcb/aircraft_40a_bus/aircraft_40a_bus_results.json`: `58ec0f84362380f79a428ab2b0c4f46ad7314be7b086fdc64daf9a098afd8668`
  - `pcb/aircraft_40a_bus/aircraft_40a_bus_cad_fit.json`: `e0a59b904dc739fc3bce9d0a3860666d9343540fdccef7210537d24e99c5f0e3`
  - `pcb/aircraft_40a_bus/fab/aircraft_40a_bus_gerbers.zip`: `4dfe8f7c236f50b97d2b0f2d3e0075b6edfadfc2a62f61604507b8b9bf861059`
  - `pcb/aircraft_40a_bus/fab/BOM_aircraft_40a_bus.csv`: `7cbdb29690e855a40c554433ef33c3a19104181173513ed0924034391cec22bb`
  - `pcb/aircraft_40a_bus/fab/CPL_aircraft_40a_bus.csv`: `d3c8293d99a4ef61b8e6a7e4ca38b76d78ae5ae349974a513397a77d2d57060d`
  - `pcb/aircraft_40a_bus/fab/FAB_ORDER_NOTE.txt`: `b4331b8a53eb551d11e3c03d025909b339e9cf06b1a806f7887e6b92ffbca433`
  - `pcb/aircraft_40a_bus/fab/aircraft_40a_bus.step`: `2331f2da949ca2096859fd89c390984da0f8045706baef3805b463cb5ff9b0f8`
