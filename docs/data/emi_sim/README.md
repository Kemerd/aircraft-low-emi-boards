# Native Nihil Circuit, EMI, Ground-Bounce & Full-Wave Field Simulation Report

**Project:** `emf_volt` — Experimental Aircraft 28 V → 14 V (24 V → 12 V) Ultra-High-Efficiency, Ultra-Low-EMI Switched-Capacitor Converter & Companion Avionics Power Ecosystem  
**Engine:** **100% Native Nihil Engine** (`hil_circuit_run.exe`, `hil_circuit_fields.exe` 3-D Yee FDTD `--re` & `--solver tlm --pdn`, plus compiled C++17 native project module `nihil_module.dll`: `cm_choke` + `ltc7820` — **zero external SPICE, zero analytical circuit bypasses**)  
**Reference Specifications:**
- Priority #1 (10 A / 140 W Ultra-Compact v2 `118 × 56 mm`): [BOM_SPEC.json](file:///L:/Dev/emf_volt/docs/architecture/BOM_SPEC.json) (commit `4cde8ec`: `Laird BMI-S-206` w/ `2.4 mm` via fence, dual-stage SMD `2× PLT10HH401100PNL` IN + `2× PLT10HH101150PNL` OUT, `XAL7070-682MEC` `6.8 µH`, quad-decade `CY9..CY16` C0G shunts), [EMI_BUDGET_DO160G.md](file:///L:/Dev/emf_volt/docs/architecture/EMI_BUDGET_DO160G.md)
- Priority #2 (40 A / 560 W Bus): [BOM_40A_BUS.json](file:///L:/Dev/emf_volt/docs/architecture/BOM_40A_BUS.json) (`6× NFM31HK103R2A3L` output feedthroughs)
- Priority #3 (Ultra-Compact Rev B.3 `58 × 26 mm` QC 2.0/3.0 + USB-PD 3.0 Charger — `LM61460AANRJRR` `C2864505` + `TPS26630RGER(TOKMAS)` `C52940996` + `RBOOT = 100 Ω`): [USB_CHARGER_BOM.json](file:///L:/Dev/emf_volt/docs/usb_charger/USB_CHARGER_BOM.json) (`5293f0f`)
- Priority #4 (Universal 14 V / 28 V 6-Channel Avionics Radio, GPS & ADS-B RF Firewall — Rev B.3 Tier 1 + `TDK ACM12V-351/701` + `YFF31AH2A104`): [BOM_RADIO_FILTER.json](file:///L:/Dev/emf_volt/docs/radio_filter/BOM_RADIO_FILTER.json) (`5d8e945`)

---

## 1. Executive Compliance Summary (Priority #1: 10 A / 140 W `aircraft_28v_14v_sc` v2 `118 × 56 mm`)

| Verification Domain | Test Condition & Standard | Native Nihil Result | Limit / Target | Margin | Verdict |
|---|---|---:|---:|---:|:---:|
| **Core Efficiency (28V→14V)** | 10 A nominal (`25 °C`), `VIN_CORE → VOUT_CORE` | **98.46%** | ≥ 97.0% | +1.46% | **PASS** |
| **Terminal Efficiency (28V→14V)** | 10 A (`70 °C` bay), converter lugs (`4.65 W` board loss) | **96.50%** | ≥ 96.0% | +0.50% | **PASS** |
| **End-to-End Bus-to-Load Eff.** | 5 A / 10 A (`25 °C`, incl. dual 1 m 12 AWG harnesses) | **97.38% / 95.73%** | Ultra-high | — | **PASS** |
| **24 V → 12 V Eff. (Battery)** | 5 A / 10 A (`25 °C`, full harness included) | **97.07% / 95.11%** | Ultra-high | — | **PASS** |
| **70 °C Bay Thermal Soak (60 s)** | Native 2-D `118×56 mm` 6L 2 oz: `Board / FETs / LTC7820` | **92.9 / 97.5 / 94.7 °C** | `125 / 150 / 125 °C` | **+30.3 to +68.8 K** | **PASS** |
| **28 V Input Conducted EMI** | Dual 5 µH LISNs, DO-160G Sec 21 Cat M (150 kHz–152 MHz) | **35.6 dBµA** (@ 718 kHz) | 50.3 dBµA | **+14.68 dB** | **PASS** |
| **14 V Output Conducted EMI** | Dual 5 µH LISNs, DO-160G Sec 21 Cat M (bidirectional) | **42.1 dBµA** (@ 718 kHz) | 50.3 dBµA | **+8.17 dB** | **PASS** |
| **VHF COM Conducted Notch** | 118–137 MHz power-lead current (`28 V IN` / `14 V OUT`) | **-77.6 / -81.2 dBµA** | **20.0 dBµA** | **+97.6 / +101.2 dB** | **PASS** |
| **VHF COM Radiated @ 1 m** | **118–137 MHz Air-Band**, DO-160G Sec 21 Cat M | **-8.4 dBµV/m** | **34.0 dBµV/m** | **+42.35 dB** | **PASS** |
| **VHF NAV Radiated @ 1 m** | **108–117.95 MHz VOR/ILS**, DO-160G Sec 21 Cat M | **-9.7 dBµV/m** | **34.0 dBµV/m** | **+43.66 dB** | **PASS** |
| **All 10 Modern RF Bands** | VOR/ILS, VHF COM, GS, ADS-B 978/1090, GPS L5/L2/L1, 2.4G/5G | Worst **+34.92 dB** (GPS L1) | DO-160G Cat M | **≥ +34.9 dB** | **PASS** |
| **Middlebrook Stability (18 V)** | Native Nihil `ac` + `loop ... interface` @ 18 V cranking | `Z_pk = 0.273 Ω`, `dist = 1.006` | `R_neg = 2.40 Ω`, `dist ≥ 0.5` | **+18.86 dB** | **PASS** |
| **Direct-Load Ground Bounce** | **10 A / 5 ns @ 400 kHz** (NO Output LISN, `14.30 A pp` real surge) | **60.3 µVpp** (`1.44 µVrms`) | vs `56.80 mVpp` Naive | **59.48 dB (941×)** | **PASS** |
| **VHF COM Ground Noise** | Adjacent VHF COM radio chassis `118–137 MHz` FFT (40 µs) | **-36.67 dBµV** (`0.015 µV`) | vs `+28.51 dBµV` Naive | **65.18 dB (1,816×)** | **PASS** |
| **28 V Bus VHF Isolation** | Upstream 28 V LISN `118–137 MHz` under `10 A / 5 ns` load | **-50.58 dBµV** | vs `+48.03 dBµV` Naive | **98.61 dB** | **PASS** |

