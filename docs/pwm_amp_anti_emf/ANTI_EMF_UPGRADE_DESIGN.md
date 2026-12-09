# `pwm_amp_anti_emf` Rev B.2 — Avionics-Grade Anti-EMF PWM Motor Amplifier (`12–30 V` Power / `9–28.8 V` Garmin GSA 28 & Avionics PWM)

**Status:** `14/14` Nihil PCB Gate **GREEN** (`pwm_amp_anti_emf-run-235`, KiCad `10.0.6`) | `4/4` IPC-2221B Copper Chains **PASS** (`<= 11.9 °C` rise @ `4.69 A`) | `8/8` Pre- & Post-Route Native Circuit Scenarios **PASS** (`STRESS-01..05, 08` all **PASS**, **0.00 A shoot-through**) | `44/44` Unique LCSC SKUs Live In-Stock (**`123/124` = `99.19%` JLCPCB Turnkey**, `~$19.30/bd` live 10-bd SMT BOM!) | **All `6/6` Bolted `#6-32` Studs & Half-Height `11.2 mm` Profile (`-61.4%` vs Rev A!)**

---

## 1. Executive Summary & Rev B Verification Scorecard

`pwm_amp_anti_emf` Rev B upgrades the baseline unshielded 2-layer demo motor amplifier (`L:\Dev\nihil\demo\pcb\example_pwm_amp`, `100 × 46 mm`, 53 parts) — and refines our certified Rev A.1c board — into a compact, avionics-grade, shielded, multi-stage EMC-hardened PWM H-bridge amplifier engineered to stay silent across all modern aviation and cockpit wireless bands (**VOR/ILS 108–118 MHz**, **VHF COM 118–137 MHz** [DO-160G Cat M = `34 dBuV/m @ 1 m`], **ILS Glideslope 329–335 MHz**, **ADS-B 978 / 1090 MHz**, **GPS L5/L2/L1 1575.42 MHz**, and **Bluetooth / Wi-Fi 2.4–5.85 GHz**).

### What Changed in Rev B / Rev B.1 (Owner Hardware Polish `#217`/`#222` + Tier 1 Zero-Compromise Cost-Down `#309`/`#310`)
1. **6 / 6 Unified Bolted `#6-32` Ring-Terminal Studs (Zero Rising-Cage Blocks!):** Replaced Rev A's `J2` 2-pin metric Wuerth rising-cage block (`691137710002`) with **`2×` Keystone `8191` `#6-32` bolted ring-terminal studs** (`J2` `SIG1`, `J6` `SIG2`, LCSC `C238175`), matching `J4` (`PWR+`), `J5` (`PWR-`), `J1` (`OUT1`), and `J3` (`OUT2`). All 4 `-X` input studs align at uniform **`12.40 mm` Y pitch** on `150.0 × 70.0 × 1.6 mm` (giving Enclosure #4 Rev B `2.2 mm` `PA612-CF15` dielectric barrier fins + `10.2 mm` open-top ring-lug cells + `1.5 mm` corner clearance to `H1`/`H2`).
2. **Half-Height 90°-Folded `F3`/`F4` Output PTCs (`29.0 mm -> 11.2 mm`, `-61.4%` Height!):** Moved `F3`/`F4` (`Littelfuse RKEF500`) pads directly beside `SH1`'s `+X` wall (`X = 103.5 mm`, `Y = 21.5 / 48.5 mm`) so both `24.1 × 29.0 × 3.0 mm` discs fold **90° horizontally (`-X`) over Kapton-taped `SH1` (`5.15 mm`)** with `~1.7 mm` bent-lead air gap (`Z = 6.8 .. 9.8 mm` nom / `10.9 mm` worst-case — cleanly below the `11.18 mm` Keystone `8191` studs!). Slashes Enclosure #4 height nearly in half (`44.8 mm -> 28.0 mm`), with full bench folding & soft silicone bumper instructions in [`pcb/pwm_amp_anti_emf/ASSEMBLY_NOTES.md`](../../pcb/pwm_amp_anti_emf/ASSEMBLY_NOTES.md).
3. **Rev B.1/B.2 Tier 1 Cost-Down & Live JLCPCB SMT Fixes (`−59%` SMT BOM -> `~$19.30/bd`, 100% Frozen Copper & ZERO Enclosure Change!):** Applied all verified Category A drop-ins (`>= 251` pcs active local JLCPCB SMT stock): `L2/L6 -> SXN SMCM9070-701T` (`C467043`, `1,826` stk, `leastPatch=2`, `-40..+125 °C`, `80 V`, `5 A`, `700 Ω @ 100 MHz`, `10 mΩ`, unified into single BOM row `L2,L6`, `ov=0.99/0.99` EasyEDA fit per `#334/#335`), `14× 100 pF 100 V C0G -> YAGEO CC0603JRNPO0BN101` (`C107033`, `896,528` stk per `#332`), `L4/L5 -> Bourns SRP5030CA-2R2M` (`C2046809`, AEC-Q200, `13.2/14.5 mΩ`, `10 A Isat`), `L3 -> cjiang FEXU0630S4R7MGS` (`C54140028`, `8.3 A/11 A`, `3.0 mm` H), `Q7/Q8 -> HL S100P06F` (`C41406789`, `-60 V`, **`7.2 mΩ`**, `-100 A`), `Q9/Q10 -> XIN FEI HONG FH3210GS` (`C5453915`, `100 V`, `4.5 mΩ`, `78 A`), `FL1..FL3 -> TDK YFF31AH2A104MT0Y0N` (`C433069`, AEC-Q200, **`100 V, 10 A, 100 nF`**), `C1 -> Lelon HBW330M1JTR-0810` (`C3031615`, `33 µF 63 V 125 °C` hybrid, `4,000 h @ 125 °C`), `C17/C18 -> CCTC TCC1210X7R475K101MT` (`C49451356`), `D3 -> Brightking 5.0SMDJ30CA/TR13` (`C522688`), keeping `L1 = PLT10HH9016R0PNL` (`C2662173`, `251` stk). Re-tuned gate turn-on dead-time resistors (`R11/R12: 4.7k -> 10k C17902`, `R13/R14: 10k -> 18k C17921`, `44` unique SKUs) for **0.00 A shoot-through** across all 8/8 scenarios, and added 16 crisp `0.80 mm` `+`/`-` silkscreen polarity marks on `D6..D13` (`>= 0.80 mm` clear of pads / `>= 1.13 mm` clear of vias)!
4. **Cooler Output Striplines (`13.8 °C -> 8.8 / 9.6 °C`) & Live Sandbox Scopes (`#222`):** Widened buried `In2.Cu` `OUT1_FT`/`OUT2_FT` striplines so all `4/4` chains run `<= 11.9 °C @ 4.69 A`, and added live `ui.watch` scopes (`OUT1_EXT`, `OUT2_EXT`, `VIN_CORE`, `RTN_EXT`) + bar gauges (`M1.rpm`, `M1.i`, `Q7.Tj`, `Q8.Tj`, `M1.Tw`).

