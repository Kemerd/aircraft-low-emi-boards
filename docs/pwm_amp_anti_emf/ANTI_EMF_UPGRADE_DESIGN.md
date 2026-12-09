# `pwm_amp_anti_emf` Rev A.1c — Avionics-Grade Anti-EMF PWM Motor Amplifier (`12–30 V` Power / `9–28 V` Garmin GSA 28 & Avionics PWM)

**Status:** `14/14` Nihil PCB Gate **GREEN** (`pwm_amp_anti_emf-run-184`, KiCad `10.0.6`) | `4/4` IPC-2221B Copper Chains **PASS** (`<= 13.8 °C` rise @ `4.69 A`) | `8/8` Pre- & Post-Route Native Circuit Scenarios **PASS** (`STRESS-01..05, 08` all **PASS**) | `46/46` Unique LCSC SKUs Live In-Stock (**99.2% JLCPCB Turnkey**).

---

## 1. Executive Summary & Verification Scorecard

`pwm_amp_anti_emf` transforms the baseline unshielded 2-layer demo motor amplifier (`L:\Dev\nihil\demo\pcb\example_pwm_amp`, `100 × 46 mm`, 53 parts) into an avionics-grade, shielded, multi-stage EMC-hardened PWM H-bridge amplifier engineered to remain electromagnetically quiet across modern aviation and cockpit RF bands (**VOR/ILS 108–118 MHz**, **VHF COM 118–137 MHz** [DO-160G Cat M = `34 dBuV/m @ 1 m`], **ILS Glideslope 329–335 MHz**, **ADS-B 978 / 1090 MHz**, **GPS L5/L2/L1 1575.42 MHz**, and **Bluetooth / Wi-Fi 2.4–5.85 GHz**) while preserving 100% of the baseline electrical drive contract, supporting universal **`12–30 V` DC aircraft power (`PWR+`/`PWR-`)** and **`9–28.8 V` avionics / Garmin GSA 28 control inputs (`SIG1/2`)**, and adding full `60 V` resettable PTC overcurrent protection on all control inputs and motor output legs.

| Gate / Audit Metric | Target / Requirement | Achieved (`pwm_amp_anti_emf` Rev A.1c) | Verdict |
| :--- | :--- | :--- | :---: |
| **Nihil 14-Step PCB Gate** | 14/14 steps green (`run-184`) | `577.7 s`, `verdict: green`, KiCad `10.0.6` | **PASS** |
| **TVS-02 Protection Coordination** | All `VIN_*`, `SIG_*`, `OUT_*` checked at real `48.4 V` clamp | **`23/23` protected nets truthfully verified at `48.4 V`** (`0` problems; `Q1/Q2` `160 V` `MMBT5551LT1G`, `D4/D5` `SMF30A`) | **PASS** |
| **Schematic ERC** | `0` errors / `0` warnings | `0` errors / `0` warnings (`51` nets, `130` symbols) | **PASS** |
| **Placement DRC** | `0` errors / `0` warnings / `0` overhang | `0` errors / `0` warnings / `0.0 mm` overhang | **PASS** |
| **Negotiated Router Closure** | `100%` routed, `0` open nets | `100.0%` routed (`710` tracks, `80` router + `200` stitch vias) | **PASS** |
| **Final DRC & Stage Check** | `0` errors / `0` warnings / `0` open | `0` errors / `0` warnings / `0` unconnected / `5/5` stages clean | **PASS** |
| **Silkscreen Label Audit (`#176`)** | `label_label = 0, label_pad = 0, label_edge = 0` | **`label_label = 0, label_pad = 0, label_edge = 0`** (`24/24` `no_slot` strictly inside hollow `SH1` cavity — upstream `place_labels.py:310` `BODY_MAX_FRACTION = 0.65` artifact, waived per `#176`) | **PASS** |
| **JLCPCB 2 oz Outer Track Width** | `>= 0.165 mm` min (`#120`) | `F.Cu` min `0.200 mm` (`584`), `B.Cu` min `0.200 mm` (`121`), `In2.Cu` min `0.250 mm` (`5`) — **`0` tracks `< 0.165 mm`** | **PASS** |
| **Pre-Route Native Circuit Gate** | 8/8 scenarios + STRESS-01..05, 08 | **8/8 PASS**, all STRESS rules **PASS** | **PASS** |
| **Post-Route Extracted-Copper Gate** | 8/8 scenarios (`362` pads, `710` tracks, `280` vias, `39` zones) | **8/8 PASS**, all STRESS rules **PASS** | **PASS** |
| **IPC-2221B Copper-Chain Ampacity** | `4/4` chains `<= 20 °C` @ `4.69 A` (`3.75 A × 1.25`) | **4/4 PASS** (`IN_24V_POWER` `11.9 °C`, `IN_24V_RETURN` `11.9 °C`, `OUT1` `13.8 °C`, `OUT2` `13.8 °C`) | **PASS** |
| **Live JLCPCB / LCSC Distributor** | `0` mismatch / `0` failed / `0` unverified | **`46/46` unique SKUs verified live in-stock** (`122/123` = **99.2% turnkey**) | **PASS** |
| **Fab & STEP Export** | Gerbers, DRL, BOM, CPL, STEP | 18 fab files + `1.55 MB` 3-D `pwm_amp_anti_emf.step` | **PASS** |