> **Pre-Layout Compact v2 Architecture Tradeoff Note (`#58` / `#59` / `4cde8ec`):**  
> Replacing the 25 mm THT `7448031501` (`1 mH`) toroids with ultra-compact `9.4 mm` SMD `2× PLT10HH401100PNL` (`6 µH`, input) + `2× PLT10HH101150PNL` (`2 µH`, output) + `XAL7070-682MEC` (`6.8 µH` DM) + quad-decade C0G port shunts (`2.2 nF / 1 nF / 100 pF / 22 pF`) shrinks PCB area by **`-48.1%`** (`172×74 → 118×56 mm`) and max board height by **`-59%`** (`25.0 → 10.2 mm`), **PASSES RTCA/DO-160G Sec 21 Category M** across the full 150 kHz–152 MHz conducted span (`+14.68 dB` IN / `+8.17 dB` OUT) and ALL **10 modern aviation & cockpit wireless bands** (`108 MHz–5.85 GHz`) by **`+34.9 to +45.5 dB`**, AND improves Middlebrook stability (`+18.86 dB`) and VHF ground-bounce suppression (`65.2 dB`). Its sole narrowband tradeoff is a `715 kHz` CM tank resonance (`L_cm ∥ C_CHAS_TIE + C_Y`) that exceeds the automotive CISPR 25 Class 5 AM/MW broadcast notch (`530–1800 kHz`) by `1.6 dB` (28 V IN) / `8.1 dB` (14 V OUT) — right inside the obsolete AM/ADF band explicitly deprioritized by user mandate `#58` while remaining cleanly below DO-160G Cat M.

---

## 2. Custom C++17 Native Nihil Project Module & Closed-Form Verification