| Gate / Audit Metric | Target / Requirement | Achieved (`pwm_amp_anti_emf` Rev B.1) | Verdict |
| :--- | :--- | :--- | :---: |
| **Nihil 14-Step PCB Gate** | 14/14 steps green (`run-235`) | `verdict: green`, step 14 (`fab`), KiCad `10.0.6` | **PASS** |
| **TVS-02 Protection Coordination** | All `VIN_*`, `SIG_*`, `OUT_*` checked at real `48.4 V` clamp | **`23/23` protected nets truthfully verified at `48.4 V`** (`0` problems; `Q1/Q2` `160 V`, `D4/D5` `SMF30A`, `C1` `63 V`, `FL1..FL3` `100 V`) | **PASS** |
| **Schematic ERC** | `0` errors / `0` warnings | `0` errors / `0` warnings (`51` nets, `131` symbols) | **PASS** |
| **Placement DRC** | `0` errors / `0` warnings / `0` overhang | `0` errors / `0` warnings / `0.0 mm` overhang | **PASS** |
| **Negotiated Router Closure** | `100%` routed, `0` open nets (100% frozen Rev B copper!) | `100.0%` routed (`672` tracks, `79` router + `202` stitch vias = `281` vias, bit-for-bit identical `CPL`) | **PASS** |
| **Final DRC & Stage Check** | `0` errors / `0` warnings / `0` open | `0` errors / `0` warnings / `0` unconnected / `0` parity / `5/5` stages clean | **PASS** |
| **Silkscreen Label & Polarity Audit (`#176`)** | `label_label = 0, label_pad = 0, label_edge = 0` | **`label_label = 0, label_pad = 0, label_edge = 0`** (`24/24` `no_slot` inside hollow `SH1` cavity waived `#176`) + `13` auto-verified polarity marks on `7` parts (`0` ambiguous) | **PASS** |
| **JLCPCB 2 oz Outer Track Width** | `>= 0.165 mm` min (`#120`) | `F.Cu` min `0.200 mm` (`538`), `B.Cu` min `0.200 mm` (`109`), `In2.Cu` min `0.250 mm` (`25`), `In1.Cu` **`0` tracks (100% unbroken GND)** — **`0` tracks `< 0.165 mm`** | **PASS** |
| **Pre-Route Native Circuit Gate** | 8/8 scenarios + STRESS-01..05, 08 | **8/8 PASS**, all STRESS rules **PASS** | **PASS** |
| **Post-Route Extracted-Copper Gate** | 8/8 scenarios (`368` pads, `672` tracks, `281` vias, `39` zones) | **8/8 PASS**, all STRESS rules **PASS** (**0.00 A shoot-through** across `9 V / 12 V / 28 V`!) | **PASS** |
| **IPC-2221B Copper-Chain Ampacity** | `4/4` chains `<= 20 °C` @ `4.69 A` (`3.75 A × 1.25`) | **4/4 PASS — ALL `<= 11.9 °C`** (`IN_24V_POWER` `11.9 °C`, `IN_24V_RETURN` `11.9 °C`, `OUT1` `11.9 °C`, `OUT2` `11.9 °C`) | **PASS** |
| **Live JLCPCB / LCSC Distributor** | `0` mismatch / `0` failed / `0` unverified | **`44/44` unique SKUs verified live in-stock (`>= 250` pcs each!)** (`123/124` = **99.19% turnkey**, `1` hand-fit `SH1`) | **PASS** |
| **Max PCB Top Height** | `<= 12 mm` half-height profile (`#217`) | **`11.2 mm`** (`Keystone 8191` studs; folded `F3/F4` `9.8 nom / 10.9 max` vs `29.0 mm` Rev A = **`-61.4%`**) | **PASS** |
| **Fab & STEP Export** | Gerbers, DRL, BOM, CPL, STEP | 18 fab files (`0` compliance hits) + `1.56 MB` 3-D `pwm_amp_anti_emf.step` (`0` Enclosure #4 drift) | **PASS** |

---

## 2. Visual Renders & Copper-Chain Proofs

| View | Artifact |
| :--- | :--- |
| **Top 3-D PCB Render (Rev B)** | [pwm_amp_anti_emf_top.png](pwm_amp_anti_emf_top.png) |
| **Bottom 3-D PCB Render (Rev B)** | [pwm_amp_anti_emf_bottom.png](pwm_amp_anti_emf_bottom.png) |
| **Isometric 3-D Render (Rev B)** | [pwm_amp_anti_emf_3d_iso.png](pwm_amp_anti_emf_3d_iso.png) |
| **Multi-Layer Copper Layout SVG** | [pwm_amp_anti_emf_layout.svg](pwm_amp_anti_emf_layout.svg) |
| **Full Schematic SVG** | [pwm_amp_anti_emf_schematic.svg](pwm_amp_anti_emf_schematic.svg) |
| **Copper-Chain Ampacity SVGs (4/4 PASS)** | [IN_24V_POWER](chains/pwm_amp_anti_emf_IN_24V_POWER_current.svg) · [IN_24V_RETURN](chains/pwm_amp_anti_emf_IN_24V_RETURN_current.svg) · [OUT1_MOTOR_LEG](chains/pwm_amp_anti_emf_OUT1_MOTOR_LEG_current.svg) · [OUT2_MOTOR_LEG](chains/pwm_amp_anti_emf_OUT2_MOTOR_LEG_current.svg) |
| **Turnkey & Folded-PTC Assembly Guide** | [ASSEMBLY_NOTES.md](../../pcb/pwm_amp_anti_emf/ASSEMBLY_NOTES.md) |

![Top PCB Render](pwm_amp_anti_emf_top.png)
![Isometric 3-D PCB Render](pwm_amp_anti_emf_3d_iso.png)
![Bottom PCB Render](pwm_amp_anti_emf_bottom.png)

---

## 3. Preserved Baseline Electrical Contract & Universal Avionics Signal Support

100% of the electrical interface and motor-drive behavior from `L:\Dev\nihil\demo\pcb\example_pwm_amp` is preserved and hardened for real cockpit interoperability:

- **Universal DC Power Input (`J4` `PWR+`, `J5` `PWR-`, bolted `#6-32`):** `12 V – 30 V DC` operating envelope (`14 V` / `24 V` / `28.8 V` aircraft alternator bus, protected by `5.0SMDJ30CA` `D3`, `V_RWM = 30 V`, `V_C = 48.4 V`).
- **Universal Avionics PWM Control Input (`J2` `SIG1`, `J6` `SIG2`, bolted `#6-32`):** Accepts **`9 V` (Garmin GSA 28 autopilot servo logic), `12 V` (standard demo PWM), OR `24–28.8 V` (aircraft bus logic)** referenced to `PWR-` (`J5`), galvanically isolated across `U1` (`LTV-827S-TA1`, `5 kVrms`):
  - **`D4`, `D5` = `SMF30A` (`C1509586`, `V_RWM = 30.0 V`, `V_BR = 33.3–36.8 V`, `V_C = 48.4 V < 50 V` `L7` & `< 60 V` `F1/F2`):** Strictly non-conducting across the full `9–28.8 V` logic envelope while protecting `L7` and `U1`.
  - **`R1`, `R2` = `1.5 kΩ 1 W 2512` (`RMCF2512FT1K50`, `C2479220`):** Limits LED current to `17.9 mA` / `0.482 W` (`<= 50%` DER-01 of `1 W`!) at continuous `28.8 V`, `6.73 mA` at `12 V`, and `4.73 mA` at `9.0 V` Garmin GSA 28 drive.
  - **`R3`, `R4` = `18 kΩ 1206` (`1206W4F1802T5E`, `C17921`):** Guarantees **`1.48×` worst-case 50%-CTR opto saturation margin** even on a `9.0 V` Garmin GSA 28 signal with a `28.8 V` aircraft bus (`I_C,min = 2.37 mA` vs `I_pullup = 1.60 mA`), drives `Q1/Q2` (`MMBT5551LT1G` `160 V`) with `6.6–15×` base overdrive down to a `12 V` bus, and clamps `U1.C1/C2` to `<= 10.58 V` (`<< 35 V` `V_CEO`) even during a `48.4 V` `D3` surge!
- **Bidirectional H-Bridge Output (`J1` `OUT1`, `J3` `OUT2`, bolted `#6-32`):** Drives the reference Pololu #4682 37D 30:1 24 V gearmotor (`3.0 A` stall @ `24 V`, `3.75 A` stall @ `30 V`, `4.69 A` IPC-2221B `1.25×` copper design current):
  - `SIG1` PWM (`SIG2 = 0`): Forward rotation (`OUT1` switched low, `OUT2` held high -> `+3865.9 RPM` @ `24 V / 50% / 1 kHz`).
  - `SIG2` PWM (`SIG1 = 0`): Reverse rotation (`OUT2` switched low, `OUT1` held high -> `-3865.9 RPM` @ `24 V / 50% / 1 kHz`).
  - `SIG1 = 0, SIG2 = 0`: High-side dynamic brake; `SIG1 = 1, SIG2 = 1`: Low-side dynamic brake.
  - High-frequency PWM verified at `5 kHz` (`+3859.8 RPM`, `0.00 A` shoot-through).

---

## 4. Architecture & BOM Delta vs Baseline Demo `example_pwm_amp`

| Subsystem | Baseline Demo `example_pwm_amp` (`L:\Dev\nihil\demo\pcb\example_pwm_amp`) | Upgraded `pwm_amp_anti_emf` Rev B (`L:\Dev\emf_volt\pcb\pwm_amp_anti_emf`) | Anti-EMF / Avionics Impact |
| :--- | :--- | :--- | :--- |
| **Board Outline & Stackup** | `100.0 × 46.0 × 1.6 mm`, **2-layer** FR-4, no reference plane | `150.0 × 70.0 × 1.6 mm`, **4-layer `[2.0, 1.0, 1.0, 2.0]` oz** FR-4 Tg170 (`JLC04161H-7628`) | Continuous unbroken `In1.Cu` (`0` tracks!) & `B.Cu` `GND` planes + wide buried `In2.Cu` power pours slash loop area `> 20×` and cut worst copper rise to `<= 11.9 °C`. |
| **RF Shielding & Via Fence** | None (unshielded open board) | **Laird `BMI-S-230-F`/`-C`** (`50.8 × 38.1 × 5.08 mm H`) soldered RF shield can + **`<= 2.4 mm` GND perimeter & shield via fence** (`202` stitch vias) | Waveguide cutoff above `5.85 GHz` (`<= lambda/20` spacing); traps H-bridge switching `dE/dt` and `dH/dt` inside Faraday cage. |
| **H-Bridge Power FETs** | `2× IRF9540NPBF` (TO-220 upright `19 mm` H, `117 mΩ`) + `2× FDB52N20TM` (TO-263 `49 mΩ`) | **4× Mirror-Symmetric `PDFN5x6 / TDSON-8-1` (`5 × 6 × 1.10 mm`)**: `2×` **HL `S100P06F`** (`-60 V, 7.2 mΩ max, -100 A`, `C41406789`) + `2×` **XIN FEI HONG `FH3210GS`** (`100 V, 4.5 mΩ max, 78 A`, `C5453915`) | Slashes conduction loss `> 12×` (`+0.65 °C` rise at `2.89 A` stall!), survives `34 A` dead-short PTC clearing with zero `STRESS-08` fault, cuts FET cost `−71%`, and leaves `3.98 mm` roof clearance inside `SH1`! |
| **Inverter & Push-Pull Gate Drive** | TO-92 BJTs (`2N2222A` `40 V` / `2N2907A` / `2N5551`), `100 Ω / 3.3 kΩ / 4.7 kΩ` | High-voltage `SOT-23` BJTs (**`4×` `MMBT5551LT1G` `160 V` `V_CEO` for `Q1/Q2/Q3/Q5`** + `2×` `MMBT2907ALT1G` `-60 V`) + tuned `47 Ω` collector limit + asymmetric `10 kΩ / 18 kΩ` turn-on (`R11..R14`) + `10 Ω` `R_G_OFF` (`R19..R22`) + fast turn-off `BAT46W` Schottkys | Survives full `48.4 V` `D3` surge with `> 3.3×` `V_CEO` margin, achieves **0.00 A shoot-through across `9 V / 12 V / 28 V` (`Q9.I <= 3.06 A`!)**, and controls `dv/dt` harmonics into VHF/GPS bands. |
| **Switch-Node Snubbing & Hot-Loop Decoupling** | Single `47 µF` electrolytic + `100 nF` MLCC; zero RC snubbers | `10 Ω + 1.0 nF C0G` RC snubbers (`R24/C26`, `R25/C27`) + 10-cap tiered MLCC bank (`2× 4.7 µF` CCTC `C49451356` + `2× 2.2 µF` + `2× 100 nF` + `2× 10 nF` + `2× 100 pF` inside `SH1`) + 3× **TDK `YFF31AH2A104MT0Y0N`** AEC-Q200 `100 V / 10 A / 100 nF` 3-terminal feedthroughs (`FL1..FL3`, `C433069`) | Kills `50–400 MHz` drain-source ringing at the source and boosts low-MHz CM bypass across the shield boundary (`100 nF` vs `15 nF`). |
| **Power Input EMI Filter (`PWR+`/`PWR-`)** | `5KP30CA` TVS only — **zero CM/DM filtering** | **Brightking `5.0SMDJ30CA/TR13`** (`C522688`) 5 kW TVS + 5-decade Y-caps (`2.2 nF // 1 nF // 100 pF // 22 pF // 10 pF`) to `CHASSIS_RF` + cascaded **Murata `PLT10HH9016R0PNL`** (`L1`, `C2662173`) -> **TDK `ACM90V-701-2PL-TL00`** (`L2`, `C87510`) -> **cjiang `FEXU0630S4R7MGS`** (`4.7 µH, 17 mΩ, 8.3 A / 11 A, 3.0 mm H`, `C54140028`) + Middlebrook-damped **Lelon `HBW330M1JTR-0810`** (`33 µF 63 V 125 °C` hybrid, `C3031615` + `0.5 Ω` `R23`) | Multi-octave LF/HF CM + DM attenuation across `150 kHz – 5.85 GHz`; `GND` plane starts strictly behind `L2` (zero moat bridging!); `L3` `3.1 mm` shorter & `1/14th` cost! |
| **Control Input Isolation & Filtering (`SIG1`/`SIG2`)** | `LTV-827S` + `SMF15A` (`15 V` max, `1 kΩ`) — **zero input CM choke, zero PTCs** | **`F1/F2` Bourns `MF-MSMF020/60-2`** (`60 V, 0.2 A/0.4 A` PTCs) -> **`D4/D5` `SMF30A`** (`30 V / 48.4 V`) -> **`2× 10 pF 100 V C0G`** (`CY11..CY14`, `20 pF` total -> eliminates `448 MHz` `50 ns` edge `CHASSIS_RF` ring surge!) -> **Coilank `ACM2520T801W2`** (`L7` zero-crossing signal CM choke) -> **`C13/C14 = 100 pF 100 V C0G`** -> `R1/R2 = 1.5 kΩ 1 W 2512` -> `LTV-827S` (`R3/R4 = 18 kΩ`) | Universal `9–28.8 V` logic (Garmin GSA 28 + 12 V + 28 V aircraft bus), `<= 29%` NASA DER-01 on all signal caps, protects avionics GPIO (`14.5 mA` clamped on fault), slashes ground bounce `3×` (`RTN_EXT <= 78.6 mV` @ 12 V / `84.5 mV` @ 9 V / `131.2 mV` @ 28 V!). |
| **Motor Output Anti-Antenna Firewall & Folded PTCs** | Bare `SW_OUT1/2` routed straight to terminal block (acts as VHF/UHF dipole!) | `FL2/FL3` (`YFF31AH2A104`) -> **90°-folded `F3/F4` Littelfuse `RKEF500`** (`60 V, 5 A/10 A` PTCs right of `SH1` @ `X = 103.5 mm`, folded `-X` over Kapton-taped `SH1` -> `9.8–10.9 mm` H!) -> **Bourns `SRP5030CA-2R2M`** AEC-Q200 (`L4/L5`, `2.2 µH, 13.2/14.5 mΩ, 10 A Isat`, `C2046809`) + damped differential shunt (`C31 = 10 nF` + `R27 = 22 Ω`, `f_c = 758 kHz, Q = 0.95`) + `D14/D15` (`SMBJ30A`) -> **TDK `ACM90V-701-2PL-TL00`** (`L6` moat straddler) -> tri-decade C0G Y-caps (`100 pF // 22 pF // 10 pF`) + `SMBJ30CA` (`D16`) | `> 85 dB` DM attenuation @ `108 MHz` + `700 Ω` HF CM blocking right at board exit stops unshielded motor leads from radiating into VHF COM / GPS antennas, while slashing installed board height **`29.0 mm -> 11.2 mm`** (`-61.4%`) and inductor cost `−88%`! |
| **Terminals & Chassis Mounting (`#93/#96/#217`)** | 3× plastic `691137710002` screw blocks (`M3` metric) | **6 / 6 Unified US Imperial `#6-32` Keystone `8191` (`15 A`, `C238175`) bolted ring-terminal studs** (`J4` `PWR+`, `J5` `PWR-`, `J2` `SIG1`, `J6` `SIG2` @ `12.4 mm` `-X` pitch; `J1` `OUT1`, `J3` `OUT2` @ `28.0 mm` `+X` pitch) + **4× `#6-32` (`Ø3.7 mm`) plated `CHASSIS_RF` corner pads (`H1..H4`)** | 100% vibration-proof aircraft ring-lug retention across power, signal, AND motor terminals (zero rising-cage blocks, one screw SKU!) + closed `CHASSIS_RF` perimeter ring anchored to `GND` via `C30 (100 nF) // C32 (10 nF) // R26 (1 MΩ)` (zero DC ground loop!). |
| **Total Placed Parts** | `53` placed parts | `124` BOM/CPL placed parts + `4` plated `#6-32` mounting holes (`128` total footprints; **`44/44` unique LCSC SKUs live verified = `99.19%` turnkey**, `~$21.19/bd` live 10-bd SMT BOM!) | Complete avionics EMI + protection suite at `−55%` SMT BOM cost with 100% deep local JLCPCB stock (`>= 250` pcs each). |

---

## 5. Anti-EMF Spatial Partitioning & Moat Architecture

The Rev B board (`150.0 × 70.0 × 1.6 mm`, `Y_MID = 35.0 mm`) enforces a strict **5-zone linear RF progression** (`X = 0 -> 150 mm`) with zero copper plane bridging across any common-mode filter:

1. **Zone 1 — `INPUT` (`X = 0 .. 22 mm`):** `4×` bolted `#6-32` Keystone `8191` studs (`J4` `PWR+`, `J5` `PWR-`, `J2` `SIG1`, `J6` `SIG2` at uniform `12.4 mm` pitch), `D3` (`5.0SMDJ30CA`), 5-decade power Y-caps (`CY1..CY10`, top & bottom), `F1`/`F2` signal PTCs, `D4`/`D5` (`SMF30A`), and `CY11..CY14` signal Y-caps (`2× 10 pF 100 V C0G` per channel). All Y-caps terminate directly into the `CHASSIS_RF` perimeter ring tied to `H1`/`H2`.
2. **Zone 2 — `INPUT-EMI-OPTO` (`X = 22 .. 48 mm`):** `L1` (`PLT10HH`) and `L2` (`ACM90V`) straddle the power RF moat; `L7` (`ACM2520T801W2`, zero-crossing pinout: `SIG1` top / `SIG2` bottom) straddles the signal moat. Internal `In1.Cu` (`0` tracks!) and `B.Cu` `GND` planes start strictly at `X = 35.5 mm` — behind `L2` and `U1` (`LTV-827S`) — guaranteeing zero parasitic capacitance bridging across the input CM chokes or opto galvanic barrier. `L3` (`XAL6060-472MEC`) and Middlebrook-damped `C1`/`R23` finish DM filtering before `FL1` (`NFM31KC`) enters the shield wall.
3. **Zone 3 — `SHIELDED-HBRIDGE` (`X = 48 .. 100 mm`):** Completely enclosed inside **Laird `BMI-S-230-F`/`-C`** (`50.8 × 38.1 × 5.08 mm H`, centered at `(74.0, 35.0)`). Contains the mirror-symmetric 4× `TDSON-8-1` H-bridge (`Q7..Q10`), push-pull gate drivers (`Q3..Q6`), asymmetric gate resistors + turn-off Schottkys, RC snubbers (`R24/C26`, `R25/C27`), and 10-capacitor tiered hot-loop MLCC bank. `SH1` perimeter pads stitch into `In1.Cu` and `B.Cu` `GND` via `<= 2.4 mm` vias.
4. **Zone 4 — `OUTPUT-EMI` (`X = 100 .. 132 mm`):** `FL2`/`FL3` (`NFM31KC`) exit the right shield wall via `13.0 mm`-wide buried `In2.Cu` striplines directly to **`F3`/`F4` (`Littelfuse RKEF500`) at `X = 103.5 mm`** (folded `90°` `-X` over Kapton-taped `SH1`!), followed by `C28`/`C29` RF shunts, `L4`/`L5` (`XAL5030-222MEC`), `D14`/`D15` (`SMBJ30A`), and damped differential shunt `C31`/`R27`. Internal `In1.Cu` and `B.Cu` `GND` planes terminate cleanly at `X = 122.5 mm` — strictly BEFORE `L6` (`ACM90V` at `X = 126.2 mm`).
5. **Zone 5 — `OUTPUT` (`X = 132 .. 150 mm`):** Clean filtered `OUT1_EXT`/`OUT2_EXT` 2 oz pours, tri-decade C0G Y-caps (`CY15..CY20`: `100 pF // 22 pF // 10 pF`) to the `CHASSIS_RF` ring (closed across the right side on buried `In2.Cu` at `X = [135.2 .. 138.4]` cleanly underneath the unbroken `F.Cu` motor pours), `D16` (`SMBJ30CA`), and `J1`/`J3` `#6-32` motor studs (`28.0 mm` pitch).

---

## 6. 4× `60 V` Resettable PTC Overcurrent Protection & Folded Thermal Safety (`#137` / `#217`)

| RefDes | Protected Path | MPN / LCSC | Ratings & Ambient Thermal Derating | Fault Coordination Proof (Post-Route Extracted Copper, `run-189`) |
| :--- | :--- | :--- | :--- | :--- |
| **`F1`, `F2`** | Avionics PWM Inputs (`SIG1_EXT -> SIG1_P`, `SIG2_EXT -> SIG2_P`) ahead of `D4`/`D5` | Bourns **`MF-MSMF020/60-2`** (`C719178`, AEC-Q200, `1812`) | `60 V`, `0.20 A` hold @ `23 °C` (`0.17 A @ +40 °C`, `0.11 A @ +70 °C` — `> 6×` above `18 mA` max `28.8 V` LED current), `0.40 A` trip (`<= 500 mA`), `40 A I_max` | `short_sig_fault` (`12 V / 5 Ω` short): `F1` self-heats to `88.01 °C`, resistance jumps `> 1,000×` to `829.83 Ω`, clamping steady fault current to **`14.52 mA`** (`<< 500 mA` avionics limit); `F2/F3/F4` zero nuisance trips. |
| **`F3`, `F4`** | Bidirectional Motor Output Legs (`OUT1_FT -> OUT1_F`, `OUT2_FT -> OUT2_F`) folded `-X` over Kapton-taped `SH1` | Littelfuse **`RKEF500`** (`C315962`, UL/CSA/TÜV, `P=10.2 mm`, `>= 7.60 mm` leads) | `60 V` (`> 48.4 V` `TVS-02`), `5.0 A` hold @ `20 °C`, **`4.15 A` hold @ `+40 °C`, `3.06 A` hold @ `+70 °C`** (holds `2.89 A` 37D stall up to full `+70 °C` avionics bay!), `10.0 A` trip, `12–30 mΩ`, `40 A I_max` | `short_out_fault` (`24 V / 0.42 Ω` `~34 A` motor dead short): `F4` trips cleanly (`trips = 1`, `final(F4.tripped) = 1`), collapsing loop current to **`69.80 mA`**. `7.7 mΩ` `NVMFS5A160PLZT1G` + `13.1/13.2 mΩ` `XAL6060/5030` survive clearing with **`0` `STRESS-08` violations**. |

**Folded Mechanical Clearance & Thermal Expansion Rule:** Both `F3` and `F4` bend `90°` horizontally `-X` over Kapton-taped `SH1` (`5.08 + 0.07 = 5.15 mm`), hovering at **`Z = 6.8 .. 9.8 mm` nom (`10.9 mm` worst-case)** with **`~1.65–1.70 mm` vertical air gap** above Kapton and **`2.90 mm` lateral air gap** between wafers. Enclosure #4 Rev B uses a **soft silicone foam lid bumper (`<= 20 Shore 00`) with ZERO rigid clamping** so PTC wafers expand freely during trip events (see [`ASSEMBLY_NOTES.md`](../../pcb/pwm_amp_anti_emf/ASSEMBLY_NOTES.md)).

---

## 7. Post-Route Native Circuit Simulation & Copper-Chain Verification (Rev B)

### 7.1 Post-Route Native Circuit Gate (Extracted Copper: `368` Pads, `672` Tracks, `281` Vias, `39` Zones)

All **8/8 scenarios** pass both pre-route and post-route (`run-213`) with **`STRESS-01, 02, 03, 04, 05, 08` = `PASS` (`0` findings)** and **0.00 A shoot-through** across all voltage/signal corners:

| Scenario | Profile | Duration | Key Verified Post-Route Measurements (`run-213`) | Verdict |
| :--- | :--- | :---: | :--- | :---: |
| **`clock_in`** | `normal` | `0.16 s` | `24 V` bus / `12 V` PWM: `mean(M1.rpm) = +3865.19`, `Q7.I = 2.625 A`, `Q9.I = 2.551 A`, `Q10.I = 0.00 A` (**0.00 A shoot-through**), `Q7.vgs = -9.91 V`, `Q9.vgs = +9.89 V`, `VIN_CORE = 23.61..24.54 V`, **`max_abs(RTN_EXT) = 0.0786 V` (`78.6 mV`!)**, `0` PTC trips | **PASS** |
| **`reverse`** | `normal` | `0.16 s` | `24 V` bus / `12 V` PWM: `mean(M1.rpm) = -3865.15`, `Q8.I = 2.626 A`, `Q10.I = 2.551 A`, `Q9.I = 0.00 A` (**0.00 A shoot-through**), `VIN_CORE = 23.61..24.54 V`, `0` PTC trips | **PASS** |
| **`avionics_28v_sig`** | `normal` | `0.14 s` | **`28.0 V` bus / `28.0 V` avionics PWM:** `mean(M1.rpm) = +4205.55`, **`mean(F1.i) = 8.61 mA`**, **`max_abs(F1.i) = 75.32 mA`**, **`max_abs(RTN_EXT) = 0.1312 V`**, **`Q7.I = 3.060 A`, `Q9.I = 2.981 A`** (**0.00 A shoot-through!**), `VIN_CORE = 27.54..28.63 V`, `0` PTC trips | **PASS** |
| **`gsa28_9v_28v_bus`** | `normal` | `0.14 s` | **`28.8 V` alternator bus / `9.0 V` Garmin GSA 28 PWM:** `mean(M1.rpm) = +4284.92`, **`mean(F1.i) = 2.36 mA`**, **`Q7.I = 3.137 A`, `Q9.I = 3.059 A`** (**0.00 A shoot-through!**), `Q10.I = 0.00 A`, `VIN_CORE = 28.32..29.53 V`, **`max_abs(RTN_EXT) = 0.0845 V` (`84.5 mV`!)**, `0` PTC trips | **PASS** |
| **`hf_pwm_5khz`** | `normal` | `0.15 s` | `24 V` bus / `5 kHz` PWM: `mean(M1.rpm) = +3724.38`, `Q7.I = 1.854 A`, `Q9.I = 1.774 A`, `VIN_CORE = 23.58..24.37 V`, `0` PTC trips | **PASS** |
| **`stall_24v`** | `fault` | `10.0 s` | `max_abs(M1.rpm) = 7.68`, `max_abs(M1.i) = 2.886 A`, **`max_tj(Q8) = 25.64 °C`**, **`max_tj(Q9) = 25.65 °C`** (`+0.65 °C` rise!), `max(M1.Tw) = 40.83 °C`, `0` PTC trips | **PASS** |
| **`short_sig_fault`** | `fault` | `0.50 s` | `max(F1.r) = 829.83 Ω`, `max(F1.t_element) = 88.01 °C`, **`max_abs(F1.i) = 14.52 mA`** (`0.3..0.5 s`), `F2/F3/F4` `0` trips, `STRESS-02 = PASS` | **PASS** |
| **`short_out_fault`** | `fault` | `8.00 s` | **`trips(F4) = 1`, `final(F4.tripped) = 1`**, **`max_abs(F3.i) = 68.00 mA`**, **`max_abs(F4.i) = 68.00 mA`** (`6.0..8.0 s`), `F1/F2` `0` trips, `0` `STRESS-08` thermal violations | **PASS** |

### 7.2 IPC-2221B Copper-Chain Ampacity (`nihil pcb current`, `3.75 A × 1.25 = 4.69 A`, Budget `20 °C`)

| Chain ID | Copper Path | Worst-Case Bottleneck Cut | Area (`mm²`) vs Required | Worst Rise (`°C`) | Verdict |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`IN_24V_POWER`** | `J4 -> L1 -> L2 -> L3 -> FL1 -> Q7/Q8` | Stage 10: `6× 0.55 mm` via barrels + `F.Cu` track (`F.Cu` pours `0.5–1.9 °C`) | `0.2073` vs `0.1513` | **`11.9 °C`** | **PASS** |
| **`IN_24V_RETURN`** | `Q9/Q10 -> L2 -> L1 -> J5` | Stage 1: `6× 0.55 mm` via barrels (`RTN_CM1` `1.2 °C`, `RTN_EXT` `0.5 °C`) | `0.2073` vs `0.1513` | **`11.9 °C`** | **PASS** |
| **`OUT1_MOTOR_LEG`** | `Q7/Q9 -> FL2 -> F3 -> L4 -> L6 -> J1` | Stage 3: `6× 0.55 mm` via barrels (`OUT1_FT_In2.Cu` `7.17 mm` = **`8.8 °C`**; `F.Cu` pours `1.3–2.2 °C`) | `0.2073` vs `0.1513` | **`11.9 °C`** | **PASS** |
| **`OUT2_MOTOR_LEG`** | `Q8/Q10 -> FL3 -> F4 -> L5 -> L6 -> J3` | Stage 3: `6× 0.55 mm` via barrels (`OUT2_FT_In2.Cu` `6.77 mm` = **`9.6 °C`**; `F.Cu` pours `1.3–2.2 °C`) | `0.2073` vs `0.1513` | **`11.9 °C`** | **PASS** |

---

## 8. JLCPCB / LCSC Turnkey Manufacturing & SHA-256 Manifest (Rev B.2)

- **Fab Package (`pcb/pwm_amp_anti_emf/fab/`):**
  - Gerbers + Drill Zip: `pwm_amp_anti_emf_gerbers.zip` (`157,416 B`, `sha256:5b8ad2443ff9370eae64a692947ddd28e10b4589278135f25acd6745d0687e60`)
  - Turnkey BOM: `BOM_pwm_amp_anti_emf.csv` (`3,085 B`, `sha256:e118b2212171434ee9cd13c7d7b501a5753f88883603aeaafa21e0eb5b872ebc`, `50` rows / `124` placed / `123` LCSC = `99.19%`, unified `L2,L6` `C467043` + `14×` `C107033`!)
  - Turnkey CPL: `CPL_pwm_amp_anti_emf.csv` (`4,285 B`, `sha256:bd9b2cbe07892a58ed77f05405be3725b997b19bfbe467fc49b52e61ed5c5af4`, `124` placements — **bit-for-bit identical to Rev B `286db43` & Rev B.1 `d6e0c53`!**)
  - Board Fab Note: `FAB_ORDER_NOTE.txt` (`1,338 B`, `sha256:3006e61a1158fbfe4ecf5b4acf0a066207e79ce4988dad54732d8f713c856732`)
  - 3-D Mechanical STEP: `pwm_amp_anti_emf.step` (`1,564,308 B`, `sha256:47532d49b8035ad31e7c47968dd89da680a7fcd1ff6121fe884906c709f279f0` — zero Enclosure #4 Rev B impact!)
  - Verified Netlist & Results: `pwm_amp_anti_emf_netlist.json` (`sha256:8d1f557829ccb8fc32f5d4a635d805f5fdfc42048252e8da14f44b71454fa7cf`), `pwm_amp_anti_emf_results.json` (`sha256:8d261bfc898c1c95e8c86eccfbfa0878f05e47ff1c01bc10a0958939a77800bc`)
- **Full Step-by-Step Assembly Instructions:** See [`pcb/pwm_amp_anti_emf/ASSEMBLY_NOTES.md`](../../pcb/pwm_amp_anti_emf/ASSEMBLY_NOTES.md) for JLCPCB settings, ENIG vs HASL option, `SH1` hand-solder + Kapton strip, 90°-folded `F3`/`F4` lead-forming, and soft silicone lid bumper guidance.

---

## 9. Locked Rev B Mechanical Coordinates — For Half-Height `PA612-CF15` Enclosure #4 Rev B (`@cad-engineer`)

- **PCB Outline:** **`150.0 × 70.0 × 1.6 mm`** (KiCad origin `(0, 0)` top-left, `+X` right, `+Y` down; CAD center-origin `x_c = x - 75.0`, `y_c = 35.0 - y_down`).
- **Source of Truth:** `pcb/pwm_amp_anti_emf/fab/pwm_amp_anti_emf.step` (`1,564,308 B`, `sha256:d5574398...`) and `pcb/pwm_amp_anti_emf/pwm_amp_anti_emf_cad_fit.json`.
- **PCB <-> Enclosure #4 Rev B Legend Parity:** `EMF-VOLT ANTI-EMF PWM AMP 12-30V REV B`, `PWR+`, `PWR-`, `SIG1`, `SIG2`, `OUT1`, `OUT2`.
- **Max Board Envelope:** **`Z_top_max = 11.2 mm`** (Keystone `8191` `#6-32` studs; `~14.0 mm` w/ `#6` ring lug + pan-head screw); **`Z_bot_max = 1.10 mm` SMD (`Q1/Q2`) / `~1.5–2.0 mm` trimmed THT leads** -> keep `>= 3.5 mm` standoff bosses.

| Feature / RefDes | Function & Package | KiCad `(x, y_down)` mm | CAD Center `(x_c, y_c)` mm | Bounding Box `[x_min..x_max] × [y_min..y_max]` (KiCad mm) | Max Z Height (mm) | Mechanical Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`H1`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(5.5, 5.5)` | `(-69.5, +29.5)` | `[1.51..9.50] × [1.50..9.50]` (`Ø8.0 mm` pad) | `0.1` | `139.0 × 59.0 mm` symmetric pattern; `+Y` RF lug notch |
| **`H2`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(5.5, 64.5)` | `(-69.5, -29.5)` | `[1.51..9.50] × [60.50..68.50]` (`Ø8.0 mm` pad) | `0.1` | `1.5 mm` clear of `J6` courtyard |
| **`H3`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(144.5, 5.5)` | `(+69.5, +29.5)` | `[140.51..148.50] × [1.50..9.50]` (`Ø8.0 mm` pad) | `0.1` | All 4 holes stitched on `CHASSIS_RF` ring |
| **`H4`** | Corner `#6-32` (`Ø3.7 mm`) `CHASSIS_RF` | `(144.5, 64.5)` | `(+69.5, -29.5)` | `[140.51..148.50] × [60.50..68.50]` (`Ø8.0 mm` pad) | `0.1` | `5.5 mm` corner inset |
| **`J4`** | `PWR+` (`12–30 V`) Stud (Keystone `8191`, `#6-32`) | `(6.0, 16.4)` | `(-69.0, +18.6)` | `[1.56..10.45] × [10.96..21.85]` | **`11.2`** (`~14` w/ lug+screw) | `-X` bay; `12.40 mm` pitch -> `2.2 mm` fin + `10.2 mm` cell |
| **`J5`** | `PWR-` Return Stud (Keystone `8191`, `#6-32`) | `(6.0, 28.8)` | `(-69.0, +6.2)` | `[1.56..10.45] × [23.36..34.25]` | **`11.2`** (`~14` w/ lug+screw) | `-X` bay; `12.40 mm` uniform pitch |
| **`J2`** | `SIG1` (`9–28.8 V`) Stud (Keystone `8191`, `#6-32`) | `(6.0, 41.2)` | `(-69.0, -6.2)` | `[1.56..10.45] × [35.76..46.65]` | **`11.2`** (`~14` w/ lug+screw) | `-X` bay; `12.40 mm` uniform pitch |
| **`J6`** | `SIG2` (`9–28.8 V`) Stud (Keystone `8191`, `#6-32`) | `(6.0, 53.6)` | `(-69.0, -18.6)` | `[1.56..10.45] × [48.16..59.05]` | **`11.2`** (`~14` w/ lug+screw) | `-X` bay; `1.5 mm` clear of `H2` pad |
| **`J1`** | `OUT1` Motor Stud (Keystone `8191`, `#6-32`) | `(144.0, 21.0)` | `(+69.0, +14.0)` | `[139.56..148.45] × [15.56..26.45]` | **`11.2`** (`~14` w/ lug+screw) | `+X` motor bay; `28.00 mm` Y pitch to `J3` |
| **`J3`** | `OUT2` Motor Stud (Keystone `8191`, `#6-32`) | `(144.0, 49.0)` | `(+69.0, -14.0)` | `[139.56..148.45] × [43.56..54.45]` | **`11.2`** (`~14` w/ lug+screw) | `+X` motor bay; `#6-32` Phillips #2 top access |
| **`F3` (Folded `-X`)** | `OUT1` PTC (`RKEF500`, `24.1 × 29.0 × 3.0 mm`) | Pads `(103.5, 21.5)` | Wafer `(+13.9, +13.5)` | **Installed Folded Wafer:** `[76.0..101.8] × [9.45..33.55]` | **`9.8` nom / `10.9` max** | Bent `90°` `-X` over Kapton-taped `SH1` (`Z = 6.8..9.8 mm`, `~1.7 mm` air gap); soft silicone lid bumper (NO rigid clamp!) |
| **`F4` (Folded `-X`)** | `OUT2` PTC (`RKEF500`, `24.1 × 29.0 × 3.0 mm`) | Pads `(103.5, 48.5)` | Wafer `(+13.9, -13.5)` | **Installed Folded Wafer:** `[76.0..101.8] × [36.45..60.55]` | **`9.8` nom / `10.9` max** | Bent `90°` `-X` over Kapton-taped `SH1` (`2.90 mm` lateral gap to `F3`, `9.45 mm` to PCB edge) |
| **`SH1`** | RF Shield Can (`Laird BMI-S-230-F`/`-C` + Kapton) | `(74.0, 35.0)` | `(-1.0, 0.0)` | `[47.91..100.10] × [15.26..54.75]` | `5.08` (`5.15` w/ Kapton) | Centered RF cage enclosing H-bridge |
| **`C1`** | Bulk Hybrid Polymer (`HBW330M1JTR-0810`, `63 V`) | `(40.5, 32.5)` | `(-34.5, +2.5)` | `[33.81..47.20] × [26.96..38.05]` | `10.2` | Tallest non-terminal SMT part |
| **`L1`** | Input LF CM Choke (`PLT10HH9016R0PNL`) | `(22.2, 24.5)` | `(-52.8, +10.5)` | `[18.46..25.95] × [16.06..32.95]` | `9.4` | Input EMI zone |
| **`L3`** | Input DM Inductor (`FEXU0630S4R7MGS`) | `(43.2, 18.0)` | `(-31.8, +17.0)` | `[39.63..46.78] × [14.33..21.68]` | `3.0` | `3.1 mm` shorter than Rev B `XAL6060` |
| **`L2`, `L6`** | Input / Output HF CM Chokes (`SMCM9070-701T`) | `(32.5, 21.5)` / `(126.2, 35.0)` | `(-42.5, +13.5)` / `(+51.2, 0.0)` | `11.9 × 7.9 mm` each | `4.8` | Moat straddlers (`C467043`, active SMT) |
| **`L4`, `L5`** | Output Slew Inductors (`SRP5030CA-2R2M`) | `(113.2, 26.5)` / `(113.2, 43.5)` | `(+38.2, +8.5)` / `(+38.2, -8.5)` | `6.1 × 6.3 mm` each | `3.0` | Output EMI zone (AEC-Q200) |
| **`B.Cu` Bottom Envelope** | `SOT-23` `Q1/Q2`, passives, trimmed THT leads | Bottom side (`-Z`) | — | See `cad_fit.json` | **`1.10` SMD / `<= 1.5–2.0` THT** | Cleared by `>= 3.5 mm` standoff bosses in Enclosure #4 Rev B |

---

## 10. Interactive Nihil Sandbox Controls (`#80` / `#222`) & FDTD Inputs (`@emi-sim`)

### 10.1 Interactive Sandbox Sliders, Live Scopes & Gauges
Load `pcb/pwm_amp_anti_emf/pwm_amp_anti_emf_netlist.json` in Nihil Circuit Sandbox (after `nihil build module`) to sweep live operating points with zero archived data needed:
- **Sliders (`7` live controls):** `VIN_SRC.v` (`12–30 V`), `PWM1.v_high` (`9–28 V`), `PWM1.duty` (`0–1`), `PWM1.f_hz` (`100–10,000 Hz`), `PWM2.duty` (`0–1`), `LOAD.t_load_nm` (`0–0.08 N·m`), `env.ambient_c` (`-20..+70 °C`).
- **Live Scopes (`ui.watch` `form: "scope"`):** `OUT1_EXT`, `OUT2_EXT`, `VIN_CORE`, `RTN_EXT`.
- **Live Bar Gauges (`ui.watch` `form: "bar"`):** `M1.rpm`, `M1.i`, `Q7.Tj`, `Q8.Tj`, `M1.Tw`.
- **Verification Scenarios (`8`):** `clock_in`, `reverse`, `avionics_28v_sig`, `gsa28_9v_28v_bus`, `hf_pwm_5khz`, `stall_24v`, `short_sig_fault`, `short_out_fault` (+ `emissions.cscn`).

### 10.2 Before-vs-After RTX 5090 CUDA 3-D Yee FDTD `--re` & TLM PDN Comparison (`@emi-sim`)
- **Baseline Demo:** `L:\Dev\nihil\demo\pcb\example_pwm_amp\pwm_drive_netlist.json` + `kicad/pwm_amp.kicad_pcb`
- **Upgraded Anti-EMF Board (Rev B.2):** `L:\Dev\emf_volt\pcb\pwm_amp_anti_emf\pwm_amp_anti_emf_netlist.json` (`sha256:8d1f557829ccb8fc32f5d4a635d805f5fdfc42048252e8da14f44b71454fa7cf`) + `L:\Dev\emf_volt\pcb\pwm_amp_anti_emf\kicad\pwm_amp_anti_emf.kicad_pcb` + `scenarios/emissions.cscn` (`fields.re.distance_m = 3.0`, `f_rep = 1000 Hz`)