---

## 2. Visual Renders & Copper-Chain Proofs

| View | Artifact |
| :--- | :--- |
| **Top 3-D PCB Render** | [pwm_amp_anti_emf_top.png](pwm_amp_anti_emf_top.png) |
| **Bottom 3-D PCB Render** | [pwm_amp_anti_emf_bottom.png](pwm_amp_anti_emf_bottom.png) |
| **Isometric 3-D Render** | [pwm_amp_anti_emf_3d_iso.png](pwm_amp_anti_emf_3d_iso.png) |
| **Multi-Layer Copper Layout SVG** | [pwm_amp_anti_emf_layout.svg](pwm_amp_anti_emf_layout.svg) |
| **Full Schematic SVG** | [pwm_amp_anti_emf_schematic.svg](pwm_amp_anti_emf_schematic.svg) |
| **Copper-Chain Ampacity SVGs (4/4 PASS)** | [IN_24V_POWER](chains/pwm_amp_anti_emf_IN_24V_POWER_current.svg) · [IN_24V_RETURN](chains/pwm_amp_anti_emf_IN_24V_RETURN_current.svg) · [OUT1_MOTOR_LEG](chains/pwm_amp_anti_emf_OUT1_MOTOR_LEG_current.svg) · [OUT2_MOTOR_LEG](chains/pwm_amp_anti_emf_OUT2_MOTOR_LEG_current.svg) |

![Top PCB Render](pwm_amp_anti_emf_top.png)
![Isometric 3-D PCB Render](pwm_amp_anti_emf_3d_iso.png)
![Bottom PCB Render](pwm_amp_anti_emf_bottom.png)

---

## 3. Preserved Baseline Electrical Contract & Universal Avionics Signal Support

100% of the electrical interface and motor-drive behavior from `L:\Dev\nihil\demo\pcb\example_pwm_amp` is preserved and expanded for real aircraft cockpit interoperability:

- **Universal DC Power Input (`J4` `PWR+`, `J5` `PWR-`):** `12 V – 30 V DC` operating envelope (`14 V` / `24 V` / `28.8 V` aircraft alternator bus, protected by `5.0SMDJ30CA` `D3`, `V_RWM = 30 V`, `V_C = 48.4 V`).
- **Universal Avionics PWM Control Input (`J2` `SIG1/2`, Pins 1 & 2):** Accepts **`9 V` (Garmin GSA 28 autopilot servo logic), `12 V` (standard demo PWM), OR `24–28.8 V` (aircraft bus logic)** referenced to `PWR-` (`J5`), galvanically isolated across `U1` (`LTV-827S-TA1`, `5 kVrms`):
  - **`D4`, `D5` = `SMF30A` (`C1509586`, `V_RWM = 30.0 V`, `V_BR = 33.3–36.8 V`, `V_C = 48.4 V < 50 V` `L7` & `< 60 V` `F1/F2`):** Strictly non-conducting across the full `9–28.8 V` logic envelope while protecting `L7` and `U1`.
  - **`R1`, `R2` = `1.5 kΩ 1 W 2512` (`RMCF2512FT1K50`, `C2479220`):** Limits LED current to `17.9 mA` / `0.482 W` (`<= 50%` DER-01 of `1 W`!) at continuous `28.8 V`, `6.73 mA` at `12 V`, and `4.73 mA` at `9.0 V` Garmin GSA 28 drive.
  - **`R3`, `R4` = `18 kΩ 1206` (`1206W4F1802T5E`, `C17921`):** Guarantees **`1.48×` worst-case 50%-CTR opto saturation margin** even on a `9.0 V` Garmin GSA 28 signal with a `28.8 V` aircraft bus (`I_C,min = 2.37 mA` vs `I_pullup = 1.60 mA`), drives `Q1/Q2` (`MMBT5551LT1G` `160 V`) with `6.6–15×` base overdrive down to a `12 V` bus, and clamps `U1.C1/C2` to `<= 10.58 V` (`<< 35 V` `V_CEO`) even during a `48.4 V` `D3` surge!
- **Bidirectional H-Bridge Output (`J1` `OUT1`, `J3` `OUT2`):** Drives the reference Pololu #4682 37D 30:1 24 V gearmotor (`3.0 A` stall @ `24 V`, `3.75 A` stall @ `30 V`, `4.69 A` IPC-2221B `1.25×` copper design current):
  - `SIG1` PWM (`SIG2 = 0`): Forward rotation (`OUT1` switched low, `OUT2` held high -> `+3866.4 RPM` @ `24 V / 50% / 1 kHz`).
  - `SIG2` PWM (`SIG1 = 0`): Reverse rotation (`OUT2` switched low, `OUT1` held high -> `-3866.4 RPM` @ `24 V / 50% / 1 kHz`).
  - `SIG1 = 0, SIG2 = 0`: High-side dynamic brake; `SIG1 = 1, SIG2 = 1`: Low-side dynamic brake.
  - High-frequency PWM verified at `5 kHz` (`+3863.0 RPM`, `0.00 A` shoot-through).

---

## 4. Architecture & BOM Delta vs Baseline Demo `example_pwm_amp`