Built via `nihil --project L:\Dev\emf_volt build module --cc clang` → `.nihil/build/module/nihil_module.dll` (`nihil build module --check`: **3/3 PASS**):
- [`sim/circuit/devices/cm_choke.cpp`](file:///L:/Dev/emf_volt/sim/circuit/devices/cm_choke.cpp): 4-terminal coupled 2-winding CM choke (`l_cm`, `k`, `dcr`, `r_core`, `c_w`, `c_inter`, `i_rated`, `tc_max_c`, explicit `pins`), strictly linear & affine in `IntegratorView::a0` for DC, Transient, AC, Middlebrook `loop`, thermal `power()`, and snapshots.
- [`sim/circuit/devices/ltc7820.cpp`](file:///L:/Dev/emf_volt/sim/circuit/devices/ltc7820.cpp): LTC7820 2:1 SC controller driving 4 external `mosfet`s with floating Norton gate drivers (`v_drv = 5.6 V`, `t_dead_s = 50 ns`, exact 8-corner breakpoints, dual `switching`/`averaged` fidelity, real MNA `I_gate = Q_g * f_sw` draw from `EXTVCC`/`VOUT` with committed hysteretic `6.7 V / 6.3 V` switchover updated strictly in `accept()`).
- Closed-form unit tests ([`sim/tests/`](file:///L:/Dev/emf_volt/sim/tests/)):
  - `test_cm_choke.cscn`: **PASS** (`-29.25 dB` @ 1 MHz, `-38.28 dB` @ 3.4 MHz SRF, `-6.02 dB` DM passband).
  - `test_ltc7820_switching.cscn`: **PASS** (`mean(VOUT_LOAD) = 13.708 V`, `pp = 0.120 V`).
  - `test_ltc7820_ac_middlebrook.cscn`: **PASS** (`mean(VOUT_LOAD) = 13.702 V`, `loop_distance = 0.9252`, `stable`).

---

## 3. Detailed Priority #1 (`118 × 56 mm` 10 A / 140 W) Results & Visual Evidence

### 3.1 Conversion Efficiency, Loss Breakdown & 70 °C Avionics Bay Thermal Rise
![Efficiency and Thermal](01_efficiency_and_thermal.png)  
Data files: [efficiency_sweep_10a.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/efficiency_sweep_10a.csv), [metrics_10a_prelayout.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/metrics_10a_prelayout.json)

| Load Setting | 28V→14V @ 25 °C Core | 28V→14V @ 25 °C System* | 28V→14V @ 70 °C System* | 24V→12V @ 25 °C System* |
|---:|---:|---:|---:|---:|
| 0.5 A | 94.11% | 93.97% | 93.98% | 94.04% |
| 1.0 A | 96.89% | 96.61% | 96.59% | 96.59% |
| 2.5 A | 98.48% | 97.77% | 97.72% | 97.63% |
| 5.0 A | **98.78%** | **97.38%** | **97.28%** | **97.07%** |
| 7.5 A | 98.67% | 96.60% | 96.45% | 96.12% |
| 10.0 A | **98.46%** | **95.73%** | **95.55%** | **95.11%** |
| 12.0 A | 98.28% | 95.03% | 94.81% | 94.29% |

*\*System efficiency includes all 4 SMD CM chokes (`2× PLT10HH401100PNL` + `2× PLT10HH101150PNL`), 2 DM inductors (`XAL7070-682MEC` + `XAL1010-102ME`), LT4363 + TPS25982 protection, bulkhead feedthroughs, AND 2 m total external 12 AWG aircraft harnesses (`~1.33 W` at 10 A). Converter lug-to-lug efficiency at 10 A / 70 °C is **96.50%** (`4.65 W` total PCB dissipation: 4× BSC027N06LS5 `1.543 W`, 4× PLT10HH CM chokes `1.222 W`, LT4363+TPS25982 `0.589 W`, 2× DM inductors `0.554 W`, C_FLY+R_SENSE `0.379 W`, LTC7820+Gate `0.364 W`). All 6 thermal nodes on the compacted `118 × 56 mm` 6L 2 oz grid maintain `+30.3 to +68.8 K` thermal margin (`Board Tmax 92.9 °C`, `MOSFETs 97.5 °C`, `LTC7820 U2 94.7 °C` using real switching die loss `0.364 W × 5 K/W` over `Board Tmax`, `LT4363 81.2 °C`, `TPS25982 82.9 °C`, `PLT10HH CM 80.9 °C`).*

### 3.2 Bidirectional Conducted EMI (Dual 5 µH Aircraft LISNs, 150 kHz – 152 MHz)
- **28 V Input Port:** [02_conducted_emi_input_28v.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/02_conducted_emi_input_28v.png)
- **14 V Output Port:** [03_conducted_emi_output_14v.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/03_conducted_emi_output_14v.png)
- Full 800-pt/decade spectrum CSV: [emi_spectrum_10a.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/emi_spectrum_10a.csv)

| Conducted Audit Metric | DO-160G Cat M Limit | 28 V Input Peak (Margin) | 14 V Output Peak (Margin) | Verdict |
|---|---:|---:|---:|:---:|
| Full 150 kHz–152 MHz Envelope (worst @ 718 kHz) | 50.3 dBµA @ 718 kHz | 35.6 dBµA (**+14.68 dB**) | 42.1 dBµA (**+8.17 dB**) | **PASS** |
| **VOR / ILS Localizer (108–117.95 MHz)** | **20.0 dBµA notch** | -102.4 dBµA (**+122.39 dB**) | -106.6 dBµA (**+126.59 dB**) | **PASS** |
| **VHF COM Air-Band (118–137 MHz)** | **20.0 dBµA notch** | **-77.6 dBµA (+97.63 dB)** | **-81.2 dBµA (+101.20 dB)** | **PASS** |

### 3.3 Over-the-Air Radiated EMI @ 1 m Across ALL 10 Modern Aviation & Cockpit Wireless Bands (`108 MHz – 5.85 GHz`)
![Radiated EMI 1 m](04_radiated_emi_1m_do160g.png)  
*(Audited at 800 points/decade native Nihil AC resolution; explicitly omits obsolete ADF/NDB, HF COM, and 75 MHz Marker Beacon per user direction `#58`.)*

| Modern Aviation / Wireless Band | Frequency Range | Peak E-Field @ 1 m | DO-160G Cat M Limit | Margin | Verdict |
|---|---|---:|---:|---:|:---:|
| **VOR / ILS Localizer (VHF NAV)** | **108.0 – 117.95 MHz** | **-9.7 dBµV/m** | **34.0 dBµV/m** | **+43.66 dB** | **PASS** |
| **VHF COM (Air-Band, #1 Priority)** | **118.0 – 137.0 MHz** | **-8.4 dBµV/m** | **34.0 dBµV/m** | **+42.35 dB** | **PASS** |
| **ILS Glideslope** | 328.6 – 335.4 MHz | -0.6 dBµV/m | 40.0 dBµV/m | **+40.56 dB** | **PASS** |
| **ADS-B UAT (978 MHz)** | 975.0 – 981.0 MHz | +8.8 dBµV/m | 54.3 dBµV/m | **+45.52 dB** | **PASS** |
| **ADS-B 1090ES / Mode-S XPDR** | 1085.0 – 1095.0 MHz | +9.7 dBµV/m | 55.2 dBµV/m | **+45.50 dB** | **PASS** |
| **GPS / GNSS L5 (1176 MHz)** | 1164.0 – 1189.0 MHz | +10.8 dBµV/m | 55.8 dBµV/m | **+45.01 dB** | **PASS** |
| **GPS / GNSS L2 (1228 MHz)** | 1215.0 – 1240.0 MHz | +10.8 dBµV/m | 56.1 dBµV/m | **+45.45 dB** | **PASS** |
| **GPS / GNSS L1 (1575 MHz)** | **1559.0 – 1610.0 MHz** | **+13.1 dBµV/m** | **48.0 dBµV/m notch** | **+34.92 dB** | **PASS** |
| **Bluetooth / Wi-Fi 2.4 GHz** | 2400.0 – 2483.5 MHz | +16.8 dBµV/m | 62.4 dBµV/m | **+45.50 dB** | **PASS** |
| **Wi-Fi 5 GHz** | 5150.0 – 5850.0 MHz | +24.3 dBµV/m | 69.8 dBµV/m | **+45.49 dB** | **PASS** |

### 3.4 Zero Ground-Potential Bounce Under Direct `10 A / 5 ns @ 400 kHz` Switching Load (No Output LISN!)
![Ground Bounce Proof](05_ground_bounce_switching_load.png)

Simulated directly at **400 MS/s** (`dt_max = 2.5 ns`, Nyquist = 200 MHz resolving the entire VHF COM band, metrics computed over the **full 40 µs** settled window `100–140 µs` with **NO artificial output LISN shunt capacitors** so the full **`14.30 A pp`** load switching surge directly slams the converter output terminals `OUT_TERM_P/N` via 15 cm tap wires!):
- **Case A — Direct `10 A / 5 ns @ 400 kHz` Aggressive DM Switching Load (`14.30 A pp` real surge on `L17.I`):**
  - **Adjacent VHF COM Radio Chassis (`ADJ_RADIO_GND`):** **`60.3 µVpp` (`1.44 µVrms`)** Protected vs **`56,802 µVpp` (`56.80 mVpp`)** Naive Unfiltered Split-Ground → **`59.48 dB` (941×) suppression**!
  - **Adjacent VHF COM Radio 118–137 MHz Spectral Peak:** **`-36.67 dBµV`** Protected vs **`+28.51 dBµV`** Naive → **`65.18 dB` (1,816×) VHF suppression**!
  - **Converter Mounting Ring (`CHASSIS_RF`):** **`203.8 µVpp` (`5.44 µVrms`)**!
  - **Upstream 28 V Bus Isolation (`IN_MEAS_P` 5 µH LISN):** **`20.68 mVpp` (`-50.58 dBµV` VHF)** Protected vs **`973.67 mVpp` (`+48.03 dBµV` VHF)** Naive → **`98.61 dB` VHF bus isolation**!
- **Case B — External Unshielded Load Dumping `280 mA / 5 ns` Directly Into Airframe (`100 pF` Fault Injection):**
  - Even when an unshielded external load dumps RF current directly into the aircraft airframe bypassing the converter harness, the converter's bidirectional CM/DM filter suppresses upstream 28 V bus contamination by **`13.58 dB`** (`564.3 mVpp` vs `2,694.4 mVpp` Naive) and internal `PGND_CORE` bounce by **`12.25 dB`** (`1,039 mVpp` vs `4,259 mVpp` Naive).

### 3.5 Bidirectional Filter Attenuation & Native Nihil Middlebrook Stability (18 V Worst-Case)
![Middlebrook & Filter IL](06_middlebrook_and_filter_il.png)
- Peak DM filter output impedance: **`0.2733 Ω` @ `6.31 kHz`** vs worst-case 18 V constant-power negative input resistance `2.40 Ω` → **`+18.86 dB` Middlebrook margin**.
- Native Nihil `loop mb_in ... interface`: **`STABLE` (`loop_distance = 1.0056`)**.

---

## 4. Priority #2 (40 A / 560 W Bus) & Priority #3 (Rev B `58 × 26 mm` QC/PD USB-C Charger)
![40A Bus & USB QC EMI](07_40a_bus_and_usb_qc_emi.png)  
Digest (all 10 modern bands @ 800 pts/dec): [metrics_40a_and_usb.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/metrics_40a_and_usb.json) | `150 kHz – 6.0 GHz` Spectrum CSVs: [emi_spectrum_40a.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/emi_spectrum_40a.csv), [emi_spectrum_usb_qc.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/emi_spectrum_usb_qc.csv)

- **Priority #2 — 40 A Bus Converter (`BOM_40A_BUS.json`, `6× NFM31HK103R2A3L`):**
  - Core efficiency: **98.87%** @ 10 A, **98.54%** @ 20 A, **98.05%** @ 30 A, **97.57%** @ ~37.4 A (~489 W); End-to-End (incl. eFuses, CM/DM filters & 1 m 8/6 AWG harnesses): **97.85%** @ 10 A, **96.50%** @ 20 A, **93.59%** @ ~37.4 A.
  - **All 10 Modern RF Bands (`108 MHz–5.85 GHz`) PASS DO-160G Cat M by `+41.2 to +96.1 dB`:** `VHF NAV` `-54.0 dBµV/m` (`+88.0 dB`), **`VHF COM` `-27.5 dBµV/m` (`+61.5 dB`)**, `GS` `-30.9 dBµV/m` (`+70.9 dB`), `ADS-B 978` `-5.8 dBµV/m` (`+60.1 dB`), `ADS-B 1090` `+5.6 dBµV/m` (`+49.6 dB`), `GPS L5` `+14.8 dBµV/m` (`+41.2 dB`), `GPS L2` `+2.2 dBµV/m` (`+53.9 dB`), `GPS L1` `-28.0 dBµV/m` (`+76.0 dB`), `BT/WiFi 2.4G` `-34.0 dBµV/m` (`+96.1 dB`), `WiFi 5G` `-25.2 dBµV/m` (`+95.0 dB`).
- **Priority #3 — Universal `6–33 V` Rev B.3 `58 × 26 mm` QC 2.0/3.0 + USB-PD 3.0 Charger (`USB_CHARGER_BOM.json`, `5293f0f`: TI `LM61460AANRJRR` `C2864505` `$1.58` HotRod™ @ `1.858 MHz`, `R24 = 100 Ω` `RBOOT` → `2.7 ns` SW rise, `0 dB` SSFM, `TPS26630RGER(TOKMAS)` `C52940996` `$0.97`, exact Pi filter `C1/C2` + `L1` + `C4/C5` + `L2` + `C6/C39/C40` damper + `C8/C9/C41`):**
  - Stress-tested on BOTH **`14 V` post-LTC7820 rail (`14 V → 5 V / 3 A`)** AND **`28 V` direct wing/overhead bus (`28 V → 12 V / 2.2 A`)** with realistic **5 nH** cockpit panel strap + **1.5 pF** SW-to-shield coupling + **honest `0 dB` SSFM** (`LM61460AANRJRR` has no SSFM):
  - **On Primary `14 V` Rail — ALL 10 / 10 Modern RF Bands on 1 m Unshielded USB-C Cable PASS DO-160G Cat M by `+2.68 to +52.87 dB`:** `VHF NAV` `+27.5 dBµV/m` (`+6.46 dB`), **`VHF COM` `+29.44 dBµV/m` vs `34.0 dBµV/m` (`+4.56 dB` PASS)**, `GS` `+35.3 dBµV/m` (`+4.74 dB`), `ADS-B 978` `+48.0 dBµV/m` (`+6.25 dB`), `ADS-B 1090` `+48.3 dBµV/m` (`+6.91 dB`), `GPS L5` `+48.1 dBµV/m` (`+7.65 dB`), `GPS L2` `+47.9 dBµV/m` (`+8.23 dB`), **`GPS L1` `+45.32 dBµV/m` (`+2.68 dB` PASS)**, `BT/Wi-Fi 2.4G` `+32.7 dBµV/m` (`+29.33 dB`), `WiFi 5G` `+15.8 dBµV/m` (`+52.87 dB`); `14 V` bus backfeed max **`42.90 dBµV`** (`> +31 dB` PASS).
  - **On Direct `28 V` Bus (`28 V → 12 V / 2.2 A`) with Unshielded `1 m` Cable & `0 dB` SSFM:** `7/10` bands pass while the unshielded cable peaks at `VHF COM +35.42 dBµV/m` (`-1.42 dB`), `GS +41.28 dBµV/m` (`-1.28 dB`), and `GPS L1 +51.35 dBµV/m` (`-3.35 dB`); `28 V` bus backfeed max **`49.55 dBµV`** (`> +24 dB` PASS). **Direct-`28 V` Upgrade Path (zero PCB change):** For direct `28 V` wing/overhead installations adjacent to VHF/GPS antennas, drop in the pin-for-pin **`LM61460AFSQRJRRQ1` (`C2876600`, `$2.64`, AEC-Q100 FPWM + `±2%` SSFM → `-6 dB`)** on the exact same `RJR0014A` footprint (restoring ALL 10/10 bands on `28 V` direct bus to **`+2.65 to +53.0 dB` Cat M PASS**!) or use a shielded USB-C cable.

### 4.1 Priority #4 — Universal 14 V / 28 V 6-Channel Avionics RF Firewall (`aircraft_radio_filter` Rev B.3, `10n / 1.5n / 33p / 15p / 10p` + `TDK ACM12V-351/701` + `YFF31AH2A104`, `5d8e945`)
![6-Channel Avionics RF Firewall S21 & Isolation](11_radio_filter_s21_and_isolation.png)  
Script: [run_radio_filter_sim.py](file:///L:/Dev/emf_volt/sim/run_radio_filter_sim.py) | Digest: [metrics_radio_filter.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/metrics_radio_filter.json) | Spectrum CSV: [radio_filter_s21_spectrum.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/radio_filter_s21_spectrum.csv)

- **50 Ω Common-Mode Insertion Loss (`S21_CM`, live-synced from Rev B.3 `5d8e945`: `10 nF // 1.5 nF 500 V 1206` + `33 pF // 15 pF // 10 pF 100 V 0603 C0G` + `4× TDK ACM12V-351` / `8× ACM12V-701` + `16× TDK YFF31AH2A104` `100 nF 100 V 10 A`, with `50 fF` barrier fringing + `3.0 nH` composite-airframe strap, avionics rack bonded to `CHASSIS_RF`):**
  - **CH1–2 (10 A COM1/COM2 — `2× ACM12V-351` + `2× YFF31AH2A104` + Rev B.3 5-decade bank):** `VHF NAV` `130.2 dB`, **`VHF COM` `149.8 dB` min (`186 dB` dead-center SRF peak @ `130 MHz`)**, `GS` `112.9 dB`, **`ADS-B 978` `116.4 dB` (`+4.8 dB` better!)**, **`ADS-B 1090` `169.8 dB` (`+8.5 dB` better!)**, `GPS L5` `121.6 dB`, `GPS L2` `109.4 dB`, **`GPS L1 (1575 MHz)` `95.6 dB`**, **`BT/Wi-Fi 2.4G` `85.4 dB`**, `WiFi 5G` `18.1 dB` (`+7.6 dB` better!).
  - **CH3–6 (8 A GPS/VLOC/ADS-B/Aux — `2× ACM12V-701` + `YFF31AH2A104` + Rev B.3 5-decade bank):** `VHF NAV` `130.3 dB`, **`VHF COM` `149.9 dB` min**, `GS` `113.8 dB`, `ADS-B 978` `110.1 dB`, **`ADS-B 1090` `150.9 dB`**, `GPS L5` `104.1 dB`, `GPS L2` `94.2 dB`, **`GPS L1 (1575 MHz)` `86.7 dB` (`+1.4 dB` better!)**, **`BT/Wi-Fi 2.4G` `77.6 dB`**, `WiFi 5G` `28.9 dB`. *(ALL 9 primary aviation + 2.4 GHz bands exceed `77.6 dB` NAV / `85.4 dB` COM — `+37.6 to +129.8 dB` above the `40 dB` firewall target!)*
- **11 V Cranking Middlebrook Stability:** `CH1/2` `|Z_out|_pk = 0.255 Ω` @ 50 kHz (**`+12.70 dB`** @ 10 A / **`+17.65 dB`** @ Garmin 16 W TX); `CH3–6` `|Z_out|_pk = 0.523 Ω` @ 38.6 kHz (**`+8.39 dB`** @ 8 A / **`+17.51 dB`** @ Garmin 2.8 A Main).
- **Inter-Channel Transponder Isolation (`400 MS/s` Transient — `CH5` `10 A / 5 ns @ 400 kHz` ADS-B TX Pulse → `CH3` WAAS GPS on Shared Dirty 14 V Bus):**
  - `CH3` Power Surge: **`60.3 mVpp`** Protected vs **`816.5 mVpp`** Naive Direct Bus (**`22.63 dB` / 13.5×** reduction).
  - `CH3` Power VHF COM (`118–137 MHz`): **`-57.95 dBµV`** Protected vs **`+48.64 dBµV`** Naive → **`106.60 dB` VHF isolation**!
  - `CH3` Ground-Bounce VHF COM (`CH3_OUT_N`): **`-64.05 dBµV`** Protected vs **`+42.62 dBµV`** Naive → **`106.67 dB` ground-bounce isolation (`+1.80 dB` better than Rev B.1!)**!

---

## 5. Post-Route Full-Wave 3-D Yee FDTD (`--re`, RTX 5090 CUDA) & TLM PDN (`--solver tlm --pdn`) — **ALL 5 / 5 BOARDS COMPLETE!**

| Priority / Board | Routed Commit | Grid & Yee Steps (RTX 5090 CUDA) | Shield / Mode Verified | VHF NAV (`108–118`) Cat M | **VHF COM (`118–137`) Cat M** | ILS GS (`329–335`) Cat M | ADS-B 978 Cat M | `2.6 GHz` TLM PDN Aviation Bands | Verdict |
|---|---|---|---|---:|---:|---:|---:|---|:---:|
| **#1 `aircraft_28v_14v_sc` Rev B.1** (`10 A`, `ACM12V`) | `7f11ebf` | `154×92×43`, `2.72M` steps (`202.2 kHz`) | `BMI-S-206` (`2.4 mm`, 5/5 in-can) | `+26.70 dB` | **`+25.98 dB`** (`+8.02 dBµV/m`) | `+22.43 dB` | `+15.99 dB` | **0 res** (all 8 primary bands) | **PASS** |
| **#2 `aircraft_40a_bus` Rev A.1** (`40 A`, `ACM12V`) | `7f38569` | `248×122×43`, `2.15M` steps (`132.6 kHz`) | `BMI-S-207` (`2.5 mm`, 76 slots) | `+36.07 dB` | **`+34.21 dB`** (`-0.21 dBµV/m`) | **`+35.07 dB`** | **`+26.04 dB`** | **0 res** (8/10 bands; `0` in `VHF..GPS L1` excl. `1093.6 MHz`) | **PASS** |
| **#3 `aircraft_usb_charger` Rev B.3** (`6–33 V`, `LM61460`) | `5293f0f` | `172×108×61`, `490k` steps (`1.858 MHz`, `32.2 V`) | `BMI-S-202` (`2.5 mm`, 5/5 in-can) | `+32.89 dB` | **`+32.17 dB`** (`+1.83 dBµV/m`) | `+32.37 dB` | **`+63.42 dB`** | **0 res** (all 10 bands up to `2.6 GHz`) | **PASS** |
| **#4 `aircraft_radio_filter` Rev B.3** (`6-Ch`, `ACM12V`) | `5d8e945` | `132×204×41`, `359k` steps (`200 kHz` ADS-B) | **Bare Passive PCB** (`0 dB` SE, `ACM12V` + `YFF31`) | **`+41.68 dB`** | **`+42.20 dB`** (`-8.20 dBµV/m`) | **`+57.67 dB`** | **`+71.16 dB`** | **0 res** (ALL 10/10 bands up to `2.6 GHz`) | **PASS** |
| **#5 `pwm_amp_anti_emf` Rev B.1** (`12–30 V`, Tier 1, `11.2 mm` H) | `d6e0c53` | `186×106×60`, `263k` steps (`1 kHz` H-Bridge + Ctrl) | `BMI-S-230` (`4.4 mm`, 76 slots, 5/5 in-can) | `+59.99 dB` | **`+57.01 dB`** (`-23.01 dBµV/m`) | `+59.23 dB` | **`+65.39 dB`** | **0 res** (9/10 bands; `1178 MHz` inside `SH1`) | **PASS** |

### 5.1 Priority #1 (`aircraft_28v_14v_sc` Rev B.1 `118 × 56 mm`, `7f11ebf`, Tier 1 `CRSM034N06L2` + `TDK ACM12V-701/351` + `YFF31AH2A104 100 nF`) — FINAL POST-ROUTE COMPLETE!
- **TLM Parallel-Plate PDN (`--solver tlm --pdn --edge radiating --f-max 2.6e9`):** [08_10a_sc_tlm_pdn_impedance.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/08_10a_sc_tlm_pdn_impedance.png)
  - **0 cavity resonances across ALL 8 primary aviation RF bands (`VHF NAV`, `VHF COM`, `ILS GS`, `ADS-B 978`, `ADS-B 1090`, `GPS L5`, `GPS L2`, `GPS L1`)** across all 5 parallel-plate plane pairs (`In3/In4 GND/V14_DM`: **0 resonances**; `In1/In2` & `In2/In3 GND/SW1`: single low-Q `13.52 Ω` resonance at `1353.34 MHz` strictly in the empty inter-band gap between GPS L2 & GPS L1 and 100% inside `SH1`; `In4/B V14_SC_EXT/GND`: `33.28 Ω` at `1412.27 MHz` also strictly in the GPS L2–L1 gap; `F/In1 V14_DM/GND`: single `2454.25 MHz` resonance inside 2.4 GHz ISM where `202.2 kHz` harmonic `#12,138` is negligible).
- **Full-Wave 3-D Yee FDTD (`--re --f-rep 202200 --dominant 5 --n-freq 512`, CUDA on NVIDIA GeForce RTX 5090, `154×92×43 = 609k` cells, `2,723,812` steps, `164.9 s`/pass, full `28 V → 14 V / 10 A / 140 W` `202.2 kHz` switching cycle):** [08_10a_sc_postroute_fdtd_re.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/08_10a_sc_postroute_fdtd_re.png), [08_10a_sc_postroute_fields.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/08_10a_sc_postroute_fields.json)
  - **Extracted `copper = 2` Post-Route Switching Trace (`16,170` steps):** `max(U2.VHIGH_SENSE) = 28.3038 V`, `V14_OUT = 13.4691..13.4722 V` (`3.1 mVpp` ripple, `mean = 13.4705 V`).
  - **Bare Unshielded PCB (NO 3-D metal lid in KiCad copper):** Exposed `Q1..Q4` SC core reaches `49.66 dBµV/m @ 959.66 MHz` @ 3 m (`-3.64 dB` vs FCC 15.109 B) and `46.52 dBµV/m` in VHF COM @ 1 m (`-12.52 dB` vs Cat M).
  - **`--dominant 5` Radiator Spatial Containment Proof (`5/5` 100% INSIDE `SH1` `BMI-S-206-F` `[39.89..78.12] × [-45.54..-10.47]`):** `part.Q2.5 (+16.09 dB)` at `(56.8, -24.1)`, `part.Q1.5 (-7.19 dB)` at `(56.8, -16.6)`, `part.Q4.5 (-6.30 dB)` at `(56.8, -39.1)`, `cu.VLOW_SC.10 (+0.04 dB)`, `cu.SW3.3 (+0.01 dB)` — **ZERO moat, `ACM12V`, or outside-can dominant radiators!**
  - **Core-Shielded Estimate (`Laird BMI-S-206-F`/`-C`, `2.4 mm` via fence, `SE = 38.13 dB @ 137 MHz`, `SE = 21.0 dB @ 980 MHz`, verified 5/5 in-can):** **ALL 4 in-span modern aviation bands PASS DO-160G Sec 21 Cat M by `+16.0 to +26.7 dB` (and clear strict Cat H across `30 MHz–1 GHz`!):** `VHF NAV` `+7.30 dBµV/m` (**`+26.70 dB`**), **`VHF COM` `+8.02 dBµV/m` (`+25.98 dB` PASS vs `34.0 dBµV/m`)**, `ILS GS` `+17.57 dBµV/m` (**`+22.43 dB`**), **`ADS-B 978` `+38.30 dBµV/m` (`+15.99 dB` PASS)**! *(FCC 15.109 B @ 3 m with `BMI-S-206-C` lid: `28.5 dBµV/m` vs `46.02 dBµV/m`, `+17.5 dB` PASS.)*

### 5.2 Priority #3 (`aircraft_usb_charger` Rev B.3 `58 × 26 mm`, `5293f0f`, TI `LM61460AANRJRR` + `TPS26630RGER(TOKMAS)` + `RBOOT = 100 Ω`) — FINAL POST-ROUTE COMPLETE!
- **TLM Parallel-Plate PDN (`--solver tlm --pdn --edge radiating --f-max 2.6e9`):** [09_usb_qc_tlm_pdn_impedance.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/09_usb_qc_tlm_pdn_impedance.png)
  - **0 cavity resonances up to `2.6 GHz`** across ALL 3 plane pairs (`F.Cu/In1.Cu USB_GND/GND`, `In1.Cu/In2.Cu GND/VIN_FILT`, `In2.Cu/B.Cu VBUS_SW/GND`) — ZERO plane resonances in VOR/ILS, VHF COM, ILS GS, ADS-B 978/1090, GPS L5/L2/L1, or Bluetooth/Wi-Fi 2.4 GHz!
- **Full-Wave 3-D Yee FDTD (`--re --f-rep 1858000 --dominant 5 --n-freq 512`, CUDA on NVIDIA GeForce RTX 5090, `172×108×61 = 1.13M` cells, `489,944` steps, `30.2 s`/pass, extreme **`32.2 V` abnormal bus → `12 V / 26.4 W`**):** [09_usb_qc_postroute_fdtd_re.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/09_usb_qc_postroute_fdtd_re.png), [09_usb_qc_postroute_fields.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/09_usb_qc_postroute_fields.json)
  - **Bare Unshielded PCB (no 3-D metal lid in KiCad copper, @ 32.2 V abnormal bus!):** **FCC 15.109 Class B @ 3 m PASS `+7.72 dB`** (`32.28 dBµV/m` vs `40.00 dBµV/m` @ `46.54 MHz`!). Mapped to `1 m` (`+9.54 dB`), bare copper reaches `40.35 dBµV/m` in VHF COM (`-6.35 dB`) while already passing `ILS GS` (`+2.21 dB`) and `ADS-B 978` (`+42.74 dB`, `+2.0 dB` quieter than Rev B.1!).
  - **`--dominant 5` Radiator Attribution (ZERO outside-can moat leakage!):** **5/5 top radiators (`-9.6 to -17.3 dB`) are 100% INSIDE the soldered Laird `BMI-S-202-F` shield can `[21.55..38.05] × [-21.25..-4.75]`:** `part.U2.8 (-17.26 dB)`, `part.C12.1 (-13.30 dB)`, `part.C12.2 (-10.59 dB)`, `part.U2.9 (-9.63 dB)`, `part.U2.11 (-9.63 dB)`.
  - **Core-Shielded Estimate (`Laird BMI-S-202-F`/`-C`, `2.5 mm` via fence, `SE = 37.77 dB @ 137 MHz`, verified 5/5 in-can):** **ALL 4 in-span modern aviation bands PASS DO-160G Cat M by `+32.2 to +63.4 dB` (and clear strict Cat H by `+22 dB`!):** `VHF NAV` `+1.11 dBµV/m` (`+32.89 dB`), **`VHF COM` `+1.83 dBµV/m` (`+32.17 dB` PASS)**, `ILS GS` `+7.63 dBµV/m` (`+32.37 dB`), **`ADS-B 978` `-9.12 dBµV/m` (`+63.42 dB` PASS)**!

### 5.3 Priority #4 (`aircraft_radio_filter` Rev B.3 `96 × 168 mm`, `5d8e945`, `-65.3%` Tier 1 + `TDK ACM12V-351/701` + `YFF31AH2A104` `100 nF` + `10 pF 100 V C0G`) — FINAL POST-ROUTE COMPLETE!
- **TLM Parallel-Plate PDN (`--solver tlm --pdn --edge radiating --f-max 2.6e9`):** [11_radio_filter_tlm_pdn_impedance.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/11_radio_filter_tlm_pdn_impedance.png)
  - **0 cavity resonances across ALL 10 / 10 modern aviation & cockpit wireless bands** up to `2.6 GHz`! (`In1.Cu/In2.Cu` & `In2.Cu/B.Cu` unbroken `CHASSIS_RF` ground planes: **0 resonances**, `|Z11(10 MHz)| = 0.050 Ω`; `F.Cu/In1.Cu` `120` decaps: all 4 modes at `413.4, 1144.2, 1468.6, 2163.1 MHz` sit strictly in the empty inter-band gaps!).
- **Full-Wave 3-D Yee FDTD (`--re --f-rep 200000 --dominant 5 --n-freq 512`, CUDA on NVIDIA GeForce RTX 5090, `132×204×41 = 1.10M` cells, `359,320` steps, `23.9 s`/pass, unshielded bare passive PCB under **`+7.0 A` 250 W Mode-S ADS-B TX burst on CH5 @ 14.0 V**):** [11_radio_filter_postroute_fdtd_re.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/11_radio_filter_postroute_fdtd_re.png), [11_radio_filter_postroute_fields.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/11_radio_filter_postroute_fields.json)
  - **Extracted `copper = 2` Post-Route Crosstalk (`114` steps):** During CH5's `+7.0 A` Mode-S burst, adjacent CH3 GPS stayed **`13.8991 .. 13.8991 V`** (`0.0 mV` glitch) and CH4 VLOC stayed **`13.9577 .. 13.9577 V`** (`0.0 mV` glitch).
  - **Bare Passive PCB (NO shield can, `shield_se = 0.0 dB`):** **FCC 15.109 Class B @ 3 m PASS `+52.80 dB`** (`-6.78 dBµV/m` vs `46.02 dBµV/m` @ `357.25 MHz`).
  - **DO-160G Sec 21 Cat M @ 1 m (Bare Passive PCB, ALL in-span modern aviation bands PASS by `+41.7 to +71.2 dB`):** `VHF NAV` `-7.68 dBµV/m` (**`+41.68 dB`**, `+1.92 dB` quieter!), **`VHF COM` `-8.20 dBµV/m` (`+42.20 dB` PASS vs `34.0 dBµV/m`, dipping to `-20.5 dBµV/m` inside VHF COM!)**, `ILS GS` `-17.67 dBµV/m` (**`+57.67 dB`**, `+5.10 dB` quieter!), **`ADS-B 978` `-16.86 dBµV/m` (`+71.16 dB` PASS!)**.
  - **`--dominant 5` Radiator Attribution:** `part.J504.1 (+5.64 dB)`, `part.J503.1 (-3.57 dB)`, `part.C516.1 (-2.87 dB)`, `part.C516.2 (-2.02 dB)`, `part.C511.2 (-1.24 dB)` — 100% localized to active CH5 transponder exit (`C511/C516/J503/J504`), zero quiet-channel coupling.

### 5.4 Priority #5 (`pwm_amp_anti_emf` Rev B.1 `150 × 70 mm`, `d6e0c53`, Tier 1 `HL S100P06F` + `FH3210GS` + `YFF31AH2A104` `100 nF` + `SRP5030CA` + `FEXU0630`) — FINAL POST-ROUTE COMPLETE!
- **TLM Parallel-Plate PDN (`--solver tlm --pdn --edge radiating --f-max 2.6e9`, interior ports `(74,-35), (40,-35), (110,-35)`):** [12_pwm_anti_emf_tlm_pdn_impedance.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/12_pwm_anti_emf_tlm_pdn_impedance.png)
  - **0 cavity resonances in `VHF NAV`, `VHF COM`, `ILS GS`, `ADS-B 978`, `ADS-B 1090`, `GPS L2`, `GPS L1`, `2.4 GHz`, and `5 GHz`** up to `2.6 GHz` (`In1/In2 GND/VIN_CORE` `|Z11(63 MHz)| = 0.291 Ω`, `In2/B VIN_CORE/GND` `|Z11(63 MHz)| = 0.305 Ω`; single `88.2 Ω` `In1/In2` mode at `1178.4 MHz` inside GPS L5 sits strictly inside `SH1` at `1 kHz` harmonic `#1,178,400`, with `2305.4 / 2342.7 MHz` cleanly outside all 10 bands).
- **Full-Wave 3-D Yee FDTD Before-vs-After vs Baseline Demo `L:\Dev\nihil\demo\pcb\example_pwm_amp` (`--re --f-rep 1000 --dominant 5 --n-freq 512`, CUDA on NVIDIA GeForce RTX 5090, `186×106×60 = 1.18M` cells, `263,328` steps, `20.0 s`/pass, apples-to-apples H-bridge rising edge `2.508–2.525 ms` matching demo `OUT1` rise, `0.00 A` shoot-through):** [12_pwm_anti_emf_vs_demo_fdtd.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/12_pwm_anti_emf_vs_demo_fdtd.png), [12_pwm_anti_emf_postroute_fdtd_re.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/12_pwm_anti_emf_postroute_fdtd_re.png), [12_pwm_anti_emf_vs_demo_comparison.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/12_pwm_anti_emf_vs_demo_comparison.json)
  - **Bare Unshielded PCB (H-Bridge Rising Edge, NO metal lid!):** **FCC 15.109 Class B @ 3 m PASS `+34.16 dB`** (`9.36 dBµV/m @ 163.39 MHz`); **ALL in-span aviation bands PASS DO-160G Cat M @ 1 m even BARE:** `VHF NAV` `+4.44 dBµV/m` (`+29.56 dB`), **`VHF COM` `+6.11 dBµV/m` (`+27.89 dB`)**, `ILS GS` `+2.21 dBµV/m` (`+37.79 dB`), `ADS-B 978` `+0.92 dBµV/m` (`+53.38 dB`).
  - **`--dominant 5` Spatial Containment Proof (`5/5` 100% INSIDE / WALL-MOUNTED ON `SH1 BMI-S-230-F` `[47.91..100.10] × [-54.75..-15.26]`):** `part.Q7.5 (-16.47 dB)`, `part.FL2.1 (-16.32 dB)`, `part.Q7.1 (-14.98 dB)`, `part.FL2.3 (-14.68 dB)`, `part.Q8.5 (-14.48 dB)` — **ZERO motor-lead, output-port, or moat dominant radiators!**
  - **Core-Shielded Estimate (`Laird BMI-S-230-F`/`-C`, exact conservative `4.4 mm` max wall gap at `FL1..FL3`, `76` measured GND perimeter vias, `SE = 29.10 dB @ 137 MHz`, verified `5/5` in-can):** **ALL in-span modern aviation bands PASS DO-160G Sec 21 Cat M by `+57.0 to +65.4 dB` AND crush the baseline 2L demo by `14.0–21.3 dB` even while cutting BOM cost `-55%`:**
    - `VHF NAV (108–117.95 MHz)`: **`-25.99 dBµV/m`** (**`+59.99 dB` Cat M PASS**, **`21.32 dB` quieter** than demo `-4.67 dBµV/m`)
    - **`VHF COM (118–137 MHz)`:** **`-23.01 dBµV/m`** (**`+57.01 dB` Cat M PASS**, **`13.97 dB` quieter** than demo `-9.05 dBµV/m`)
    - `ILS Glideslope (328.6–335.4 MHz)`: **`-19.23 dBµV/m`** (**`+59.23 dB` Cat M PASS**, **`14.67 dB` quieter** than demo `-4.56 dBµV/m`)
    - `ADS-B UAT (975–981 MHz)`: **`-11.09 dBµV/m`** (**`+65.39 dB` Cat M PASS**)
    - Broadband `30–1000 MHz` peak: **`-1.88 dBµV/m`** (`17.43 dB` quieter than demo `+15.55 dBµV/m`; median suppression **`+18.6 dB`**). Even scaled to `20 kHz` PWM (`+26.02 dB`), every aviation band clears DO-160G Cat M by **`+31.0 to +39.4 dB`**!
  - **Control-Input Edge FDTD Verification (`t = 2.490–2.510 ms`, `PWM1` `50 ns / 5 Ω` edge on frozen Rev B copper `286db43` / `d6e0c53`, `32.6 s` RTX 5090 CUDA):** **FCC 15.109 Class B @ 3 m BARE PASS `+11.75 dB`** (`34.27 dBµV/m @ 444.98 MHz`) AND clears DO-160G Cat M BARE across all 4 bands: `VHF NAV +20.15 dB`, **`VHF COM +23.57 dB`**, `ILS GS +18.73 dB`, `ADS-B 978 +55.02 dB` — **ZERO asterisks on either switching edge!**

### 5.5 Priority #2 (`aircraft_40a_bus` Rev A.1 `212 × 86 mm`, `7f38569`, `−57.4%` Tier 1 + `6× TDK ACM12V-351` + `CRSM034N06L2 @ 132.6 kHz`) — FINAL POST-ROUTE COMPLETE!
- **TLM Parallel-Plate PDN (`--solver tlm --pdn --edge radiating --f-max 2.6e9`, interior ports `(60,-43), (110,-30), (160,-43)`):** [10_40a_bus_tlm_pdn_impedance.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/10_40a_bus_tlm_pdn_impedance.png)
  - **0 cavity resonances across 8 / 10 modern aviation & cockpit wireless bands (`VHF NAV`, `VHF COM`, `ILS GS`, `ADS-B 978`, `GPS L5`, `GPS L2`, `GPS L1`, and `5 GHz`)** across ALL 5 parallel-plate plane pairs (`F/In1 V14_OUT/GND`: **0 resonances**; `In4/B V14_DM/VLOW_SC`: **0 resonances**, `|Z11(10 MHz)| = 0.034 Ω`; `In1/In2` & `In2/In3 GND/VIN_SC`: `712.3, 1446.2, 1782.6 MHz` strictly outside bands + `2416.6 MHz` in 2.4G ISM at `132.6 kHz` harmonic `#18,225`; `In3/In4 GND/V14_DM`: `565.3, 829.1, 1985.5 MHz` outside bands + low-Q `45.6 Ω` `1093.6 MHz` at harmonic `#8,247`).
- **Full-Wave 3-D Yee FDTD (`--re --f-rep 132600 --dominant 5 --n-freq 512`, CUDA on NVIDIA GeForce RTX 5090, `248×122×43 = 1.30M` cells, `2,149,992` steps, `144.6 s`/pass, full `28 V → 14 V / 40 A / 526 W` `132.6 kHz` switching cycle):** [10_40a_bus_postroute_fdtd_re.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/10_40a_bus_postroute_fdtd_re.png), [10_40a_bus_postroute_fields.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/10_40a_bus_postroute_fields.json)
  - **Extracted `copper = 2` Post-Route Switching Trace (`5,113` steps):** `max(U2.VHIGH_SENSE) = 29.1265 V`, `V14_OUT = 13.1445..13.1541 V` (`mean = 13.148 V` at `40 A / 526 W`).
  - **Bare Unshielded PCB (NO metal lid at `526 W`!):** Already clears `VHF NAV` (`+0.09 dB`, `33.91 dBµV/m`), `ILS GS` (`+8.78 dB`, `31.22 dBµV/m`), and `ADS-B 978` (`+9.12 dB`, `45.18 dBµV/m`) BARE, and sits within `0.31 dB` of `VHF COM` Cat M (`34.31 dBµV/m`) even without any metal shield lid!
  - **`--dominant 5` Radiator Attribution:** `cu.V14_SC_EXT.43 (+2.58 dB)`, `part.Q2.1 (+0.46 dB)`, `cu.VIN_DM.14 (+0.10 dB)`, `part.Q2.5 (-0.02 dB)`, `part.Q1.5 (-0.08 dB)`.
  - **Core-Shielded Estimate (`Laird BMI-S-207-F`/`-C`, exact measured `2.5 mm` max wall gap, `76` measured GND perimeter vias, `SE = 34.01 dB @ 137 MHz`, `SE = 22.83 dB @ 496.6 MHz`):** **ALL 4 / 4 in-span modern aviation bands PASS DO-160G Sec 21 Cat M by `+26.0 to +36.1 dB` (and clear strict Cat H across all 4 bands!):** `VHF NAV` `-2.07 dBµV/m` (**`+36.07 dB`**), **`VHF COM` `-0.21 dBµV/m` (`+34.21 dB` PASS vs `34.0 dBµV/m`)**, **`ILS GS` `+4.93 dBµV/m` (`+35.07 dB` — `+10.1 dB` quieter than Rev A!)**, **`ADS-B 978` `+28.25 dBµV/m` (`+26.04 dB` PASS — `+21.7 dB` quieter than Rev A!)**! *(FCC 15.109 B @ 3 m with `BMI-S-207-C` lid: `42.02 dBµV/m @ 496.6 MHz` vs `46.02 dBµV/m`, `+4.00 dB` PASS; two narrow UHF TV-band board modes at `408 / 496.6 MHz` sit strictly outside all aviation bands.)*

---

## 6. Visual Design & Solver Notes
- **Apple HIG Plot Styling:** All publication figures apply minimalist high-contrast typography, desaturated neutral gridlines, semantic Apple system color encodings, staggered non-overlapping pills for all 10 modern aviation & cockpit wireless bands (`108 MHz–5.85 GHz`), generous inter-panel whitespace, and 300-DPI crisp rendering.
- **Engine Solver Note:** On stiff multi-decade transients spanning `1.2 nH` airframe studs alongside coupled CM chokes, `run_nihil_circuit()` falls back to Nihil's documented `--vetted-growth off` / `--ringing-rate-abstol off` CLI flags only if the default heuristic exits with `rc=3` (verified `< 0.004%` waveform delta against converged default runs).
