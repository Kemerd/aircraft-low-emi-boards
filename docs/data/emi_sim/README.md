# Native Nihil Circuit, EMI, Ground-Bounce & Full-Wave Field Simulation Report

**Project:** `emf_volt` — Experimental Aircraft 28 V → 14 V (24 V → 12 V) Ultra-High-Efficiency, Ultra-Low-EMI Switched-Capacitor Converter & Companion Avionics Power Ecosystem  
**Engine:** **100% Native Nihil Engine** (`hil_circuit_run.exe`, `hil_circuit_fields.exe` 3-D Yee FDTD `--re` & `--solver tlm --pdn`, plus compiled C++17 native project module `nihil_module.dll`: `cm_choke` + `ltc7820` — **zero external SPICE, zero analytical circuit bypasses**)  
**Reference Specifications:**
- Priority #1 (10 A / 140 W): [BOM_SPEC.json](file:///L:/Dev/emf_volt/docs/architecture/BOM_SPEC.json) (commit `87e878c`, upgraded with native-Nihil-driven `XAL7070-472ME` + `4× C_IN_PRE`), [EMI_BUDGET_DO160G.md](file:///L:/Dev/emf_volt/docs/architecture/EMI_BUDGET_DO160G.md)
- Priority #2 (40 A / 560 W Bus): [BOM_40A_BUS.json](file:///L:/Dev/emf_volt/docs/architecture/BOM_40A_BUS.json) (`6× NFM31HK103R2A3L` output feedthroughs)
- Priority #3 (Companion QC 2.0/3.0 USB-C Charger): [USB_CHARGER_BOM.json](file:///L:/Dev/emf_volt/docs/usb_charger/USB_CHARGER_BOM.json)

---

## 1. Executive Compliance Summary (Priority #1: 10 A / 140 W `aircraft_28v_14v_sc`)

| Verification Domain | Test Condition & Standard | Native Nihil Result | Limit / Target | Margin | Verdict |
|---|---|---:|---:|---:|:---:|
| **Core Efficiency (28V→14V)** | 10 A nominal (`25 °C`), `VIN_CORE → VOUT_CORE` | **98.45%** | ≥ 97.0% | +1.45% | **PASS** |
| **Terminal Efficiency (28V→14V)** | 10 A (`70 °C` bay), converter lugs (`4.65 W` board loss) | **96.50%** | ≥ 96.0% | +0.50% | **PASS** |
| **End-to-End Bus-to-Load Eff.** | 5 A / 10 A (`25 °C`, incl. dual 1 m 12 AWG harnesses) | **97.38% / 95.74%** | Ultra-high | — | **PASS** |
| **24 V → 12 V Eff. (Battery)** | 5 A / 10 A (`25 °C`, full harness included) | **97.07% / 95.11%** | Ultra-high | — | **PASS** |
| **70 °C Bay Thermal Soak (60 s)** | Native 2-D 6L 2 oz grid: `Board Tmax / FETs / LTC7820` | **91.2 / 95.8 / 102.8 °C** | `125 / 150 / 125 °C` | **+22.2 to +71.5 K** | **PASS** |
| **28 V Input Conducted EMI** | Dual 5 µH LISNs, DO-160G Sec 21 Cat M (150 kHz–152 MHz) | **43.6 dBµA** (@ 150–202 kHz) | 65.0 / 62.2 dBµA | **+21.35 dB** | **PASS** |
| **28 V Input Conducted EMI** | Dual 5 µH LISNs, CISPR 25 Class 5 Peak Voltage | **57.0 dBµV** (@ 150–202 kHz) | 70.0 dBµV | **+13.00 dB** | **PASS** |
| **14 V Output Conducted EMI** | Dual 5 µH LISNs, DO-160G Sec 21 Cat M (bidirectional) | **6.2 dBµA** (@ 196 kHz) | 62.4 dBµA | **+56.23 dB** | **PASS** |
| **14 V Output Conducted EMI** | Dual 5 µH LISNs, CISPR 25 Class 5 Peak Voltage | **8.5 dBµV** (@ 532 kHz) | 54.0 dBµV | **+45.47 dB** | **PASS** |
| **VHF COM Radiated @ 1 m** | **118–137 MHz Air-Band**, DO-160G Sec 21 Cat M | **-4.1 dBµV/m** | **34.0 dBµV/m** | **+38.11 dB** | **PASS** |
| **VHF NAV Radiated @ 1 m** | **108–118 MHz VOR/ILS**, DO-160G Sec 21 Cat M | **-5.5 dBµV/m** | **34.0 dBµV/m** | **+39.45 dB** | **PASS** |
| **All 7 Aviation Radio Bands** | ADF, HF, MKR, VHF NAV, VHF COM, XPDR/ADS-B, GPS L1 | Worst **+30.46 dB** (GPS L1) | DO-160G Cat M | **≥ +30.5 dB** | **PASS** |
| **Middlebrook Stability (18 V)** | Native Nihil `ac` + `loop ... interface` @ 18 V cranking | `Z_pk = 0.378 Ω`, `dist = 0.982` | `R_neg = 2.40 Ω`, `dist ≥ 0.5` | **+16.05 dB** | **PASS** |
| **Aggressive Load Ground Bounce** | **10 A / 5 ns @ 400 kHz** + 100 pF CM (400 MS/s transient) | **74.0 µVpp** (`2.0 µVrms`) | vs `37.0 mVpp` Naive | **54.0 dB (500×)** | **PASS** |
| **VHF COM Ground Noise** | Adjacent VHF COM radio chassis `118–137 MHz` FFT peak | **-16.3 dBµV** (`0.15 µV`) | vs `+26.9 dBµV` Naive | **43.1 dB (144×)** | **PASS** |