| Subsystem | Baseline Demo `example_pwm_amp` (`L:\Dev\nihil\demo\pcb\example_pwm_amp`) | Upgraded `pwm_amp_anti_emf` Rev A.1b (`L:\Dev\emf_volt\pcb\pwm_amp_anti_emf`) | Anti-EMF / Avionics Impact |
| :--- | :--- | :--- | :--- |
| **Board Outline & Stackup** | `100.0 × 46.0 × 1.6 mm`, **2-layer** FR-4, no reference plane | `150.0 × 64.0 × 1.6 mm`, **4-layer `[2.0, 1.0, 1.0, 2.0]` oz** FR-4 Tg170 (`JLC04161H-7628`) | Continuous unbroken `In1.Cu` & `B.Cu` `GND` planes + buried `In2.Cu` power pours slash loop area `> 20×` and cut copper rise to `<= 13.8 °C`. |
| **RF Shielding & Via Fence** | None (unshielded open board) | **Laird `BMI-S-230-F`/`-C`** (`50.8 × 38.1 × 5.08 mm H`) soldered RF shield can + **`<= 2.4 mm` GND perimeter & shield via fence** (`200` stitch vias) | Waveguide cutoff above `5.85 GHz` (`<= lambda/20` spacing); traps H-bridge switching `dE/dt` and `dH/dt` inside Faraday cage. |
| **H-Bridge Power FETs** | `2× IRF9540NPBF` (TO-220 upright `19 mm` H, `117 mΩ`) + `2× FDB52N20TM` (TO-263 `49 mΩ`) | **4× Mirror-Symmetric `TDSON-8-1` (`5 × 6 × 1.10 mm`)**: `2×` AEC-Q101 **onsemi `NVMFS5A160PLZT1G`** (`-60 V, 7.7 mΩ max`) + `2×` **Infineon `BSC040N10NS5`** (`100 V, 4.0 mΩ`) | Slashes conduction loss `> 12×` (`+0.67 °C` rise at `2.89 A` stall!), survives `34 A` dead-short PTC clearing with zero `STRESS-08` fault, and leaves `3.98 mm` roof clearance inside `SH1`! |
| **Inverter & Push-Pull Gate Drive** | TO-92 BJTs (`2N2222A` `40 V` / `2N2907A` / `2N5551`), `100 Ω / 3.3 kΩ / 4.7 kΩ` | High-voltage `SOT-23` BJTs (**`4×` `MMBT5551LT1G` `160 V` `V_CEO` for `Q1/Q2/Q3/Q5`** + `2×` `MMBT2907ALT1G` `-60 V`) + tuned `47 Ω / 4.7 kΩ / 10 kΩ` + separate `10 Ω` `R_G_ON` (`R19..R22`) + fast turn-off `BAT46W` Schottkys | Survives full `48.4 V` `D3` surge with `> 3.3×` `V_CEO` margin (`Q1/Q2` upgraded from `40 V` `MMBT2222A`), achieves `0.00 A` shoot-through, and controls `dv/dt` harmonics into VHF/GPS bands. |
| **Switch-Node Snubbing & Hot-Loop Decoupling** | Single `47 µF` electrolytic + `100 nF` MLCC; zero RC snubbers | `10 Ω + 1.0 nF C0G` RC snubbers (`R24/C26`, `R25/C27`) + 9-cap tiered MLCC bank (`2× 4.7 µF + 2× 2.2 µF + 2× 100 nF + 2× 10 nF + 2× 100 pF` inside `SH1`) + 3× **Murata `NFM31KC153R2A3L`** 10 A 3-terminal feedthroughs (`FL1..FL3`) | Kills `50–400 MHz` drain-source ringing at the source and bypasses RF strictly across the shield boundary. |
| **Power Input EMI Filter (`PWR+`/`PWR-`)** | `5KP30CA` TVS only — **zero CM/DM filtering** | `5.0SMDJ30CA` TVS + 5-decade Y-caps (`2.2 nF // 1 nF // 100 pF // 22 pF // 10 pF`) to `CHASSIS_RF` + cascaded **Murata `PLT10HH9016R0PNL`** (`L1`) -> **TDK `ACM90V-701-2PL-TL00`** (`L2`) -> **Coilcraft `XAL6060-472MEC`** (`4.7 µH, 13.1 mΩ, 8.0 A`) + Middlebrook-damped `EEHZA1K330P` (`33 µF 80 V` + `0.5 Ω` `R23`) | Multi-octave LF/HF CM + DM attenuation across `150 kHz – 5.85 GHz`; `GND` plane starts strictly behind `L2` (zero moat bridging!). |
| **Control Input Isolation & Filtering (`SIG1/2`)** | `LTV-827S` + `SMF15A` (`15 V` max, `1 kΩ`) — **zero input CM choke, zero PTCs** | **`F1/F2` Bourns `MF-MSMF020/60-2`** (`60 V, 0.2 A/0.4 A` PTCs) -> **`D4/D5` `SMF30A`** (`30 V / 48.4 V`) -> **`2× 10 pF 100 V C0G`** (`CY11..CY14`, `20 pF` total -> eliminates `448 MHz` `50 ns` edge `CHASSIS_RF` ring surge!) -> **Coilank `ACM2520T801W2`** (`L7` signal CM choke) -> **`C13/C14 = 100 pF 100 V C0G`** -> `R1/R2 = 1.5 kΩ 1 W 2512` -> `LTV-827S` (`R3/R4 = 18 kΩ`) referenced cleanly to `RTN_EXT` | Universal `9–28.8 V` logic (Garmin GSA 28 + 12 V + 28 V aircraft bus), `<= 29%` NASA DER-01 on all signal caps, protects avionics GPIO (`14.7 mA` clamped on fault), slashes ground bounce `3×` (`RTN_EXT <= 78.9 mV` @ 12 V / `89.1 mV` @ 9 V / `131.6 mV` @ 28 V!). |
| **Motor Output Anti-Antenna Firewall** | Bare `SW_OUT1/2` routed straight to terminal block (acts as VHF/UHF dipole!) | `FL2/FL3` (`NFM31KC`) -> **Coilcraft `XAL5030-222MEC`** (`L4/L5`, `2.2 µH, 13.2 mΩ, 9.2 A`) + damped differential shunt (`C31 = 10 nF` + `R27 = 22 Ω`, `f_c = 758 kHz, Q = 0.95`) -> **`F3/F4` Littelfuse `RKEF500`** (`60 V, 5 A/10 A` PTCs) -> **TDK `ACM90V-701-2PL-TL00`** (`L6` moat straddler) -> tri-decade C0G Y-caps (`100 pF // 22 pF // 10 pF`) + `SMBJ30CA` (`D16`) | `> 85 dB` DM attenuation @ `108 MHz` + `700 Ω` HF CM blocking right at board exit stops unshielded motor leads from radiating into VHF COM / GPS antennas. |
| **Overcurrent Protection (`#137`)** | None (`0` fuses) | **4× `60 V` Resettable PTC Fuses**: `2× MF-MSMF020/60-2` (`F1/F2`) + `2× Littelfuse RKEF500` (`F3/F4`) | Self-resetting avionics fault isolation (`14.7 mA` signal fault, `64.2 mA` motor dead-short shutdown) with `60 V > 48.4 V` `TVS-02` compliance. |
| **Power Terminals & Chassis Mounting (`#93/#96`)** | 3× plastic `691137710002` screw blocks (`M3` metric) | **4× US Imperial `#6-32` Keystone `8191` (`15 A`) bolted ring-terminal studs** (`J4/J5` `PWR+`/`PWR-`, `J1/J3` `OUT1`/`OUT2`) + `J2` `691137710002` (`SIG1/2`) + **4× `#6-32` (`Ø3.7 mm`) plated `CHASSIS_RF` corner mounting pads (`H1..H4`)** | Vibration-proof aircraft ring-lug retention + closed `CHASSIS_RF` perimeter ring anchored to `GND` via `C30 (100 nF) // C32 (10 nF) // R26 (1 MΩ)` (zero DC ground loop!). |
| **Total Placed Parts** | `53` placed parts | `123` BOM/CPL placed parts + `4` plated `#6-32` mounting holes (`127` total footprints; `46/46` unique LCSC SKUs live verified = `99.2%` turnkey) | Complete avionics EMI + protection suite with single hand-fit part (`SH1`). |

