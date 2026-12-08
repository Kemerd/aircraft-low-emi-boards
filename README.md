# aircraft-low-emi-boards

[![Status: Work In Progress](https://img.shields.io/badge/STATUS-🚧_WORK_IN_PROGRESS_—_ACTIVE_DEVELOPMENT-orange?style=for-the-badge)](https://github.com/Kemerd/aircraft-low-emi-boards/commits/dev)
[![EMC Target: RTCA DO-160G Cat M](https://img.shields.io/badge/EMC_Target-DO--160G_Sec_21_Cat_M_(34_dBµV%2Fm)-0A84FF?style=for-the-badge)](docs/architecture/EMI_BUDGET_DO160G.md)
[![Hardware License: CERN-OHL-P v2](https://img.shields.io/badge/Hardware-CERN--OHL--P--2.0-30D158?style=for-the-badge)](LICENSE-HARDWARE)
[![Software License: MIT](https://img.shields.io/badge/Code_%26_Sim-MIT-5E5CE6?style=for-the-badge)](LICENSE)

**Zero radio hash. Zero ground bounce. Maximum efficiency.**

Cheap off-the-shelf DC/DC converters turn an aircraft VHF COM into a chainsaw and a 1-meter USB charging cable into a 121.5 MHz jammer. **`aircraft-low-emi-boards`** is an open-source, generator-first suite of **five ultra-low-EMI avionics PCBs** and **five slim, zero-CNC `PA612-CF15` 3D-printed housings** standardized on **US Imperial `#4-40/#6-32/#8-32/#10-32` shop hardware** — engineered for composite **and** aluminum airframes, verified against **RTCA/DO-160G Section 21 Category M** across all **10 modern aviation & cockpit wireless bands (`108 MHz – 5.85 GHz`)**, and built for turnkey **JLCPCB / LCSC** ordering.

> [!WARNING]
> **🚧 WORK IN PROGRESS — PUSHING LIVE ON `dev` AS WE BUILD:**
> This repository is under active engineering right now. We are publishing in the open as we route copper, run RTX 5090 3-D Yee FDTD electromagnetic field solves, tune enclosures, and fix DRC/thermal findings. **`dev` is intentionally the default branch** so you can watch the full engineering loop unfold — **do not order any board until its row in the Live Status Dashboard below flips to `LOCKED / FAB-READY`.**

> [!CAUTION]
> **EXPERIMENTAL AVIATION DISCLAIMER (NON-TSO'd / NON-PMA'd):**
> Nothing in this repository is FAA TSO'd, PMA'd, or certified for type-certificated aircraft. These designs are strictly for **Experimental / Amateur-Built (E-AB)** aircraft, bench testing, and educational use. You — the builder — own fabrication inspection, bench qualification, ground/flight RF interference checks across every COM/NAV/GPS/ADS-B frequency in your ship, and airworthiness sign-off.

---

## Live Status Dashboard (5 Boards + 5 Zero-CNC `PA612-CF15` Housings)

| # | Target | Role & Key Specs | Current Status (`dev`) | Verified Artifacts |
|---|---|---|---|---|
| **1** | **`aircraft_28v_14v_sc`** | **10 A / 140 W Ultra-Compact 28V→14V Converter** — `118 × 56 mm`, 6L `[2,1,1,1,1,2]` oz ENIG, `LTC7820` 2:1 SC @ `202.2 kHz`, `Laird BMI-S-206` shield can + `2.4 mm` via fence, `LT4363-2` + `TPS259827O` auto-retry eFuses (zero one-time fuses), bolted ring-terminal studs (Rev B Imperial: **Keystone `8199` `#6-32` 30 A**), dual-stage `PLT10HH` SMD CM + `XAL7070`/`XAL1010` DM filters | 🟡 **WIP — Post-Route Gate & FDTD** *(0 ERC / 0 DRC routed; 10-band pre-layout EMI/ground-bounce/thermal ALL PASS)* | [Architecture](docs/architecture/ARCHITECTURE.md) · [BOM](docs/architecture/BOM_SPEC.json) · [EMI Report](docs/data/emi_sim/README.md) |
| **1B** | **`aircraft_28v_14v_enclosure`** | **Featherweight Vented Housing (10 A)** — `124.0 × 62.0 × 28.5 mm` core, 2 support-free **`PA612-CF15`** parts (**`63.01 g`** polymer / **`196.50 g`** flight-ready w/ PCBA), **zero Allen keys / zero inserts / zero loose standoffs**, US SAE Phillips pan (`#4-40` PCB + copper `CHASSIS_RF` lug, `#6-32` self-tap lid, `#8-32` captive studs), open-top `11/32"`/`7 mm` socket bays, `1,823 mm²` IP2X vents | 🟢 **LOCKED & VERIFIED (Phillips-Only `PA612-CF15`)** *(`0/990` clashes, `0.00 mm²` overhang, `20`-step guide PASS)* | [Build Guide](docs/cad/BUILD_GUIDE.md) · [CAD Spec](docs/cad/MATERIAL_AND_MECHANICAL_SPEC.md) · [STEP / STL](cad/aircraft_28v_14v_enclosure/out/) · [Renders](#10-a-featherweight-pa612-cf15-enclosure-renders-locked--verified) |
| **2** | **`aircraft_40a_bus`** | **40 A / 560 W High-Amperage "12V Bus" Converter** — `212 × 86 mm`, 6L all-2 oz ENIG, single `LTC7820` + 8× `BSC027N06LS5` (zero beat-frequency EMI!), `LT4363-2` + `LM5069-2` auto-retry eFuses, bolted male `#10-32` studs (updating from Rev A M5 REDCUBEs), **45.5 A** DER-01 / **48.5 A** untouched / **58.5 A** bench headroom | 🟡 **WIP — Routing & 14-Step Gate** *(WIP PCB committed; 0 ERC / 0 placement DRC, 8/8 pre-route & 10-band EMI PASS)* | [WIP PCB](pcb/aircraft_40a_bus/) · [40 A Arch](docs/architecture/ARCHITECTURE_40A_BUS.md) · [Max-Amp Ladder](docs/architecture/MAX_AMP_HEADROOM_40A.md) · [BOM](docs/architecture/BOM_40A_BUS.json) |
| **2B** | **`aircraft_40a_bus_enclosure`** | **Zero-Custom-Metal Commodity-Heatsink Housing (40 A Rev B)** — Drop-in `$6–$9` **`120 × 69 × 36 mm`** aluminum extrusion (`298 g`, **0 drilled/tapped holes!**) + `$2–$3` `1.5 mm` `6 W/m·K` pad + **`~191 g` sliced `PA612-CF15`** cradle/shroud (`8 mm` open fin plenum, `25.7×` SF @ `20 G`, **`$0` custom metal!**) + captive male `#10-32 × 3/4"` C36000 brass studs pointing UP + Phillips-only SAE HW (**`~910 g` (`2.01 lb`)** flight-ready — `−700 g` vs `SK 49`!) | 🟢 **LOCKED & VERIFIED (Zero-Custom-Metal `PA612-CF15`)** *(`0/4,095` clashes, `0.00 mm²` overhang, `31`-step guide PASS)* | [Build Guide](docs/cad_40a/BUILD_GUIDE.md) · [40 A CAD Spec](docs/cad_40a/MATERIAL_AND_MECHANICAL_SPEC.md) · [STEP / STL](cad/aircraft_40a_bus_enclosure/out/) · [Renders](#40-a-zero-custom-metal-commodity-heatsink--enclosure-renders-locked--verified) |
| **3** | **`aircraft_usb_charger`** *(Rev B.1)* | **Ultra-Compact Universal `6–33 V` (14 V & 28 V) Avionics QC 3.0 + USB-PD 3.0 Charger** — `58.0 × 26.0 × 1.6 mm`, 4L `[2,1,1,2]` oz ENIG double-sided SMT, `LT8640S` Silent Switcher 2 @ `2.0 MHz` + `CYPD3175` + `BMI-S-202` shield + IPX8 USB-C + panel breakout `J3` + `ON/OFF` header (`45/45` LCSC live in-stock; bare-copper FDTD passes DO-160G Cat M!) | 🟡 **WIP — Rev B.1 (`6–33 V` + 3 Audit Fixes)** *(Upgrading to `6–33 V` universal 14V/28V + `>=0.17 mm` 2 oz tracks, `VIN_IN` moat trim & `D3` `/FLT` feed — hold ordering until Rev B.1!)* | [Design](docs/usb_charger/USB_CHARGER_DESIGN.md) · [WIP PCB / Fab](pcb/aircraft_usb_charger/) · [PCB Renders](#board-3--aircraft_usb_charger-rev-b-58--26-mm-wip--rev-b1-audit-fixes) · [Copper Chains](docs/usb_charger/chains/aircraft_usb_charger_copper_chains.json) |
| **3B** | **`aircraft_usb_charger_enclosure`** | **Featherweight Wing / Overhead / Panel Sleeve (USB-C)** — `63.6 × 31.6 × 17.2 mm` core, 2 support-free **`PA612-CF15`** parts (**`16.79 g`** polymer / **`41.33 g` (`1.46 oz`)** flight-ready w/ PCBA), **zero Allen keys / zero inserts** (`#2-56` & `#6-32` Phillips pan only!), split flush USB-C bay + `J3`/`J4` plug clearances (`11.4 mm` mated), `442.8 mm²` IP2X vents | 🟢 **LOCKED & VERIFIED (Phillips-Only `PA612-CF15`)** *(`0/378` clashes, `0.00 mm²` overhang, `15`-step guide PASS)* | [Build Guide](docs/cad_usb/BUILD_GUIDE.md) · [USB CAD Spec](docs/cad_usb/MATERIAL_AND_MECHANICAL_SPEC.md) · [STEP / STL](cad/aircraft_usb_charger_enclosure/out/) · [Renders](#usb-c-featherweight-pa612-cf15-enclosure-renders-locked--verified) |
| **4** | **`aircraft_radio_filter`** + **`_enclosure`** | **Universal 14V / 28V (`11–33 VDC`) 6-Ch Passive Avionics RF Firewall + Embossed `PA612-CF15` Box** — `120 × 168 mm`, 4L 2 oz, **100% passive**, zero ground loops, **25× Keystone `8191` `#6-32` bolted ring studs (`LCSC C238175`)**: **CH1** GTN 650 COM1 (`10 A`), **CH2** GTR 205 COM2 (`10 A`), **CH3** GTN Main/GPS (`8 A`), **CH4** GTN VLOC (`8 A`), **CH5** ADS-B/XPDR (`8 A`), **CH6** Dedicated GPS/Audio/Aux (`8 A`); `5.0SMDJ33CA` default (`18CA` 14V-only drop-in) | 🟡 **WIP — Spec, Imperial BOM & Native S21/Crosstalk Verified PASS; PCB & CAD Queued** | [RF Firewall Spec](docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md) · [LCSC BOM](docs/radio_filter/BOM_RADIO_FILTER.json) · [S21 Plot](#board-4--universal-14v--28v-6-channel-avionics-rf-firewall-verified-native-s21--crosstalk) |
| **5** | **`pwm_amp_anti_emf`** + **`_enclosure`** | **Anti-EMF / Ultra-Low-EMI PWM Motor & Load Amplifier + Slim `PA612-CF15` Box** — `140 × 64 mm`, 4L 2 oz ENIG, soldered `BMI-S-230` RF shield can + `≤ 2.4 mm` via fence, **Keystone `8191` `#6-32` bolted power/motor studs**, 4× self-resetting PTCs (control + bidirectional motor outputs), tuned gate slew-rate + RC snubber, bidirectional NiZn CM/DM + output wire antenna choking across `108 MHz – 5.85 GHz` | 🟡 **WIP — Closing 14-Step Gate, 4× PTC Upgrade & Box CAD** *(WIP PCB committed; `4/4` sim & `4/4` copper chains PASS, `44/44` LCSC in-stock)* | [WIP PCB](pcb/pwm_amp_anti_emf/) · [Cost & Stud Spec](docs/architecture/COST_AND_BUILD_SUMMARY.md) |

---

## Visual Preview (Committed Verified Renders & Native Physics Plots)

### Board #3 — `aircraft_usb_charger` Rev B (`58 × 26 mm`, WIP — Rev B.1 Audit Fixes)

| 3D Isometric Assembly (`58.0 × 26.0 mm`, `BMI-S-202` Shield, IPX8 USB-C, `45/45` LCSC In-Stock) | Top Copper & Silkscreen (`2 oz` ENIG, `<= 2.5 mm` Via Fence, `2.0 mm` Quarantine Moat) | Bottom Copper (`B.Cu`, `3/3` Copper Chains PASS `6.4–16.9 °C` @ `3.75 A`) |
|---|---|---|
| ![USB Charger Rev B 3D Iso](docs/usb_charger/aircraft_usb_charger_3d_iso.png) | ![USB Charger Rev B Top](docs/usb_charger/aircraft_usb_charger_top.png) | ![USB Charger Rev B Bottom](docs/usb_charger/aircraft_usb_charger_bottom.png) |

*(WIP Rev B fab preview in [`pcb/aircraft_usb_charger/fab/`](pcb/aircraft_usb_charger/fab/) — **hold ordering until Rev B.1** lands the 3 independent audit fixes: `>= 0.17 mm` 2 oz outer tracks, trimmed `VIN_IN` input moat, and `D3` `/FLT` LED feed!)*

### USB-C Featherweight `PA612-CF15` Enclosure Renders (Locked & Verified)

| Isometric Assembly (`16.8 g` `PA612-CF15` / `41.3 g` Flight-Ready, `0/378` Clashes) | Dimensioned Exploded Engineering Sheet (`15`-Step [Build Guide](docs/cad_usb/BUILD_GUIDE.md) PASS) |
|---|---|
| ![USB PA612-CF15 Enclosure Isometric Hero](docs/cad_usb/usb_enclosure_iso_hero.png) | ![USB PA612-CF15 Engineering Sheet](docs/cad_usb/usb_enclosure_engineering_sheet.png) |
| **Top IP2X Vents, `J3`/`J4` Breakout Clearances & `#6-32` Self-Tap Lid** | **Bottom View: Zero Allen Keys (Phillips Pan Only) & `#6-32` Wing/Panel Ears** |
| ![USB PA612-CF15 Top Vents](docs/cad_usb/usb_enclosure_top_vents.png) | ![USB PA612-CF15 Bottom Studs](docs/cad_usb/usb_enclosure_bottom_studs.png) |

### 10 A Featherweight `PA612-CF15` Enclosure Renders (Locked & Verified)

| Isometric Assembly (`63.0 g` `PA612-CF15` / `196.5 g` Flight-Ready, `0/990` Clashes) | Dimensioned Exploded Engineering Sheet (`20`-Step [Build Guide](docs/cad/BUILD_GUIDE.md) PASS) |
|---|---|
| ![10A PA612-CF15 Enclosure Isometric Hero](docs/cad/enclosure_iso_hero.png) | ![10A PA612-CF15 Engineering Sheet](docs/cad/enclosure_engineering_sheet.png) |
| **Top IP2X Exhaust Vents, `#6-32` Self-Tap Lid & Open-Top Socket Bays** | **Captive `#8-32` Mounting Studs, Integral PCB Bosses & Copper `CHASSIS_RF` Lug** |
| ![10A PA612-CF15 Top Vents](docs/cad/enclosure_top_vents.png) | ![10A PA612-CF15 Bottom Studs](docs/cad/enclosure_bottom_studs.png) |

### 40 A Zero-Custom-Metal Commodity-Heatsink & Enclosure Renders (Locked & Verified)

| Isometric Assembly (`$7` `120×69×36 mm` HS + `PA612-CF15`, `~910 g` Sliced, `0/4,095` Clashes) | Bottom Drop-In Commodity Heatsink, `8 mm` Air-Gap Cradle & `H5` Copper RF Lug |
|---|---|
| ![40A Rev B Zero-Custom-Metal Isometric Hero](docs/cad_40a/enclosure_40a_iso_hero.png) | ![40A Rev B Bottom Commodity Heatsink](docs/cad_40a/enclosure_40a_bottom_heatsink.png) |
| **Dimensioned Exploded Engineering Sheet (`91` Parts, `31`-Step [Build Guide](docs/cad_40a/BUILD_GUIDE.md))** | **Top IP2X Vents, `D16/D17` LED Ports & Male `#10-32` Brass Studs (`3/8"` Socket Bays)** |
| ![40A Rev B Engineering Sheet](docs/cad_40a/enclosure_40a_engineering_sheet.png) | ![40A Rev B Top Vents and Male Studs](docs/cad_40a/enclosure_40a_top_vents.png) |

---

### Verified Native EMI, Ground-Bounce & Thermal Plots

Every plot below is produced from real physics — native circuit/transient/AC solvers with compiled C++17 `cm_choke` and `ltc7820` device models ([`sim/circuit/devices/`](sim/circuit/devices/)) and RTX 5090 CUDA full-wave 3-D Yee FDTD / TLM solvers. Zero hand-drawn curves, zero fake pass numbers.

| 10 A Radiated E-Field @ 1 m Across All 10 Modern RF Bands (`108 MHz – 5.85 GHz`) | Direct `10 A / 5 ns @ 400 kHz` Switching-Load Ground-Bounce Proof (`65.2 dB` VHF Suppression) |
|---|---|
| ![DO-160G Cat M Radiated EMI 1m](docs/data/emi_sim/04_radiated_emi_1m_do160g.png) | ![Ground Bounce Proof](docs/data/emi_sim/05_ground_bounce_switching_load.png) |
| **10 A Conversion Efficiency (`98.46%` Core / `96.50%` Lug) & `70 °C` Bay Thermal Soak** | **40 A Bus (`+61.5 dB` VHF COM) & Rev B USB-C 1 m Cable (`+13.6 dB` VHF COM) EMI** |
| ![Efficiency and Thermal](docs/data/emi_sim/01_efficiency_and_thermal.png) | ![40A Bus and USB QC EMI](docs/data/emi_sim/07_40a_bus_and_usb_qc_emi.png) |

### Board #4 — Universal 14V / 28V 6-Channel Avionics RF Firewall (Verified Native S21 & Crosstalk)

![6-Ch Avionics Radio Filter Native S21 and Crosstalk Proof](docs/data/emi_sim/11_radio_filter_s21_and_isolation.png)

*(Native 50 Ω CM/DM S21 across `150 kHz – 6.0 GHz` @ 800 pts/dec with `50 fF` barrier fringing, `11 V` cranking Middlebrook stability, and 400 MS/s direct-bus `10 A / 5 ns` CH5 ADS-B TX → CH3 WAAS GPS crosstalk proof: **`109.3 dB` VHF COM CM**, **`84.2 dB` GPS L1 CM**, **`80.1 dB` 2.4 GHz BT/Wi-Fi CM**, **`105.3 dB` VHF power / `81.9 dB` VHF GND isolation**!)*

### Post-Route RTX 5090 3-D Yee FDTD & TLM PDN (`aircraft_usb_charger` Rev A Baseline)

| Full-Wave 3-D Yee FDTD Radiated Emissions (`2.41M` Cells @ `0.5 mm`, Bare Copper vs. Limits) | Parallel-Plate TLM PDN Impedance (`|Z11| ~ 1.1 Ω` in VHF; First Cavity Mode `1.69 GHz > GPS L1`) |
|---|---|
| ![USB Post-Route FDTD RE](docs/data/emi_sim/09_usb_qc_postroute_fdtd_re.png) | ![USB TLM PDN Impedance](docs/data/emi_sim/09_usb_qc_tlm_pdn_impedance.png) |

*(Additional committed spectra & audits: [28 V Input Conducted LISN](docs/data/emi_sim/02_conducted_emi_input_28v.png) · [14 V Output Conducted LISN](docs/data/emi_sim/03_conducted_emi_output_14v.png) · [Middlebrook Stability & Bidirectional Filter IL](docs/data/emi_sim/06_middlebrook_and_filter_il.png) · [10 A Enclosure Clash Audit](docs/cad/enclosure_clash_check.png) · [40 A Enclosure Clash Audit](docs/cad_40a/enclosure_40a_clash_check.png). Post-route PCB 3D renders and GPU FDTD plots for 10 A v2, 40 A bus, Rev B USB, 6-ch RF Firewall, and Anti-EMF PWM Amp will drop right here as each board closes its 14-step gate!)*

---

## Key Verified Engineering Metrics

### 1. Priority #1 — 10 A / 140 W Converter (`aircraft_28v_14v_sc` v2, `118 × 56 mm`)

Source: [`docs/data/emi_sim/README.md`](docs/data/emi_sim/README.md) · [`metrics_10a_prelayout.json`](docs/data/emi_sim/metrics_10a_prelayout.json)

| Metric | Condition / Standard | Verified Result | Target / Limit | Margin |
|---|---|---:|---:|---:|
| **Core Efficiency (28V→14V)** | `10 A`, `25 °C` (`VIN_CORE → VOUT_CORE`) | **98.46%** *(98.78% @ 5 A)* | ≥ 97.0% | **+1.46%** |
| **Lug-to-Lug Efficiency** | `10 A`, **`70 °C` avionics bay** (`4.65 W` total PCB loss) | **96.50%** | ≥ 96.0% | **+0.50%** |
| **70 °C Bay Thermal Soak** | 60 s 2-D grid: `Board / FETs / LTC7820` | **92.9 / 97.5 / 94.7 °C** | `125 / 150 / 125 °C` | **+30.3 to +68.8 K** |
| **Conducted EMI (Dual 5 µH LISN)** | DO-160G Sec 21 Cat M (`150 kHz – 152 MHz`, IN / OUT) | **35.6 / 42.1 dBµA** | `50.3 dBµA` | **+14.7 / +8.2 dB** |
| **VHF COM Conducted Notch** | `118 – 137 MHz` (`28 V IN` / `14 V OUT`) | **-77.6 / -81.2 dBµA** | `20.0 dBµA` | **+97.6 / +101.2 dB** |
| **VHF NAV & COM Radiated @ 1 m** | `108 – 117.95` & `118 – 137 MHz` (DO-160G Cat M) | **-9.7 / -8.4 dBµV/m** | `34.0 dBµV/m` | **+43.7 / +42.4 dB** |
| **GPS L1 / ADS-B / Wi-Fi @ 1 m** | All 10 modern bands (`108 MHz – 5.85 GHz`) | **+13.1 dBµV/m** *(GPS L1)* | `48.0 dBµV/m` *(GPS L1)* | **+34.9 to +45.5 dB** |
| **Direct-Load Ground Bounce** | `10 A / 5 ns @ 400 kHz` (NO output LISN, `14.3 A pp` surge) | **60.3 µVpp** (`-36.7 dBµV` VHF) | vs. `56.8 mVpp` Naive | **59.5 dB** *(65.2 dB VHF)* |
| **Middlebrook Stability** | Worst-case `18 V` cranking (`ac` + native `loop`) | `Z_pk = 0.273 Ω`, `dist = 1.006` | `R_neg = 2.40 Ω`, `dist ≥ 0.5` | **+18.86 dB** |

### 2. Priority #2 — 40 A / 560 W Bus Converter + Composite-Airframe Standalone Heatsink (`SK 49 100 SA`)

Zero aluminum aircraft shelf needed: designed from the ground up for **composite / fiberglass / carbon / wood airframes** using a standalone black-anodized **Fischer Elektronik `SK 49 100 SA`** finned heatsink (`0.85 K/W` natural convection / `0.35 K/W` @ `1.5 m/s`) + **Bergquist `GP5000S35`** (`5.0 W/m·K`, `>5,000 VAC`). Source: [`docs/architecture/MAX_AMP_HEADROOM_40A.md`](docs/architecture/MAX_AMP_HEADROOM_40A.md) · [`metrics_40a_and_usb.json`](docs/data/emi_sim/metrics_40a_and_usb.json)

| Operating Regime (Zero Added Parts) | As-Built Untouched (`LM5069` `1.00 mΩ`) | Hardware Ceiling (Shunt-Resized Only) | First Limiting Element |
|---|---:|---:|---|
| **+70 °C Bay Continuous (`DER-01` Full Derating, Fanless)** | **45.5 A** (`~605 W`) | **45.5 A** (`~605 W`) | `L1` / `L11//L12` `ICMS2321` CM chokes (`125 °C`) |
| **+70 °C Bay Continuous (Hard Limit, Fanless `0.85 K/W`)** | **48.5 A** (`55 A` typ) | **49.5 A** (`~655 W`) | `U3` `LM5069` eFuse trip / `EEH-ZA` `105 °C` caps |
| **+70 °C Bay Continuous (Light `1.5 m/s` Air, `0.35 K/W`)** | **48.5 A** (`55 A` typ) | **53.5 A** (`~705 W`) | `L1` `ICMS2321` (`150 °C`) & `PLT10HH` (`53.8 A`) |
| **+25 °C Bench / Cool Cabin (Fanless `0.85 K/W`)** | **48.5 A** (`55 A` typ) | **58.5 A** (`~768 W`) | `L2//L3` `PLT10HH` (`59.0 A`) & `ICMS2321` |
| **Short-Term Burst (`60 s` / `10 s` from 40 A @ +70 °C)** | Clamps at `48.5–55 A` | **60 A (60 s) / 75 A (10 s)** | `L1` (`146.6 °C` @ 60 s) / `BSC027` FETs (`134.7 °C` @ 10 s) |

- **40 A Thermal @ +70 °C Standalone Fanless:** `SK 49` base `90.1–91.7 °C`, 8× `BSC027N06LS5` FETs **`101.5–103.5 °C`** (`+46.5 °C` margin to `150 °C`!), `LTC7820` `97.2 °C`.
- **40 A Radiated EMI (All 10 Modern Bands `108 MHz – 5.85 GHz`):** **PASS by `+41.2 to +96.1 dB`** (`VHF COM = -27.5 dBµV/m`, `+61.5 dB` margin!).

### 3. Board #4 — Universal 14V / 28V 6-Channel Avionics RF Firewall (`aircraft_radio_filter`)

100% passive, zero switching ICs, zero inter-channel ground loops — drop-in protection for a full Garmin stack or any six `11–33 VDC` avionics loads. Source: [`docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md`](docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md) · [`metrics_radio_filter.json`](docs/data/emi_sim/metrics_radio_filter.json)

| Channel | Target Garmin Stack Load (or Any 14V/28V LRU) | Rating (Cont / Pk) | Drop @ Garmin 16 W TX (`14 V`) | Verified Native 50 Ω CM Attenuation (`S21`) |
|---|---|---:|---:|---|
| **`CH1`** | GTN 650 / 650Xi **COM1** (`P1003`) | `10 A` / `12 A` | **`0.075 V`** PCB (`0.105 V` w/ conn) | **`109.3 dB`** VHF COM · **`84.2 dB`** GPS L1 · **`80.1 dB`** 2.4G |
| **`CH2`** | GTR 205 / 205X / GNC 215 **COM2** (`P2051`) | `10 A` / `12 A` | **`0.066 V`** PCB (`0.092 V` w/ conn) | **`109.3 dB`** VHF COM · **`84.2 dB`** GPS L1 · **`80.1 dB`** 2.4G |
| **`CH3`** | GTN 650 / 650Xi **MAIN / WAAS GPS** (`P1001`) | `8 A` / `10 A` | `0.076 V` (`2.80 A` max) | **`109.3 dB`** VHF COM · **`71.3 dB`** GPS L1 · **`69.1 dB`** 2.4G |
| **`CH4`** | GTN 650 / 650Xi **VLOC / NAV** (`P1004`) | `8 A` / `10 A` | `0.032 V` (`1.16 A` max) | **`154.2 dB`** VOR/ILS · **`110.6 dB`** GS · **`+8.46 dB`** 11 V MB |
| **`CH5`** | **ADS-B In/Out Transponder** (GTX 345 / GNX 375) | `8 A` / `10 A` pulse | `0.049 V` (`1.80 A` avg + 250 W TX isolation) | **`88.8 / 56.9 dB`** ADS-B `978/1090` · **`105.3 dB`** CH5→CH3 VHF iso |
| **`CH6`** | **Dedicated GPS / Audio Panel / Aux** (GPS 175 / GMA 245) | `8 A` / `10 A` | `0.063 V` (`2.31 A` max) | **`81.9 dB`** CH5→CH3 GND bounce isolation (`-39.3 dBµV` VHF) |

---

## Per-Unit Production COGS & Flight-Weight Rollup (`Qty 5` / `Qty 25` / `Qty 100`)

**Zero compromise on EMI magnetics:** 100% of all full-spec **Murata `PLT10HH`**, **Vishay `ICMS2321`**, and **Coilcraft `XAL`** chokes stay completely untouched. Savings come strictly from LCSC/JLCPCB Basic & X7R equivalents, Coilcraft Direct & Mouser full-reel pricing, Lead-Free HASL on non-QFN boards (`#4`/`#5`), captive male `#10-32` brass studs on 40 A, and a `$6–$9` commodity `120 × 69 × 36 mm` aluminum heatsink (**`$0` custom metal, `$0` CNC, zero hex/Allen keys, zero heat-set brass inserts**).

Full per-line sourcing playbook, supplier arbitrage table, and US Imperial hardware matrix: **[`docs/architecture/COST_AND_BUILD_SUMMARY.md`](docs/architecture/COST_AND_BUILD_SUMMARY.md)**

| # | Board + Zero-Custom-Metal `PA612-CF15` Enclosure | JLCPCB PCB + SMT + LCSC (`5 / 25 / 100` ea) | Full-Spec Magnetics, Shield & Reel ICs (`5 / 25 / 100` ea) | `PA612-CF15` + Thermal + SAE HW (`5 / 25 / 100` ea) | **Unit COGS `Qty 5`** | **Unit COGS `Qty 25`** | **Unit COGS `Qty 100`** | Flight-Ready Mass |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| **1** | **10 A Compact 28V→14V Converter** (`aircraft_28v_14v_sc`) | `$46 / $31 / $24` | `$56 / $47 / $41` | `$7 / $5 / $5` | **`~$109`** | **`~$83`** | **`~$70`** | **`196.5 g`** (`6.93 oz`) |
| **2** | **40 A / 560 W Bus Converter** (`aircraft_40a_bus`, `$7` `120×69×36` HS) | `$118 / $84 / $66` | `$107 / $91 / $80` | `$24 / $21 / $18` | **`~$249`** *(`$261` 0 m/s)* | **`~$196`** *(`$206` 0 m/s)* | **`~$164`** *(`$172` 0 m/s)* | **`~960 g`** (`2.12 lb`) |
| **3** | **Tiny QC 3.0 / PD 3.0 USB-C Charger** (`aircraft_usb_charger`) | `$39 / $30 / $25` | `$2 / $2 / $1` *(shield + wire)* | `$2 / $2 / $2` | **`~$44`** | **`~$34`** | **`~$28`** | **`41.3 g`** (`1.46 oz`) |
| **4** | **6-Ch Universal 14/28V Radio/GPS/ADS-B RF Firewall** (`aircraft_radio_filter`) | `$42 / $29 / $22` | `$87 / $74 / $63` | `$8 / $7 / $6` | **`~$137`** | **`~$110`** | **`~$90`** | `~255 g` (`9.0 oz`) |
| **5** | **Anti-EMF Bidirectional PWM Power Amp** (`pwm_amp_anti_emf`, + `4×` PTCs) | `$35 / $25 / $20` | `$20 / $16 / $14` | `$6 / $5 / $4` | **`~$60`** | **`~$46`** | **`~$37`** | `~165 g` (`5.8 oz`) |

*(Excludes inbound freight/tariffs & labor; single-unit one-off prototypes absorbing JLCPCB's 5-pc bare-PCB minimum add `~$20–$28` on Board #3, `~$50–$65` on Boards #1/#4/#5, and `~$110–$130` on Board #2 — see [`COST_AND_BUILD_SUMMARY.md`](docs/architecture/COST_AND_BUILD_SUMMARY.md). Hangar step-by-step build guides live now: **[10 A `BUILD_GUIDE.md`](docs/cad/BUILD_GUIDE.md)** · **[40 A `BUILD_GUIDE.md`](docs/cad_40a/BUILD_GUIDE.md)** · **[USB-C `BUILD_GUIDE.md`](docs/cad_usb/BUILD_GUIDE.md)**!)*

---

## JLCPCB Turnkey Ordering & 3D-Printing Standard

Every board in this repository is engineered around a **JLCPCB / LCSC in-stock-first** BOM rule so you don't spend a weekend hand-soldering 140 tiny passives:

1. **Ready-to-upload `fab/` packs** *(published per board as each one clears its 14-step gate & audit)*:
   - **Gerbers ZIP** (`KiCad 10` manufacturing export, 0 ERC / 0 DRC at default severities)
   - **JLCPCB BOM CSV** (with live-verified LCSC `Cxxxxx` codes)
   - **JLCPCB CPL Pick-and-Place CSV** (rotation/polarity checked)
   - **`FAB_ORDER_NOTE.txt`** (exact JLCPCB layer count, FR-4 Tg155/170, 2 oz copper weight, ENIG on QFN boards `#1–#3` / Lead-Free HASL on `#4–#5`, and the short hand-fit list)
2. **Unified US Imperial Shop Hardware — Zero Allen Keys, Zero Custom Metal (`#4-40 / #6-32 / #8-32 / #10-32`):** Bolted solder-in **Keystone** brass matte-tin ring-terminal studs (`8191` `#6-32` 15 A / LCSC `C238175`, `8199` `#6-32` 30 A) plus captive male `#10-32` C36000 brass bolts on 40 A (`>120 A`), Phillips pan-head screws everywhere, `#6-32` self-tapping lids (zero heat-set inserts!), and integral printed `PA612-CF15` PCB bosses with dedicated `CHASSIS_RF` ground-strap lugs for composite airframes. Assemble every board with just a **Phillips #1/#2 screwdriver** and a **`5/16"` / `11/32"` / `3/8"` SAE nut driver**.
3. **Standardized `PA612-CF15` Enclosures:** Slice the committed `.stl` / `.step` files in `cad/*/out/` using **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT **`175 °C` @ 0.45 MPa / `114 °C` @ 1.8 MPa**, `> 10¹² Ω` static-dissipative — `4–5` perimeters + `25–35%` gyroid infill, `0.20 mm` layers; one `$34.99` `0.5 kg` spool prints all 5 boxes! Never PLA or PETG, whose HDT creeps below a `70 °C` avionics bay!).

---

## Repository Map

| Path | Contents |
|---|---|
| [`docs/architecture/`](docs/architecture/) | [Cost Rollup & US Imperial Hardware Summary](docs/architecture/COST_AND_BUILD_SUMMARY.md), converter trade studies ([LTC7820 vs LTC7825](docs/architecture/LTC7820_VS_LTC7825.md)), [DO-160G EMI budget](docs/architecture/EMI_BUDGET_DO160G.md), [10 A Architecture](docs/architecture/ARCHITECTURE.md), [40 A Bus Architecture](docs/architecture/ARCHITECTURE_40A_BUS.md), [40 A Max-Amp Bottleneck Ladder](docs/architecture/MAX_AMP_HEADROOM_40A.md), verified JSON BOMs, and [Citations](docs/architecture/CITATION.md) |
| [`docs/radio_filter/`](docs/radio_filter/) | Universal 14V/28V 6-channel [Garmin GTN 650 / GTR 205 / ADS-B / GPS RF Firewall spec](docs/radio_filter/ARCHITECTURE_RADIO_FILTER.md) and turnkey LCSC BOM |
| [`docs/data/emi_sim/`](docs/data/emi_sim/) | Full [Simulation & Compliance Report](docs/data/emi_sim/README.md), 300-DPI plots, CSV sweeps, JSON digests, and RTX 5090 FDTD / TLM PDN outputs |
| [`docs/cad/`](docs/cad/), [`docs/cad_40a/`](docs/cad_40a/) & [`docs/cad_usb/`](docs/cad_usb/) | **[10 A `BUILD_GUIDE.md`](docs/cad/BUILD_GUIDE.md)**, **[40 A `BUILD_GUIDE.md`](docs/cad_40a/BUILD_GUIDE.md)**, **[USB-C `BUILD_GUIDE.md`](docs/cad_usb/BUILD_GUIDE.md)**, material/mechanical specs, multi-angle CAD renders, clash audits, and engineering sheets |
| [`pcb/`](pcb/) & [`docs/usb_charger/`](docs/usb_charger/) | Generator-first KiCad 10 boards (`aircraft_usb_charger`, WIP `aircraft_40a_bus`, WIP `pwm_amp_anti_emf`), renders, copper-chain reports, and [`pcb/DESIGN_STANDARDS.md`](pcb/DESIGN_STANDARDS.md) |
| [`cad/`](cad/) | Parametric CadQuery 3D enclosure builders (`aircraft_28v_14v_enclosure`, `aircraft_40a_bus_enclosure`, `aircraft_usb_charger_enclosure`), printability specs, and exported `.step` / `.stl` meshes |
| [`sim/`](sim/) | Custom C++17 native device models ([`cm_choke.cpp`](sim/circuit/devices/cm_choke.cpp), [`ltc7820.cpp`](sim/circuit/devices/ltc7820.cpp)), DO-160G / CISPR 25 limit masks, circuit/EMI/ground-bounce/thermal benches, and post-route GPU FDTD runners |
| [`REQUIREMENTS.md`](REQUIREMENTS.md) & [`DECISIONS.md`](DECISIONS.md) | Program priority ladder, hard gate constraints, and append-only engineering decision log (`D-001` .. `D-009`) |

---

## Dual License

- **Software, generator scripts, simulation suites, C++17 device models & docs:** [MIT License](LICENSE)
- **Hardware designs (schematics, PCB layouts, Gerbers, BOMs, 3D CAD / STEP / STL):** [CERN Open Hardware Licence Version 2 — Permissive (`CERN-OHL-P-2.0`)](LICENSE-HARDWARE)