> **Pre-Layout Simulation-Driven Design Catch (Resolved Before PCB Freeze):**  
> On the initial `BOM_SPEC.json` (`L_DM_IN = XAL7070-222ME` 2.2 µH, `C_IN_PRE = 2× 4.7 µF`), native Nihil direct switching FFT at the `202.2 kHz` fundamental caught a thin `+6.69 dB` DO-160G Cat M margin (`55.5 dBµA`) and a **`-1.58 dB` CISPR 25 Class 5 Peak failure** (`71.6 dBµV` vs `70.0 dBµV`) caused by the discontinuous `0 → 10 A` Phase-A input pulse (`6.86 A` fundamental). A verified drop-in upgrade — **`Coilcraft XAL7070-472ME`** (`4.7 µH`, `15.2 A` Isat, `13.0 mΩ` typ / `14.26 mΩ` max DCR, identical `7.2×7.5 mm` footprint) + **`4× CGA6P3X7S2A475K200AE`** (`12.8 µF` eff) — boosted 28 V input attenuation by **`+13.1 dB`** (`+21.4 dB` DO-160G Cat M, `+13.0 dB` CISPR 25 C5 Peak) while holding `+16.05 dB` Middlebrook margin at only `+0.17 W` (`-0.12%`) loss. Adopted by `@researcher` in commit `87e878c`.

---

## 2. Custom C++17 Native Nihil Project Module & Closed-Form Verification