---

## 5. Anti-EMF Spatial Partitioning & Moat Architecture

The board enforces a strict **5-zone linear RF progression** (`X = 0 -> 150 mm`) with zero copper plane bridging across any common-mode filter:

1. **Zone 1 — `INPUT` (`X = 0 .. 22 mm`):** `J4`/`J5` `#6-32` `PWR+`/`PWR-` studs, `D3` (`5.0SMDJ30CA`), 5-decade power Y-caps (`CY1..CY10`, top & bottom), `J2` `SIG1/2`, `F1`/`F2` signal PTCs, `D4`/`D5` (`SMF30A`), and `CY11..CY14` signal Y-caps. All Y-caps terminate directly into the `CHASSIS_RF` perimeter ring tied to `H1`/`H2`.
2. **Zone 2 — `INPUT-EMI-OPTO` (`X = 22 .. 48 mm`):** `L1` (`PLT10HH`) and `L2` (`ACM90V`) straddle the input RF moat. Internal `In1.Cu` and `B.Cu` `GND` planes start strictly at `X = 35.5 mm` — behind `L2` and `U1` (`LTV-827S`) — guaranteeing zero parasitic capacitance bridging across the input CM chokes or opto galvanic barrier. `L3` (`XAL6060-472MEC`) and Middlebrook-damped `C1`/`R23` finish DM filtering before `FL1` (`NFM31KC`) enters the shield wall.
3. **Zone 3 — `SHIELDED-HBRIDGE` (`X = 48 .. 100 mm`):** Completely enclosed inside **Laird `BMI-S-230-F`** (`50.8 × 38.1 × 5.08 mm H`, centered at `(74.0, 32.0)`). Contains the symmetric 4× `TDSON-8-1` H-bridge (`Q7..Q10`), push-pull gate drivers (`Q3..Q6`), asymmetric gate resistors + turn-off Schottkys, RC snubbers (`R24/C26`, `R25/C27`), and 9-capacitor tiered hot-loop MLCC bank. `SH1` perimeter pads stitch into `In1.Cu` and `B.Cu` `GND` via `<= 2.4 mm` vias.
4. **Zone 4 — `OUTPUT-EMI` (`X = 100 .. 132 mm`):** `FL2`/`FL3` (`NFM31KC`) penetrate the right shield wall into `L4`/`L5` (`XAL5030-222MEC`) + damped differential shunt (`C31`/`R27`) + `F3`/`F4` (`Littelfuse RKEF500` radial PTCs at `X = 113.5 mm`, strictly on the internal filtered side of `L6`). Internal `In1.Cu` and `B.Cu` `GND` planes terminate cleanly at `X = 122.5 mm` — strictly BEFORE `L6` (`ACM90V` at `X = 126.2 mm`).
5. **Zone 5 — `OUTPUT` (`X = 132 .. 150 mm`):** Clean filtered `OUT1_EXT`/`OUT2_EXT` 2 oz pours, tri-decade C0G Y-caps (`CY15..CY20`: `100 pF // 22 pF // 10 pF`) to the `CHASSIS_RF` ring (closed across the right side on buried `In2.Cu` at `X = [135.2 .. 138.4]` cleanly underneath the unbroken `F.Cu` motor pours), `D16` (`SMBJ30CA`), and `J1`/`J3` `#6-32` motor studs.