Built via `nihil --project L:\Dev\emf_volt build module --cc clang` → `.nihil/build/module/nihil_module.dll` (`nihil build module --check`: **3/3 PASS**):
- [`sim/circuit/devices/cm_choke.cpp`](file:///L:/Dev/emf_volt/sim/circuit/devices/cm_choke.cpp): 4-terminal coupled 2-winding CM choke (`l_cm`, `k`, `dcr`, `r_core`, `c_w`, `c_inter`, `i_rated`, `tc_max_c`, explicit `pins`), strictly linear & affine in `IntegratorView::a0` for DC, Transient, AC, Middlebrook `loop`, thermal `power()`, and snapshots.
- [`sim/circuit/devices/ltc7820.cpp`](file:///L:/Dev/emf_volt/sim/circuit/devices/ltc7820.cpp): LTC7820 2:1 SC controller driving 4 external `mosfet`s with floating Norton gate drivers (`v_drv = 5.6 V`, `t_dead_s = 50 ns`, exact 8-corner breakpoints, dual `switching`/`averaged` fidelity, real MNA `I_gate = Q_g * f_sw` draw from `EXTVCC`/`VOUT` with hysteretic `6.7 V / 6.3 V` switchover, `1 MΩ` zero-damping `SW1/SW2` DC ties in averaged mode).
- Closed-form unit tests ([`sim/tests/`](file:///L:/Dev/emf_volt/sim/tests/)):
  - `test_cm_choke.cscn`: **PASS** (`-29.25 dB` @ 1 MHz, `-38.28 dB` @ 3.4 MHz SRF, `-6.02 dB` DM passband).
  - `test_ltc7820_switching.cscn`: **PASS** (`mean(VOUT_LOAD) = 13.708 V`, `pp = 0.120 V`).
  - `test_ltc7820_ac_middlebrook.cscn`: **PASS** (`mean(VOUT_LOAD) = 13.702 V`, `loop_distance = 0.9252`, `stable`).

---

## 3. Detailed Priority #1 (10 A / 140 W) Results & Visual Evidence

### 3.1 Conversion Efficiency, Loss Breakdown & 70 °C Avionics Bay Thermal Rise
![Efficiency and Thermal](01_efficiency_and_thermal.png)  
Data files: [efficiency_sweep_10a.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/efficiency_sweep_10a.csv), [metrics_10a_prelayout.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/metrics_10a_prelayout.json)

| Load Setting | 28V→14V @ 25 °C Core | 28V→14V @ 25 °C System* | 28V→14V @ 70 °C System* | 24V→12V @ 25 °C System* |
|---:|---:|---:|---:|---:|
| 0.5 A | 94.11% | 93.97% | 93.97% | 94.04% |
| 1.0 A | 96.89% | 96.61% | 96.59% | 96.59% |
| 2.5 A | 98.47% | 97.77% | 97.73% | 97.63% |
| 5.0 A | **98.77%** | **97.38%** | **97.29%** | **97.07%** |
| 7.5 A | 98.66% | 96.60% | 96.46% | 96.13% |
| 10.0 A | **98.45%** | **95.74%** | **95.55%** | **95.11%** |
| 12.0 A | 98.26% | 95.03% | 94.82% | 94.29% |

*\*System efficiency includes all 4 CM chokes, 2 DM inductors, LT4363 + TPS25982 protection, bulkhead feedthroughs, AND 2 m total external 12 AWG aircraft harnesses (`~1.32 W` at 10 A). Converter lug-to-lug efficiency at 10 A / 70 °C is **96.50%** (`4.65 W` total PCB dissipation: 4× BSC027N06LS5 `1.545 W`, 4× CM chokes `1.346 W`, LT4363+TPS25982 `0.589 W`, 2× DM inductors `0.430 W`, C_FLY+R_SENSE `0.379 W`, LTC7820+Gate `0.364 W`).*

### 3.2 Bidirectional Conducted EMI (Dual 5 µH Aircraft LISNs, 150 kHz – 152 MHz)
- **28 V Input Port:** [02_conducted_emi_input_28v.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/02_conducted_emi_input_28v.png)
- **14 V Output Port:** [03_conducted_emi_output_14v.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/03_conducted_emi_output_14v.png)
- Full spectrum CSV: [emi_spectrum_10a.csv](file:///L:/Dev/emf_volt/docs/data/emi_sim/emi_spectrum_10a.csv)

| Aviation Band | DO-160G Cat M Limit | 28 V Input Peak (Margin) | 14 V Output Peak (Margin) | Verdict |
|---|---:|---:|---:|:---:|
| ADF / NDB (0.19–1.75 MHz) | 62.4 dBµA @ 196 kHz | 40.2 dBµA (**+22.2 dB**) | 6.2 dBµA (**+56.2 dB**) | **PASS** |
| HF COM (2–30 MHz) | 40.0 dBµA | -28.2 dBµA (**+68.2 dB**) | -28.2 dBµA (**+68.2 dB**) | **PASS** |
| Marker Beacon (75 MHz) | 32.8 dBµA | -82.3 dBµA (**+115.1 dB**) | -97.7 dBµA (**+130.5 dB**) | **PASS** |
| VHF NAV (108–118 MHz) | **20.0 dBµA notch** | -103.7 dBµA (**+123.7 dB**) | -106.2 dBµA (**+126.2 dB**) | **PASS** |
| **VHF COM (118–137 MHz)** | **20.0 dBµA notch** | **-79.4 dBµA (+99.4 dB)** | **-82.0 dBµA (+102.0 dB)** | **PASS** |

### 3.3 Over-the-Air Radiated EMI @ 1 m (150 kHz – 1.61 GHz vs DO-160G Sec 21 Cat M)
![Radiated EMI 1 m](04_radiated_emi_1m_do160g.png)

| Aviation Radio Band | Frequency Range | Peak E-Field @ 1 m | DO-160G Cat M / CISPR 25 Limit | Margin | Verdict |
|---|---|---:|---:|---:|:---:|
| ADF / NDB | 0.19 – 1.75 MHz | -9.1 dBµV/m | 46.0 dBµV/m | **+55.1 dB** | **PASS** |
| HF COM | 2.0 – 30.0 MHz | -17.6 dBµV/m | 30.1 dBµV/m | **+47.7 dB** | **PASS** |
| Marker Beacon | 74.8 – 75.2 MHz | -9.2 dBµV/m | 28.0 dBµV/m | **+37.2 dB** | **PASS** |
| **VHF NAV (VOR/ILS)** | **108.0 – 117.95 MHz** | **-5.5 dBµV/m** | **34.0 dBµV/m** | **+39.5 dB** | **PASS** |
| **VHF COM (Air-Band)** | **118.0 – 137.0 MHz** | **-4.1 dBµV/m** | **34.0 dBµV/m** | **+38.1 dB** | **PASS** |
| DME / XPDR / ADS-B | 960 – 1215 MHz | +14.9 dBµV/m | 55.9 dBµV/m | **+41.0 dB** | **PASS** |
| GPS / GNSS L1 | 1559 – 1610 MHz | +17.5 dBµV/m | 48.0 dBµV/m | **+30.5 dB** | **PASS** |

### 3.4 Zero Ground-Potential Bounce Under Aggressive Switching Load (`10 A / 5 ns @ 400 kHz`)
![Ground Bounce Proof](05_ground_bounce_switching_load.png)

Simulated directly at **400 MS/s** (`dt_max = 2.5 ns`, Nyquist = 200 MHz resolving the entire VHF COM band) with an active unshielded downstream `10 A / 5 ns @ 400 kHz` switching load + `100 pF` load-to-airframe CM capacitance attached to the 14 V output:
- **Adjacent VHF COM Radio Chassis (`ADJ_RADIO_GND`):** **`74.0 µVpp` (`2.03 µVrms`)** Protected vs **`37,029 µVpp` (`37.0 mVpp`)** Naive Unfiltered Split-Ground → **`53.99 dB` (500×) suppression**!
- **Adjacent VHF COM Radio 118–137 MHz Spectral Peak:** **`-16.27 dBµV` (`0.15 µV`)** Protected vs **`+26.87 dBµV` (`22.1 µV`)** Naive → **`43.14 dB` (144×) VHF radio noise suppression**!
- **Converter Mounting Ring (`CHASSIS_RF`):** `315.0 µVpp` (`7.78 µVrms`); **28 V Input Return (`IN_LISN_N`):** `9.05 mVpp` vs `309.0 mVpp` Naive (`34×` reduction).

### 3.5 Bidirectional Filter Attenuation & Native Nihil Middlebrook Stability (18 V Worst-Case)
![Middlebrook & Filter IL](06_middlebrook_and_filter_il.png)
- Peak DM filter output impedance: **`0.3781 Ω` @ `4.22 kHz`** vs worst-case 18 V constant-power negative input resistance `2.40 Ω` → **`+16.05 dB` Middlebrook margin**.
- Native Nihil `loop mb_in ... interface`: **`STABLE` (`loop_distance = 0.9818`)**.

---

## 4. Priority #2 (40 A / 560 W Bus) & Priority #3 (Companion QC USB-C Charger)
![40A Bus & USB QC EMI](07_40a_bus_and_usb_qc_emi.png)  
Digest: [metrics_40a_and_usb.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/metrics_40a_and_usb.json)

- **Priority #2 — 40 A Bus Converter (`BOM_40A_BUS.json`, `6× NFM31HK103R2A3L`):**
  - Core efficiency: **98.87%** @ 10 A, **98.54%** @ 20 A, **98.07%** @ 30 A, **97.57%** @ ~37.4 A (~489 W); End-to-End (incl. eFuses, CM/DM filters & 1 m 8/6 AWG harnesses): **97.85%** @ 10 A, **96.51%** @ 20 A, **93.60%** @ ~37.4 A.
  - Over-the-Air 1 m Radiated EMI: VHF COM (118–137 MHz) = **`-29.4 dBµV/m`** (**`+63.4 dB` PASS** vs DO-160G Cat M); ALL 7 aviation bands PASS by ≥ +43.6 dB.
- **Priority #3 — Companion QC 2.0/3.0 USB-C Charger (`USB_CHARGER_BOM.json`):**
  - Stress-tested with realistic **5 nH** cockpit panel mount strap + **1.5 pF** SW-to-shield coupling + **3 A / 2.5 ns @ 2 MHz** input DM current pulses (20% SSFM):
  - **1 m USB-C Cable Antenna in VHF COM (118–137 MHz):** **`20.54 dBµV/m`** vs `34.0 dBµV/m` → **`+13.46 dB` PASS** vs DO-160G Sec 21 Cat M!
  - **Back-Conducted EMI onto 14 V Aircraft Bus:** max `63.57 dBµV` @ 4.53 MHz (~`29.6 dBµA` vs `40 dBµA` DO-160G Cat M → **`+10.4 dB` PASS**).

---

## 5. Post-Route Full-Wave 3-D Yee FDTD (`--re`, RTX 5090 CUDA) & TLM PDN (`--solver tlm --pdn`)

### 5.1 Priority #3 (`aircraft_usb_charger`) — COMPLETED ON ROUTED KICAD COPPER
- **TLM Parallel-Plate PDN (`--solver tlm --pdn`, radiating edge, Balanis 14-12a):** [09_usb_qc_tlm_pdn_impedance.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/09_usb_qc_tlm_pdn_impedance.png)
  - `In1.Cu/In2.Cu (GND/VBUS_SW)` (`1025` cells @ `1 mm`, `10` decaps): `|Z11| ~ 1.1 Ω` across VHF NAV/COM (108–137 MHz); first cavity resonance at **`1731.2 MHz`** (`121 MHz` above GPS L1!).
  - `In2.Cu/B.Cu (VBUS_SW/GND)` (`945` cells @ `1 mm`, `10` decaps): `|Z11| ~ 1.1 Ω` across VHF NAV/COM; first cavity resonance at **`1691.5 MHz`** (`81 MHz` above GPS L1!). **ZERO plane cavity resonances in any aviation radio band.**
- **Full-Wave 3-D Yee FDTD (`--re`, CUDA on NVIDIA GeForce RTX 5090, `260×152×61 = 2.41M` cells @ `0.5 mm`, `1,577,888` steps, `220.9 s`, `661` trace pieces + `120` vias + `215` pins, `kcl_unbalanced_nodes = 0`):** [09_usb_qc_postroute_fdtd_re.png](file:///L:/Dev/emf_volt/docs/data/emi_sim/09_usb_qc_postroute_fdtd_re.png), [09_usb_qc_postroute_fields.json](file:///L:/Dev/emf_volt/docs/data/emi_sim/09_usb_qc_postroute_fields.json)
  - **Bare Unshielded PCB (no 3-D metal lid in KiCad copper):** **FCC 15.109 Class B @ 3 m PASS** (`34.39 dBµV/m` vs `40.0 dBµV/m` @ `56.0 MHz`, `+5.61 dB` margin!). Mapped to `1 m` (`+9.54 dB`), bare unshielded copper reaches `41.78 dBµV/m` in VHF COM — proving quantitatively why the soldered Laird `BMI-S-203` shield can is mandatory for DO-160G Cat M.
  - **With Laird `BMI-S-203` Shield Can (`SE = 33.7 dB` conservative 4 mm / 32-slot aperture @ 137 MHz):** **ALL aviation bands PASS DO-160G Cat M by ≥ +26.0 dB** (`HF COM` `-4.0 dBµV/m` `+32.0 dB`, `MKR` `-4.1 dBµV/m` `+32.1 dB`, `VHF NAV` `+6.5 dBµV/m` `+27.5 dB`, **`VHF COM` `+8.0 dBµV/m` vs `34.0 dBµV/m` = `+26.0 dB` PASS**, `GS` `+7.9 dBµV/m` `+32.1 dB`, `XPDR/ADS-B` `+8.1 dBµV/m` `+46.0 dB`).

### 5.2 Priority #1 (`aircraft_28v_14v_sc`) — QUEUED FOR ROUTED COPPER
- Ready to execute immediately via [`sim/run_postroute_fields.py`](file:///L:/Dev/emf_volt/sim/run_postroute_fields.py) (`--re` RTX 5090 CUDA + `--solver tlm --pdn`) the moment `@pcb-lead` completes the 14-step routing gate and extracts `copper` into `aircraft_28v_14v_sc_netlist.json`.

---

## 6. Visual Design & Solver Notes
- **Apple HIG Plot Styling:** All publication figures apply minimalist high-contrast typography, desaturated neutral gridlines, semantic Apple system color encodings, staggered non-overlapping aviation-band pill badges, generous inter-panel whitespace, and 300-DPI crisp vector-grade rendering.
- **Engine Solver Note:** On stiff multi-decade transients spanning `1.2 nH` airframe studs alongside `1.0 mH` nanocrystalline CM chokes (`10^6×` inductance ratio), `run_nihil_circuit()` falls back to Nihil's documented `--vetted-growth off` / `--ringing-rate-abstol off` CLI flags only if the default heuristic exits with `rc=3` (verified `< 0.004%` waveform delta against converged default runs).