---

## 6. 4× `60 V` Resettable PTC Overcurrent Protection & Thermal Derating (`#137`)

| RefDes | Protected Path | MPN / LCSC | Ratings & Ambient Thermal Derating | Fault Coordination Proof (Post-Route Extracted Copper) |
| :--- | :--- | :--- | :--- | :--- |
| **`F1`, `F2`** | Avionics PWM Inputs (`SIG1_EXT -> SIG1_P`, `SIG2_EXT -> SIG2_P`) ahead of `D4`/`D5` | Bourns **`MF-MSMF020/60-2`** (`C719178`, AEC-Q200, `1812`) | `60 V`, `0.20 A` hold @ `23 °C` (`0.17 A @ +40 °C`, `0.11 A @ +70 °C` — `> 6×` above `18 mA` max `28.8 V` LED current), `0.40 A` trip (`<= 500 mA`), `40 A I_max` | `short_sig_fault` (`12 V / 5 Ω` short): `F1` self-heats to `88.0 °C`, resistance jumps `> 1,000×` to `817.8 Ω`, clamping steady fault current to **`14.7 mA`** (`<< 500 mA` avionics limit); `F2/F3/F4` zero nuisance trips. |
| **`F3`, `F4`** | Bidirectional Motor Output Legs (`OUT1_LC -> OUT1_F`, `OUT2_LC -> OUT2_F`) inside `L6` | Littelfuse **`RKEF500`** (`C315962`, UL/CSA/TÜV, `P=10.2 mm`) | `60 V` (`> 48.4 V` `TVS-02`), `5.0 A` hold @ `20 °C`, **`4.15 A` hold @ `+40 °C`, `3.06 A` hold @ `+70 °C`** (Littelfuse Table R2 — cleanly holds `2.89 A` 37D stall up to full `+70 °C` avionics bay!), `10.0 A` trip, `12–30 mΩ`, `40 A I_max` | `short_out_fault` (`24 V / 0.42 Ω` `~34 A` motor dead short): `F4` trips cleanly (`trips = 1`, `final(F4.tripped) = 1`), collapsing loop current to **`64.2 mA`**. `7.7 mΩ` `NVMFS5A160PLZT1G` + `13.1/13.2 mΩ` `XAL6060/5030` survive dead-short clearing with **`0` `STRESS-08` violations**. |

---

## 7. Post-Route Native Circuit Simulation & Copper-Chain Verification

### 7.1 Post-Route Native Circuit Gate (Extracted Copper: `362` Pads, `710` Tracks, `280` Vias, `39` Zones)

All **8/8 scenarios** pass both pre-route and post-route (`run-184`) with **`STRESS-01, 02, 03, 04, 05, 08` = `PASS` (`0` findings)**:

| Scenario | Profile | Duration | Key Verified Post-Route Measurements | Verdict |
| :--- | :--- | :---: | :--- | :---: |
| **`clock_in`** | `normal` | `0.16 s` | `24 V` bus / `12 V` PWM: `mean(M1.rpm) = +3865.62`, `Q7.I = 2.630 A`, `Q9.I = 2.558 A`, `Q10.I = 5.0e-16 A` (**0.00 A shoot-through**), `Q7.vgs = -9.96 V`, `Q9.vgs = +9.91 V`, `VIN_CORE = 23.62..24.55 V`, **`max_abs(RTN_EXT) = 0.0789 V` (`78.9 mV`!)**, `0` PTC trips | **PASS** |
| **`reverse`** | `normal` | `0.16 s` | `24 V` bus / `12 V` PWM: `mean(M1.rpm) = -3865.62`, `Q8.I = 2.618 A`, `Q10.I = 2.558 A`, `Q9.I = 5.0e-16 A` (**0.00 A shoot-through**), `VIN_CORE = 23.62..24.55 V`, `0` PTC trips | **PASS** |
| **`avionics_28v_sig`** | `normal` | `0.14 s` | **`28.0 V` bus / `28.0 V` avionics PWM:** `mean(M1.rpm) = +4206.82`, **`mean(F1.i) = 8.61 mA`**, **`max_abs(F1.i) = 75.3 mA`** (`6.3×` edge reduction!), **`max_abs(RTN_EXT) = 0.1316 V`**, `Q7.I = 3.069 A`, `Q9.I = 4.605 A`, `VIN_CORE = 27.53..28.64 V`, `0` PTC trips | **PASS** |
| **`gsa28_9v_28v_bus`** | `normal` | `0.14 s` | **`28.8 V` alternator bus / `9.0 V` Garmin GSA 28 PWM:** `mean(M1.rpm) = +4285.89`, **`mean(F1.i) = 2.36 mA`**, `Q7.I = 3.157 A`, `Q9.I = 5.619 A`, `Q10.I = 5.0e-16 A` (**0.00 A shoot-through**), `VIN_CORE = 28.30..29.55 V`, **`max_abs(RTN_EXT) = 0.0891 V` (`89.1 mV`!)**, `0` PTC trips | **PASS** |
| **`hf_pwm_5khz`** | `normal` | `0.15 s` | `24 V` bus / `5 kHz` PWM: `mean(M1.rpm) = +3859.28`, `Q7.I = 1.907 A`, `Q9.I = 1.826 A`, `VIN_CORE = 23.56..24.38 V`, `0` PTC trips | **PASS** |
| **`stall_24v`** | `fault` | `10.0 s` | `max_abs(M1.rpm) = 7.69`, `max_abs(M1.i) = 2.889 A`, **`max_tj(Q8) = 25.67 °C`**, **`max_tj(Q9) = 25.55 °C`** (`+0.67 °C` rise!), `max(M1.Tw) = 40.86 °C`, `0` PTC trips | **PASS** |
| **`short_sig_fault`** | `fault` | `0.50 s` | `max(F1.r) = 817.75 Ω`, `max(F1.t_element) = 88.00 °C`, **`max_abs(F1.i) = 14.70 mA`** (`0.3..0.5 s`), `F2/F3/F4` `0` trips | **PASS** |
| **`short_out_fault`** | `fault` | `8.00 s` | **`trips(F4) = 1`, `final(F4.tripped) = 1`**, **`max_abs(F3.i) = 64.18 mA`**, **`max_abs(F4.i) = 64.18 mA`** (`6.0..8.0 s`), `F1/F2` `0` trips, `0` `STRESS-08` thermal violations | **PASS** |

### 7.2 IPC-2221B Copper-Chain Ampacity (`nihil pcb current`, `3.75 A × 1.25 = 4.69 A`, Budget `20 °C`)

| Chain ID | Copper Path | Worst-Case Bottleneck Cut | Area (`mm²`) vs Required | Worst Rise (`°C`) | Verdict |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`IN_24V_POWER`** | `J4 -> L1 -> L2 -> L3 -> FL1 -> Q7/Q8` | Stage 10: `6× 0.55 mm` via barrels + `F.Cu` track (`F.Cu` pours `0.4–1.9 °C`) | `0.2073` vs `0.1513` | **`11.9 °C`** | **PASS** |
| **`IN_24V_RETURN`** | `Q9/Q10 -> L2 -> L1 -> J5` | Stage 1: `6× 0.55 mm` via barrels (`RTN_CM1` `1.2 °C`, `RTN_EXT` `1.5 °C`) | `0.2073` vs `0.1513` | **`11.9 °C`** | **PASS** |
| **`OUT1_MOTOR_LEG`** | `Q7/Q9 -> FL2 -> L4 -> F3 -> L6 -> J1` | Stage 4: `In2.Cu` `OUT1_FT` `5.45 mm` pour (`F.Cu` pours `0.7–1.7 °C`) | `0.1898` vs `0.1513` | **`13.8 °C`** | **PASS** |
| **`OUT2_MOTOR_LEG`** | `Q8/Q10 -> FL3 -> L5 -> F4 -> L6 -> J3` | Stage 4: `In2.Cu` `OUT2_FT` `5.45 mm` pour (`F.Cu` pours `0.7–1.7 °C`) | `0.1898` vs `0.1513` | **`13.8 °C`** | **PASS** |

---

## 8. JLCPCB / LCSC Turnkey Manufacturing & Order Guide (`#79` / `#146`)

- **Fab Package (`pcb/pwm_amp_anti_emf/fab/`):**
  - Gerbers + Drill Zip: `pwm_amp_anti_emf_gerbers.zip` (`158,936 B`, `sha256:f416b652b144d7a9`)
  - Turnkey BOM & CPL: `BOM_pwm_amp_anti_emf.csv` (`3,148 B`, `sha256:8575bae863b33795`), `CPL_pwm_amp_anti_emf.csv` (`4,251 B`, `sha256:8c34ef13d3c00ec4`, `123` placements — bit-for-bit identical CPL!)
  - Board Fab Note: `FAB_ORDER_NOTE.txt` (`sha256:e05340b1de661e51`)
  - 3-D Mechanical STEP: `pwm_amp_anti_emf.step` (`1,554,139 B`, `sha256:41c1a4024eb5769a`)
- **JLCPCB Bare-Board Order Settings:**
  - Dimensions: **`150.0 × 64.0 mm`**, **4-layer FR-4 Tg170**, thickness **`1.6 mm`**, stackup **`JLC04161H-7628`**
  - Copper Weight: **`2 oz` outer (`F.Cu` / `B.Cu`), `1 oz` inner (`In1.Cu` / `In2.Cu`)** (verified `0` tracks `< 0.165 mm`, min routed track `0.200 mm`)
  - Surface Finish: **ENIG** (default in `FAB_ORDER_NOTE.txt` for flat shield-can & `TDSON-8-1` soldering), OR **Lead-Free HASL** as a drop-in `$15–$30/lot` cost-down option (zero fine-pitch QFNs — minimum pad pitch is `1.27 mm` `TDSON-8-1` and `0603`).
- **JLCPCB PCBA Turnkey Coverage:**
  - **46 / 46 unique LCSC part numbers verified live in-stock** (`0` mismatch, `0` failed, `0` unverified) -> **`122 / 123` placed components (99.2%)** assembled turnkey by JLCPCB (SMT + THT wave/selective solder for `J1/J3/J4/J5` Keystone `8191` `C238175`, `J2` Wuerth `691137710002` `C5332011`, and `F3/F4` Littelfuse `RKEF500` `C315962`).
  - **Sole Hand-Fit Mechanical Item (`1 / 123`):** **`SH1`** — **Laird `BMI-S-230-F`** (`50.8 × 38.1 × 5.08 mm` two-piece RF shield frame, DigiKey/Mouser) + matching snap-on lid **`BMI-S-230-C`**. Hand-solder frame to exposed perimeter pads after reflow/inspection, verify zero solder bridges inside H-bridge, then snap `BMI-S-230-C` lid closed.

---

## 9. Locked Mechanical Coordinates — 1:1 Matched with Certified `PA612-CF15` Enclosure #4 (`cad/pwm_amp_anti_emf_enclosure/`)

- **PCB Outline:** `150.0 × 64.0 × 1.6 mm` (KiCad origin `(0, 0)` top-left, `+X` right, `+Y` down; CAD center-origin `x_c = x - 75.0`, `y_c = 32.0 - y_down`).
- **Source of Truth:** `pcb/pwm_amp_anti_emf/fab/pwm_amp_anti_emf.step` and `pcb/pwm_amp_anti_emf/pwm_amp_anti_emf_cad_fit.json`.
- **PCB <-> Enclosure #4 Legend Parity (`#186`/`#187`):** `EMF-VOLT ANTI-EMF PWM AMP 12-30V`, `PWR+`, `PWR-`, `SIG1/2`, `OUT1`, `OUT2` match Enclosure #4's certified roof engravings 1:1.

| Feature / RefDes | Function & Package | KiCad `(x, y_down)` mm | CAD Center `(x_c, y_c)` mm | Bounding Box `[x_min..x_max] × [y_min..y_max]` (KiCad mm) | Max Z Height (mm) | Mechanical Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`H1`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(5.5, 5.5)` | `(-69.5, +26.5)` | `Ø8.0 mm` pad ring | `0.1` | `139.0 × 53.0 mm` symmetric pattern; `+Y` RF lug notch on Enclosure #4 |
| **`H2`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(5.5, 58.5)` | `(-69.5, -26.5)` | `Ø8.0 mm` pad ring | `0.1` | All 4 holes stitched on `CHASSIS_RF` ring |
| **`H3`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(144.5, 5.5)` | `(+69.5, +26.5)` | `Ø8.0 mm` pad ring | `0.1` | Any 1 corner accepts `#6-32` RF airframe strap |
| **`H4`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(144.5, 58.5)` | `(+69.5, -26.5)` | `Ø8.0 mm` pad ring | `0.1` | `5.5 mm` corner inset |
| **`J4`** | `PWR+` (`12–30 V`) Stud (Keystone `8191`, `#6-32`) | `(6.0, 16.0)` | `(-69.0, +16.0)` | `[1.55..10.45] × [10.55..21.45]` | `11.2` (`~14` w/ lug+screw) | `-X` input bay; `20.0 mm` Y pitch to `J5` |
| **`J5`** | `PWR-` Return Stud (Keystone `8191`, `#6-32`) | `(6.0, 36.0)` | `(-69.0, -4.0)` | `[1.55..10.45] × [30.55..41.45]` | `11.2` (`~14` w/ lug+screw) | `-X` input bay; `#6-32` Phillips #2 top access |
| **`J2`** | `SIG1/2` (`9–28 V`) 2-pos `5.0 mm` TB (`691137710002`, `rot=90°`) | `(4.6, 48.0)` | `(-70.4, -16.0)` | `[0.56..8.64] × [42.70..53.30]` | `11.5` | Wire entry faces `-X`; Pin 1 `SIG1` `Y=50.5`, Pin 2 `SIG2` `Y=45.5` |
| **`J1`** | `OUT1` Motor Stud (Keystone `8191`, `#6-32`) | `(144.0, 19.0)` | `(+69.0, +13.0)` | `[139.56..148.44] × [13.55..24.45]` | `11.2` (`~14` w/ lug+screw) | `+X` motor bay; `26.0 mm` Y pitch to `J3` |
| **`J3`** | `OUT2` Motor Stud (Keystone `8191`, `#6-32`) | `(144.0, 45.0)` | `(+69.0, -13.0)` | `[139.56..148.44] × [39.55..50.45]` | `11.2` (`~14` w/ lug+screw) | `+X` motor bay; `#6-32` Phillips #2 top access |
| **`F3`** | `OUT1` PTC Fuse (Littelfuse `RKEF500`, `rot=-90°`) | `(113.5, 17.5)` | `(+38.5, +14.5)` | `[111.45..115.55] × [5.05..29.95]` | **`29.0` (TALLEST)** | Free wafer expansion verified (`2.80 mm` top / `6.05 mm` radial in Enclosure #4!) |
| **`F4`** | `OUT2` PTC Fuse (Littelfuse `RKEF500`, `rot=90°`) | `(113.5, 46.5)` | `(+38.5, -14.5)` | `[111.45..115.55] × [34.05..58.95]` | **`29.0` (TALLEST)** | Free wafer expansion verified (`2.80 mm` top / `6.05 mm` radial in Enclosure #4!) |
| **`SH1`** | RF Shield Can (`Laird BMI-S-230-F`/`-C`) | `(74.0, 32.0)` | `(-1.0, 0.0)` | `[47.91..100.09] × [12.26..51.74]` | `5.08` | Centered RF cage enclosing H-bridge |
| **`C1`** | Bulk Hybrid Polymer (`EEHZA1K330P`) | `(40.5, 29.5)` | `(-34.5, +2.5)` | `[33.80..47.20] × [23.95..35.05]` | `10.2` | Tallest part outside `F3/F4` & terminals |
| **`L1`** | Input LF CM Choke (`PLT10HH9016R0PNL`) | `(22.2, 21.5)` | `(-52.8, +10.5)` | `[18.45..25.95] × [13.05..29.95]` | `9.4` | Input EMI zone |
| **`L3`** | Input DM Inductor (`XAL6060-472MEC`) | `(43.2, 15.0)` | `(-31.8, +17.0)` | `[39.62..46.77] × [11.32..18.68]` | `6.1` | Input EMI zone |
| **`L2`, `L6`** | Input / Output HF CM Chokes (`ACM90V`) | `(32.5, 18.5)` / `(126.2, 32.0)` | `(-42.5, +13.5)` / `(+51.2, 0.0)` | `11.9 × 7.9 mm` each | `4.5` | Moat straddlers |
| **`B.Cu` Bottom Envelope** | `SOT-23` `Q1/Q2`, passives, THT leads | Bottom side (`-Z`) | — | See `cad_fit.json` | **`1.10` SMD / `~2.0` THT leads** | Cleared by `>= 3.5 mm` standoff bosses in Enclosure #4 |

---

## 10. Interactive Nihil Sandbox Controls (`#80`) & FDTD Inputs (`@emi-sim`)

### 10.1 Interactive Sandbox Sliders (`gen_pwm_amp_anti_emf.py`)
Load `pcb/pwm_amp_anti_emf/pwm_amp_anti_emf_netlist.json` in Nihil Sandbox to sweep live operating points:
- **`VIN_SRC.v`** (`12.0 – 30.0 V`, default `24.0 V`) — Universal aircraft bus voltage
- **`PWM1.v_high`** (`9.0 – 28.0 V`, default `12.0 V`) — Avionics / Garmin GSA 28 PWM logic level
- **`PWM1.duty`** (`0.0 – 1.0`, default `0.50`) — Forward PWM duty cycle
- **`PWM1.f_hz`** (`100 – 10,000 Hz`, default `1000 Hz`) — PWM switching frequency
- **`PWM2.duty`** (`0.0 – 1.0`, default `0.00`) — Reverse PWM duty cycle
- **`LOAD.t_load_nm`** (`0.0 – 0.08 N·m`, default `0.0 N·m`) — Motor shaft torque load (stall ~`0.07 N·m`)
- **`env.ambient_c`** (`-20 – +70 °C`, default `25 °C`) — Avionics bay ambient temperature
- Fault & avionics scenarios: `avionics_28v_sig.cscn`, `gsa28_9v_28v_bus.cscn`, `short_sig_fault.cscn` (`SW1`), and `short_out_fault.cscn` (`SW2`).

### 10.2 Before-vs-After RTX 5090 CUDA 3-D Yee FDTD `--re` & TLM PDN Comparison (`@emi-sim`)
- **Baseline Demo:** `L:\Dev\nihil\demo\pcb\example_pwm_amp\pwm_drive_netlist.json` + `kicad/pwm_amp.kicad_pcb`
- **Upgraded Anti-EMF Board (Rev A.1c):** `L:\Dev\emf_volt\pcb\pwm_amp_anti_emf\pwm_amp_anti_emf_netlist.json` (`sha256:6fca07a346e72bc8`) + `L:\Dev\emf_volt\pcb\pwm_amp_anti_emf\kicad\pwm_amp_anti_emf.kicad_pcb` + `scenarios/emissions.cscn` (`fields.re.distance_m = 3.0`, `f_rep = 1000 Hz`)
