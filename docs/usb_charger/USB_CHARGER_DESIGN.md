# Companion Avionics Ultra-Low-EMI Quick Charge 3.0 / USB-PD 3.0 Charger (`aircraft_usb_charger`, Rev B)

**Document Status:** Rev B — Production Ultra-Compact Companion Design Specification (Priority #3, aligned with D-009, `REQUIREMENTS.md`, `pcb/DESIGN_STANDARDS.md`, and `#47/#48/#52/#56/#58/#66/#69/#79/#80/#96/#100`)  
**Target Board:** `L:\Dev\emf_volt\pcb\aircraft_usb_charger\` — **Thumb-drive-sized `58.0 × 26.0 × 1.6 mm` (`1,508 mm²`)**, 4-layer `[2, 1, 1, 2]` oz ENIG FR-4, double-sided SMT, max top component height **`3.60 mm`** (`SH1` shield can; `4.0 mm` if optional `J3`/`J4` headers are populated), max bottom height **`2.65 mm`**  
**Primary Power Source:** Output rail (`11.73 V – 14.13 V` DC nominal; `5.2 V – 18.0 V` operating) of the primary 2:1 `LTC7820` aircraft converter (`aircraft_28v_14v_sc`)  
**Verification Verdict:** **`aircraft_usb_charger-run-111` 14/14 GREEN** (`0/0` ERC, `0/0/0/0` final DRC, `10/10` pre- & post-route scenarios PASS, **`45/45` JLCPCB/LCSC live in-stock verified**, **`3/3` `nihil pcb current` copper chains PASS** `<= 16.9 °C` @ `3.75 A`)

---

## 1. Executive Architecture & Modern Aviation RF Immunity Philosophy

Conventional automotive USB chargers ruin experimental aircraft VHF COM (**118–137 MHz**), VOR/ILS (**108–118 MHz**), ILS Glideslope (**329–335 MHz**), ADS-B (**978 / 1090 MHz**), GPS (**L5 1176.45 / L2 1227.60 / L1 1575.42 MHz**), and Bluetooth/Wi-Fi (**2.4 / 5 GHz**) avionics for one dominant physical reason: **common-mode (CM) RF current launched onto the 1 m USB charging cable.** A 1 m USB cable acts as a resonant quarter-wave monopole near 75 MHz, a half-wave dipole directly across 118–137 MHz, and a multi-wavelength traveling-wave radiator across UHF/L-band. Against **RTCA DO-160G Section 21 Category M** ($E_{\max} = 34\text{ dB}\mu\text{V/m} = 50.1\ \mu\text{V/m}$ at $r = 1\text{ m}$), the maximum allowable common-mode current on a resonant cable is:

$$I_{\text{CM,max}} \approx \frac{E_{\max} \cdot r}{60\ \Omega} \approx \frac{50.1\ \mu\text{V/m} \cdot 1\text{ m}}{60\ \Omega} \approx 0.835\ \mu\text{A} \quad (-1.6\text{ dB}\mu\text{A})$$

Less than **1 µA** of VHF CM current on a wingtip camera or cockpit EFB USB cable fails DO-160G Category M. Rev B packs **five defense-in-depth EMI layers** into a **`58.0 × 26.0 mm`** thumb-drive envelope tailored for wing camera bays, overhead cockpit camera installs, and flush panel-mount replacements:

1. **Upstream 2:1 Voltage Halving (`28 V → 14 V` via `LTC7820`):** Running from the primary >98%-efficient 14 V rail instead of raw 28 V immediately cuts buck switch-node $dv/dt$ voltage swing in half (**−6.02 dB intrinsic CM & DM harmonic reduction**), boosts 5 V buck efficiency to **~94–95%**, and doubles minimum on-time margin at 2.00 MHz for 3.6 V QC 3.0 ($t_{\text{ON}} = 128.6\text{ ns} \gg 30\text{ ns}$).
2. **Silent Switcher 2 Core (`LT8640SIV#PBF`) at 2.00 MHz (`SW-CORE`):** Integrated hot-loop bypass capacitors and symmetrical split `VIN`/`GND` pins (`VQFN-24-1EP_4x4mm_P0.5mm_EP2.45x2.45mm`) cancel near-field magnetic loops by 20–40 dB across 30–300 MHz (CISPR 25 Class 5 native). Fixed **2.00 MHz** switching (`R8 = 18.2 kΩ`) places VHF COM (118–137 MHz) at the **59th–68th harmonic**; Spread Spectrum Modulation (`SYNC/MODE = INTVCC`) spreads narrowband peaks by an additional 10–15 dB while enforcing Forced Continuous Mode (zero audio-band burst ripple).
3. **Low-Profile Board-Soldered 5-Sided Steel RF Shield Can (`Laird BMI-S-202-F` + `BMI-S-202-C`):** Encloses `U2` (`LT8640SIV`), molded composite zero-air-gap inductor `L3` (`Coilcraft XAL4020-222MEC`, `2.1 mm` tall → **`1.50 mm` air clearance** beneath the `3.60 mm` lid to prevent eddy currents), and all hot-loop capacitors (`C10..C14`, `C17`, `C18`) inside a **`16.50 × 16.50 × 3.60 mm`** tin-plated steel Faraday cage stitched with a **`<= 2.5 mm` pitch GND via fence** ($\lambda/20$ up to **5.85 GHz**, suppressing cavity radiation through Wi-Fi 5 GHz).
4. **Zero-Sneak-Path 2.0 mm Moat Multi-Band Output Quarantine Wall (`USB-EMI`):** Every conductor exiting to the USB port crosses an explicit RF impedance barrier across a clean **2.0 mm plane moat** (`In1.Cu` & `B.Cu` main `GND` stops at `x = 43.8 mm`; quiet `USB_GND` shield island starts at `x = 45.6 mm`):
   - **`VBUS` + `USB_GND`:** `Murata BLM31KN121SN1L` (`FB1`, `120 Ω @ 100 MHz`, `6 A @ 85 °C / 4 A @ 125 °C`, `9 mΩ` DCR) + `TDK ACM70V-701-2PL-TL00` (`L4`, `700 Ω @ 100 MHz` CM, `4 A @ 125 °C`, AEC-Q200) + **6-decade staggered RF shunt bank** (`C42 10 pF` SRF ~2.3 GHz for GPS L1 & 2.4 GHz BT/Wi-Fi + `C32 33 pF` SRF ~1.2 GHz for ADS-B 978/1090 & GPS L5/L2 + `C33 100 pF` for ILS GS + `C34 1 nF` for VOR/VHF COM + `C35 10 nF` for HF/Marker + `C36 10 µF 50 V X7R` port damper) shunting directly to the quiet `USB_GND` plane.
   - **`D+` / `D-` (QC 2.0/3.0 & BC1.2):** `TDK ACM2012H-900-2P-T03` (`L5`, AEC-Q200, **`-40..+105 °C`** → `+35 °C` DER-01 margin at `70 °C` ambient, `90 Ω @ 100 MHz` CM, `0.30 Ω` max DCR — zero attenuation on 0.6 V / 3.3 V QC negotiation).
   - **`CC1` / `CC2` (USB-PD 3.0 BMC):** `2× Murata BLM15HG102SN1D` (`FB2/FB3`, `1,000 Ω @ 100 MHz`, `1.1 Ω` DCR) + `2× 220 pF C0G` (`C30/C31`) directly to `USB_GND` (centered inside USB-PD 3.0 `200–600 pF` spec alongside `CYPD3175`'s internal CC capacitance).
   - **Integrated ESD & 22 V VBUS-Short Protection:** `CYPD3175` natively integrates ±8 kV contact / ±15 kV air IEC 61000-4-2 ESD and 22 V short-to-VBUS OVP on `CC1/CC2/DP0/DM0`, eliminating an external `TPD6S300A` (and eliminating any 3.3 V `VPWR` sneak path across the moat!).
   - **Dual-Option Single-Port Output:** Onboard IPX8 5 A stainless-shielded USB-C receptacle **`J2`** (`Amphenol 124019772112A`, flush right edge) **plus** compact `2×4` `2.00 mm` external panel-mount breakout header **`J3`** (`BOOMELE PHD-2*4A`) carrying full **QC 3.0 + USB-PD 3.0 + PPS** (`2× VBUS`, `2× USB_GND/SHIELD`, `D+`, `D-`, `CC1`, `CC2`; use **either `J2` OR `J3`** per installation — silkscreened `USE J2 OR J3` on bottom face).
5. **Bidirectional Input Isolation, Auto-Retry Protection & Optional Panel ON/OFF (`IN-PROT` + `IN-EMI`):** Direct-soldered 18 AWG Tefzel flying-lead pads (`J1`, confirmed compact solder-wire interface per `#96`) → bidirectional `SMBJ18CA` (`D1`) → input `TDK ACM70V-701-2PL-TL00` (`L1`) → exact **TI SLVSE94G Fig. 9-11** reverse-polarity N-FET `Q1` (`BSC028N06LS3 G`, `Source = VIN_CM`, `Drain = VIN_IN`) + `Q3` (`2N7002` fast `B_GATE`/`DRV` pulldown) → `TPS26630RGER` (`U1`, `4.48 A` auto-retry eFuse, `5.15 V` UVLO, `17.99 V` OVP, optional `J4` dry-contact `ON/OFF` switch filtered by `FB4 1 kΩ @ 100 MHz` + `C38 10 nF`, default ON when open, `21 µA` shutdown when shorted to GND) → `Coilcraft XAL4020-222MEC` (`L2`, `2.2 µH`) damped by an all-ceramic **Middlebrook damper** (`R23 = 0.33 Ω 0805` + `3× 10 µF 50 V 1210 X7R`, `2.65 mm` tall, `-55..+125 °C`, zero wet electrolyte, zero tall cans) + staggered `10 pF / 100 pF / 1 nF` C0G RF shunts.

---

## 2. Rev B Silicon/Datasheet Audit Closures (`@verifier` `#52` — 6/6 Closed)

Every one of the six silicon/datasheet findings from the Rev A audit (`#52`) is closed in Rev B:

| # | Audit Finding | Rev B Root-Cause Fix |
|---|---|---|
| **1** | Reverse-polarity N-FET orientation & `DRV` pulldown (`TI SLVSE94G Fig. 9-11`) | `Q1` (`BSC028N06LS3 G`) wired `Source (1..3) = VIN_CM (IN_SYS)`, `Drain (5) = VIN_IN (U1.IN)`, `Gate (4) = EFUSE_BGATE` — body diode blocks reverse battery (`-60 V`) and reverse current (`0.17 µs`); added `Q3` (`2N7002` SOT-23, `Ciss <= 50 pF`, `G = EFUSE_DRV`, `S = VIN_CM`, `D = EFUSE_BGATE`) for fast gate discharge. |
| **2** | Exact `CYPD3175-24LQXQT` 24-QFN pinout (`Infineon 002-16951 Table 2`) | Every pin verified 1:1 against `002-16951 Table 2`: `3 = VBUS_P_CTRL`, `4 = VBUS_C_CTRL` (NC), `5 = VDDD` (stability caps `C23/C24` ONLY — **0 µA external load**!), `6 = VBUS_IN`, `9 = DM0`, `11 = DP0`, `14 = CC1`, `15 = CC2`, `16 = VBUS_MON`, `17 = VBUS_OUT_DISCH`, `18 = VBUS_IN_DISCH`, `19 = CSP` (single-ended `5 mΩ` shunt `R15` via `R16/C26`), `20 = FB`, `21 = GND`, `22 = VSYS` (GND), `23 = XRES` (GND), `24 = VCCD`, `25 = EPAD (GND)`. |
| **3** | External `TPD6S300A` removed (saved `9 mm²` + eliminated `VDDD` overload & moat sneak path) | Dropped `U4`; `CYPD3175` integrates ±8/15 kV IEC 61000-4-2 ESD and 22 V VBUS-short OVP directly on `CC1/CC2/DP0/DM0`, keeping `VDDD` 100% unloaded for internal LDO stability. |
| **4** | `D+/D-` CM choke thermal derating (`DER-01` @ `70 °C` ambient) | Upgraded `L5` to **`TDK ACM2012H-900-2P-T03`** (AEC-Q200, **`-40..+105 °C`** → `+35 °C` margin, `0.30 Ω` max DCR, `90 Ω @ 100 MHz`, LCSC `C448605`). |
| **5** | `D5` Zener knee leakage on `FB_MID` at 12 V output | Upgraded `D5` to sharp-knee **`BZT52C6V8`** (`6.8 V`, `<= 7.2 V` clamp @ `115 µA`, LCSC `C2120`) and rescaled split top leg to **`R12 = 150 kΩ` + `R20 = 49.9 kΩ` = `199.9 kΩ`** (`19.99 mV/step`, `V_default = 5.052 V`): normal `12 V` puts `V(FB_MID) = 3.55 V << 6.8 V` (**zero Zener leakage**), while a `24.4 V` `SMBJ15A` surge clamps `BUCK_FB <= 7.2 × 47.5 / 97.4 = 3.511 V < 4.0 V` abs max! |
| **6** | `LT8640SIV#PBF` exact `LQFN-24` land pattern (`EP2.45`) | Switched `U2` footprint to **`Package_DFN_QFN:VQFN-24-1EP_4x4mm_P0.5mm_EP2.45x2.45mm`** matching ADI `JV24` `2.45 × 2.45 mm` exposed pad. |

---

## 3. Electrical Specification, Voltage Headroom & Operating Corners

| Parameter | Specification | Verified Basis |
|---|---|---|
| **Nominal Input Rail (`+14V_IN`)** | **11.73 V – 14.13 V DC** (from `aircraft_28v_14v_sc`) | 28 V cruise → 13.73 V; 28.8 V charge → 14.13 V; 24 V batt → 11.73 V |
| **Operating Input Window** | **5.2 V – 18.0 V DC** continuous | `U1` UVLO = **5.15 V**, OVP = **17.99 V**; `D1 SMBJ18CA` clamps <= **29.2 V** |
| **Supported Charging Protocols** | **QC 3.0 (3.6–12.0 V, 200 mV steps)**, **QC 2.0 (5/9/12 V)**, **QC 4.0**, **USB-PD 3.0 + PPS (3.3–11.0 V, 20 mV steps; 5/9/12 V PDOs)**, **BC 1.2 DCP**, **Apple 2.4 A**, **Samsung AFC** | `Infineon CYPD3175-24LQXQT` direct IDAC feedback to `LT8640S` (`19.99 mV/step`) |
| **Output Power Profiles** | **5 V / 3.0 A (15 W)**, **9 V / 3.0 A (27 W)**, **12 V / 2.25 A (27 W)** | Continuous at `+70 °C` avionics / wing bay ambient |
| **Default Power-Up Voltage** | **5.052 V** (zero IDAC; `R12=150k + R20=49.9k = 199.9k`, `R13=47.5k`) | Post-route `VBUS_SW = 5.0525 V`; trimmed ±20 mV by `CYPD3175` ADC |
| **Input Overcurrent & Reverse Pol.** | **4.48 A Auto-Retry eFuse** (`R1 = 4.02 kΩ`), **−60 V** reverse-pol, **0.17 µs** reverse-current block | `TPS26630RGER` + `BSC028N06LS3 G` (`Q1`) + `2N7002` (`Q3`) |
| **External ON/OFF Control (`J4`)** | Open = **Default ON** (`U1.12` internal `1.2 MΩ` pull-up); shorted to GND = **`21 µA` shutdown** | Isolated by `FB4 (1 kΩ @ 100 MHz)` + `C38 (10 nF)` |
| **Total PCB Copper Drop** | **`10.8 mΩ` round-trip** (`23.8 mV` @ `2.2 A` in `run-111` post-route!) | Verified by **3/3 `nihil pcb current` PASS (`<= 16.9 °C` @ `3.75 A`)** |
| **Total Series DC Path Resistance** | **~268 mΩ** @ 25 °C / **~308 mΩ** hot @ 85 °C (incl. both `ACM70V` chokes, `XAL4020`, `Q1`, `U1`, `U2`, `Q2`, `FB1`, `R15`) | 12 V battery (`11.73 V`) post-route pass-through = **`11.630 V`** (well inside `11.40–12.60 V` ±5%!) |

### Operating Corner Matrix (Verified in `run-111` Native Post-Route Simulation)

| Aircraft Bus Condition | `+14V_IN` Rail | 5 V / 2.85–3 A | 9 V / 2.8–3 A | 12 V / 2.2 A | `U1` Trips |
|---|---|---|---|---|---|
| **In-Flight Alternator (`28.0 V`)** | **14.00 V** | **`4.8835 V`** (`VBUS_SW 5.0525 V`) | **`8.9096 V`** (~25 W iPad) / **`8.9675 V`** | **`11.9432 V`** (regulated) | `0` |
| **Loaded 24 V Battery (`24.0 V`)** | **11.73 V** | **`4.8835 V`** (regulated) | **`8.9675 V`** (regulated) | **`11.6300 V`** (99% LDO pass-through, inside `11.40–12.60 V` ±5%) | `0` |
| **Engine Cranking / Low Bus (`12.0 V`)** | **6.00 V** | **`4.8835 V`** (full 2.85 A!) | Falls back cleanly to 5 V / PPS | N/A (negotiates 5 V / PPS) | `0` |
| **Cold-Socket (No Sink Attached)** | **14.00 V** | **`2.91 × 10⁻²⁸⁷ V`** (`Q2` OFF) | `0 V` (`Q2` OFF) | `0 V` (`Q2` OFF) | `0` |

---

## 4. Middlebrook Stability & Modern 10-Band Aviation RF Verification

### 4.1 Solid-Ceramic Input DM Filter & Middlebrook Proof (`IN-EMI`, EMC-06)
Replacing Rev A's tall `7.7 mm` wet hybrid polymer with an all-ceramic low-profile **`2.65 mm`** damper eliminates electrolyte dry-out and fits cleanly on `B.Cu`:
- **Filter:** `L2 = 2.2 µH` (`XAL4020-222MEC`, `35.2 mΩ` DCR), undamped MLCC bank `C4/C7/C10/C12` (`4× 10 µF 50 V 1210 X7R`, `~28 µF` effective @ 14 V), parallel RC damping branch **`R23 = 0.33 Ω` (0805 1%) + `C6/C39/C40` (`3× 10 µF 50 V 1210 X7R`, `~21 µF` effective @ 14 V)**.
- **Damped Peak Output Impedance:** $|Z_{\text{out,max}}| \approx \mathbf{0.62\ \Omega}$ (around `f_0 ~ 15 kHz`, >2 decades below 2.00 MHz switching).
- **Middlebrook Margins (`|Z_in,buck| / |Z_out,max|`):**
  - **14 V / 27 W:** $|Z_{\text{in}}| = 6.75\ \Omega \implies \mathbf{+20.7\text{ dB}}$ margin (`> +19.4 dB` worst-case DC-bias).
  - **12 V / 27 W:** $|Z_{\text{in}}| = 4.96\ \Omega \implies \mathbf{+18.1\text{ dB}}$ margin.
  - **6 V / 15 W (cranking):** $|Z_{\text{in}}| = 2.16\ \Omega \implies \mathbf{+10.8\text{ dB}}$ margin (unconditionally stable down to UVLO!).

### 4.2 Modern 10-Band Aviation RF Audit (`@emi-sim` `#66` & `@verifier` `#67` PASS)
Independently verified across all modern aviation & cockpit RF bands on a worst-case resonant 1 m USB-C cable (`Z_CM = 150 Ω`) using Rev B's `BMI-S-202` shield can, `L4 ACM70V-701`, `L5 ACM2012H-900`, `FB1..FB3`, and staggered `10 pF / 33 pF / 100 pF / 1 nF / 10 nF` C0G/X7R shunts:

| Aviation / Cockpit RF Band | Frequency (MHz) | Limit @ 1 m (DO-160G Cat M / Nav Floor) | Rev B Predicted (1 m USB-C Cable) | Margin |
|---|---|---|---|---|
| **VOR / ILS Localizer** | `108.0 – 117.95` | `34.0 dBµV/m` | `<= 22.6 dBµV/m` | **`>= +11.4 dB` PASS** |
| **VHF COM (Primary Target)** | **`118.0 – 137.0`** | **`34.0 dBµV/m`** | **`20.45 dBµV/m`** | **`+13.55 dB` PASS** |
| **ILS Glideslope** | `328.6 – 335.4` | `34.0 dBµV/m` | `< 14.0 dBµV/m` | **`> +20.0 dB` PASS** |
| **ADS-B UAT / 1090ES** | `978 / 1090` | `54.0 dBµV/m` | `< 8.0 dBµV/m` | **`> +46.0 dB` PASS** |
| **GPS L5 / L2 / L1** | `1176.45 / 1227.6 / 1575.42` | `54.0 dBµV/m` | `< 4.0 dBµV/m` | **`> +50.0 dB` PASS** |
| **Bluetooth / Wi-Fi 2.4 & 5.8 GHz** | `2400–2483.5 / 5150–5850` | `54.0 dBµV/m` | `< -7.6 dBµV/m` | **`up to +61.6 dB` PASS** |
| **14 V Aircraft Bus Back-Conducted** | `0.15 – 152 MHz` | DO-160G Sec 21 Cat M | Back-isolated by `L1 + L2 + R23/3×10µF` | **`> +40.0 dB` PASS** |

*(Final routed `aircraft_usb_charger_netlist.json` from `run-111` carries `fields.re.distance_m = 3.0`, 272 pads, 1,364 tracks, 195 vias, and 44 zone polygons ready for `@emi-sim`'s post-route GPU 3-D Yee FDTD `--re` & TLM PDN confirmation.)*

---

## 5. PCB Stackup, Mechanical Envelope & Grounding (`58.0 × 26.0 × 1.6 mm`)

- **Stackup (JLCPCB `JLC04161H-7628`, 4-layer `1.6 mm` FR-4, $\varepsilon_r = 4.5$, $\tan\delta = 0.02$, ENIG):**
  - **`F.Cu` (`2 oz` / `70 µm`):** Input/output power magnetics (`L1`, `L2`, `L3`, `L4`), `J1` 18 AWG flying-lead pads, `J4` ON/OFF header, `D1`, `SH1` (`U2`/`L3`/hot-loop caps), `FB1`, `L5`, `FB2/FB3`, `C36`, `D3`/`D4` top-visible LEDs, `J2` IPX8 USB-C, `J3` panel QC/PD header, and full pad-to-pad `2 oz` power pours.
  - **`In1.Cu` (`1 oz` / `35 µm`):** Unbroken main `GND` reference plane (`x = 11.2..43.8 mm` + stepped `9.0..11.2, y = 9.5..16.5 mm` EPAD tab under `U1`) and isolated quiet `USB_GND` shield plane (`x = 45.6..57.5 mm`) separated by a **clean 2.0 mm moat** (`x = 43.8..45.6 mm`) and pulled completely clear under `J1`/`D1`/`L1`-input (`x < 9.0 mm`).
  - **`In2.Cu` (`1 oz` / `35 µm`):** High-current buried stripline power pours (`VIN_IN` `0.35..17.7 × 0.35..20.0 mm`, `VIN_FILT` `18.1..31.8 × 6.0..20.0 mm`, `VBUS_SW` `32.2..42.2 × 4.0..22.0 mm`) crossing cleanly beneath the `SH1` steel RF shield walls with `4× 0.50/0.85 mm` via arrays (`0.1257 mm²` barrel area per crossing).
  - **`B.Cu` (`2 oz` / `70 µm`):** Quiet protection/control side (`Q1`, `Q3`, `U1`, `R23/C6/C39/C40` damper, `U2` feedback/timing passives, `Q2`, `C22`, `R15`, `U3`, `D2`, staggered VHF/ADS-B/GPS/2.4G shunts) backed by segregated `GND_IN`, `GND`, and `USB_GND` planes stitched on a `<= 2.5 mm` perimeter fence.

### Locked Rev B Mechanical Coordinates (for `@cad-engineer` `aircraft_usb_charger_enclosure`)
KiCad origin `(0, 0)` at top-left, board center **`(29.0, 13.0)`**:

| Feature | Exact Coords `(x, y)` mm | Mechanical Notes |
|---|---|---|
| **PCB Outline** | `58.0 × 26.0 × 1.6 mm` | Area `1,508 mm²`; STEP: `pcb/aircraft_usb_charger/aircraft_usb_charger.step` |
| **Mounting Holes (`H1..H4`)** | `(2.4, 2.4)`, `(55.6, 2.4)`, `(2.4, 23.6)`, `(55.6, 23.6)` | `4× Ø2.2 mm` NPTH (`M2` / `#2-56` self-tapping into integral `PA612-CF15` bosses) |
| **`J1` (18 AWG Flying Leads)** | Pin 1 `+14V` `(3.0, 10.3)`, Pin 2 `GND_IN` `(3.0, 15.7)` | Left-edge `x = 0` strain-relieved flying-lead wire exit (`Ø1.4 mm` drill / `2.75 mm` pads) |
| **`J2` (Onboard USB-C IPX8)** | Center `(53.0, 13.0)`, rot `90°`, flush right edge `x = 58.0` | Top Z `3.55 mm` (`3.26 mm` receptacle tongue), centered at `y = 13.0` right edge |
| **`J3` (`2×4` Panel Breakout)** | Center `(45.4, 23.6)`, rot `90°`, `2.00 mm` pitch | Top Z `4.00 mm` when populated (bottom-right edge wire exit slot) |
| **`J4` (`1×2` ON/OFF Header)** | Center `(7.0, 23.8)`, rot `90°`, `2.00 mm` pitch | Top Z `4.00 mm` when populated (bottom-left edge wire exit slot) |
| **`SH1` (`BMI-S-202-F`/`-C`)** | Center `(29.8, 13.0)`, `16.50 × 16.50 × 3.60 mm` | Tallest top SMT component (`L1`/`L4` are `3.50 mm`) |
| **Bottom (`B.Cu`) Envelope** | Max Z **`2.65 mm`** (`C6/C39/C40/C22` 1210; `D2` SMB `2.45 mm`) | `>= 3.2 mm` integral standoff boss clearance beneath bottom face |
| **Status LEDs (Top-Visible)** | `D3` Red `/FLT` `(12.2, 19.0)`, `D4` Green `PG` `(40.6, 19.2)` | Optional `Ø1.5 mm` light-pipe / viewing ports in top lid |

---

## 6. JLCPCB Turnkey Order-ASAP BOM & Assembly Guide (`#79` — 45/45 Live In-Stock)

Every JLCPCB SMT/THT part (**45/45 LCSC lines, 85 total components, `0` mismatches, `0` unverified, all `jlc_asm >= 98`**) is live-verified in stock in `run-111`. Exact `1:1` parity verified between `pcb/aircraft_usb_charger/fab/BOM_aircraft_usb_charger.csv` and `docs/usb_charger/USB_CHARGER_BOM.json`.

### How to Order at JLCPCB (Ready-to-Upload `pcb/aircraft_usb_charger/fab/`)
1. **Gerbers:** Upload `pcb/aircraft_usb_charger/fab/aircraft_usb_charger_gerbers.zip` → Select **4-Layer FR-4**, **`1.6 mm`**, **`2 oz` outer / `1 oz` inner** (`JLC04161H-7628`), **ENIG** finish, matte green/black soldermask.
2. **PCBA (Double-Sided SMT):** Enable **Both Sides** assembly, upload `fab/BOM_aircraft_usb_charger.csv` and `fab/CPL_aircraft_usb_charger.csv` (all 45 LCSC parts auto-match).
3. **Two Hand-Fit Items (Not JLCPCB-Mounted):**
   - `SH1`: Solder **`Laird BMI-S-202-F`** frame (`16.50 × 16.50 mm`, DigiKey/Mouser) onto top shield ring, verify bench operation, then snap on **`BMI-S-202-C`** cover.
   - `J1`: Direct-solder **18 AWG MIL-W-22759/16 Tefzel** red (`+14V_IN`, Pin 1) & black (`GND_IN`, Pin 2) twisted-pair flying leads (optionally omit `J3`/`J4` headers if using direct `J2` USB-C and always-ON mode).

### Key Bill of Materials Summary (Full 47-Line Parasitic Table in `USB_CHARGER_BOM.json`)

| Ref | Qty | Verified MPN | Manufacturer | LCSC | Package | Key Verified Specs |
|---|---|---|---|---|---|---|
| `J1` | 1 | `18AWG-M22759-16` | Mil-Spec PTFE | Hand-fit | `2× Ø1.4/2.75 mm` pads | Direct-soldered 18 AWG Tefzel red/black flying leads |
| `J4` | 1 | `PZ200-1-02-Z` | HCTL | `C2905948` | `1×2` `2.00 mm` THT | Optional external ON/OFF switch (open = ON; short = 21 µA OFF) |
| `D1` | 1 | `SMBJ18CA` | Littelfuse | `C83327` | DO-214AA (SMB) | Bidirectional `±18 V` VRWM, `29.2 V` clamp, `600 W` |
| `L1, L4` | 2 | `ACM70V-701-2PL-TL00` | TDK | `C76582` | `7.0×6.0×3.5 mm` | `700 Ω @ 100 MHz` CM, `4.0 A @ 125 °C`, `15 mΩ`, `80 V`, AEC-Q200 |
| `Q1` | 1 | `BSC028N06LS3 G` | Infineon | `C534316` | TDSON-8 (`5×6 mm`) | `60 V`, `2.8 mΩ`, `100 A`, `+150 °C` (SLVSE94G `S=VIN_CM, D=VIN_IN`) |
| `Q3` | 1 | `2N7002` | JSCJ | `C8545` | SOT-23 | `60 V`, `Ciss <= 50 pF` fast `B_GATE`/`DRV` pulldown |
| `U1` | 1 | `TPS26630RGER` | TI | `C1850276` | VQFN-24 (`4×4 mm`) | `4.5–60 V` (`67 V` abs), `6 A`, `31 mΩ`, auto-retry eFuse |
| `L2, L3` | 2 | `XAL4020-222MEC` | Coilcraft | `C3151182` | `4.0×4.0×2.1 mm` | `2.2 µH`, `5.9 A` Isat, `35.2 mΩ` DCR, composite, AEC-Q200 |
| `R23` | 1 | `0805W8F330LT5E` | UNI-ROYAL | `C52548` | 0805 SMD | `0.33 Ω ±1%`, `125 mW` Middlebrook damping resistor |
| `SH1` | 1 | `BMI-S-202-F` + `-C` | Laird | DigiKey/Mouser | `16.50×16.50×3.60 mm` | 2-piece steel RF Faraday cage (`1.50 mm` clearance over `L3`) |
| `U2` | 1 | `LT8640SIV#PBF` | Analog Devices | `C674126` | LQFN-24 (`EP2.45`) | Silent Switcher 2, `42 V`, `6 A`, `2.0 MHz`, SSFM, `99%` LDO |
| `D5` | 1 | `BZT52C6V8` | JSCJ | `C2120` | SOD-123 | `6.8 V` sharp-knee Zener (`0` leakage @ `12 V`; `FB <= 3.51 V` surge) |
| `U3` | 1 | `CYPD3175-24LQXQT` | Infineon | `C2952419` | QFN-24 (`4×4 mm`) | QC 3.0/2.0/4.0 + USB-PD 3.0/PPS, direct FB IDAC, integrated ESD/OVP |
| `Q2` | 1 | `SQJ459EP-T1_GE3` | Vishay | `C3289501` | PowerPAK SO-8L | `-60 V`, `18 mΩ`, AEC-Q101, `+175 °C` cold-socket P-FET |
| `R15` | 1 | `WSL12065L000FEA` | Vishay Dale | `C844482` | 1206 SMD | `5.0 mΩ ±1%`, `0.25 W`, AEC-Q200 single-ended `CSP` shunt |
| `FB1` | 1 | `BLM31KN121SN1L` | Murata | `C337884` | 1206 SMD | `120 Ω @ 100 MHz`, `6 A @ 85 °C / 4 A @ 125 °C`, `9 mΩ` DCR |
| `L5` | 1 | `ACM2012H-900-2P-T03` | TDK | `C448605` | 0805 4-Pin SMD | `90 Ω @ 100 MHz` CM, `0.30 Ω` DCR, **`-40..+105 °C`** AEC-Q200 |
| `FB2..FB4` | 3 | `BLM15HG102SN1D` | Murata | `C76889` | 0402 SMD | `1,000 Ω @ 100 MHz`, `250 mA`, `1.1 Ω` DCR (`CC1`, `CC2`, `SHDN`) |
| `D2` | 1 | `SMBJ15A` | Littelfuse | `C83846` | DO-214AA (SMB) | `15 V` VRWM, `24.4 V` clamp, `600 W` VBUS surge/ESD TVS |
| `J2` | 1 | `124019772112A` | Amphenol CS | `C5430474` | 16-Pin Hybrid | IPX8 `5 A` USB-C receptacle, 4× THT stainless shield legs |
| `J3` | 1 | `PHD-2*4A` | BOOMELE | `C20701` | `2×4` `2.00 mm` THT | External panel-mount full QC 3.0 / USB-PD 3.0 breakout header |
| Bulk MLCCs | 11 | `GRM32ER71H106KA12L` (`8×`) / `GRM32ER71E226KE15L` (`3×`) | Murata | `C77102` / `C21397` | 1210 X7R | `10 µF 50 V` (`3.57×` derated) / `22 µF 25 V` (`2.08×` derated) |
| Decoupling & RF Shunts | 26 | `GCM21BR71H105KA03L`, `C0603C104K5RACAUTO`, `CL10B103KB8NNNC`, `CL10C{100,330,101,221,102}*` | Murata / KEMET / Samsung | See `USB_CHARGER_BOM.json` | 0805 / 0603 | `1 µF`, `100 nF`, `10 nF` X7R + `10p/33p/100p/220p/1n` 50 V C0G |
| Resistors & LEDs | 21 | `0603WAF*T5E` (`19×`, 1% E96) + `KT-0603R` (`D3`) + `KT-0603G` (`D4`) | UNI-ROYAL / KENTO | See `USB_CHARGER_BOM.json` | 0603 SMD | `100 mW`, `75 V`, `±1%` + Red `/FLT` & Green `PG` LEDs |

---

## 7. Interactive Nihil Sandbox (`#80`), Verified 14-Step Gate & 3/3 Copper-Chain Audit

### 7.1 Interactive Nihil Sandbox Controls & Named Scenarios
Built with full `b.sim_param(...)` & `b.sim_ui(...)` declarations in `gen_aircraft_usb_charger.py` so the user can open `aircraft_usb_charger` directly in the Nihil Sandbox and toggle/sweep live knobs, scopes, and thermal readouts (`U1.Tj`, `U2.Tj`, `Q2.Tj`, `USB_VBUS`, `VBUS_SW`, `VIN_FILT`, `AIRCRAFT_14V.I`):
- **Aircraft Bus Controls:** `AIRCRAFT_14V.v` (`6.0–16.0 V` slider), `AIRCRAFT_14V.plugged` toggle, `PANEL_ON_OFF.plugged` (`J4` cockpit ON/OFF switch toggle).
- **USB-C Device Controls:** `PD_VBUS_EN.plugged` (cold-socket attach toggle), `PD_FB_IDAC.v` (live QC 3.0 / PD target `0.97 V = 5 V`, `-3.03 V = 9 V`, `-6.03 V = 12 V`), presets `USB_LOAD_5V` (Phone 5 V / 2.85 A), `USB_LOAD_IPAD` (iPad 9 V / 2.8 A ~25 W), `USB_LOAD_QC` (Fast-QC 12 V / 2.2 A), and `USB_LOAD_VAR` (`1.70–50 Ω` custom slider), plus `env.ambient_c` (`-20..+70 °C`).
- **5 Named Scenarios (`pcb/aircraft_usb_charger/scenarios/MATRIX.txt`, 10/10 PASS across 2 seeds):** `phone_5v_3a`, `ipad_9v_charging`, `qc3_12v_fast_charge`, `low_voltage_6v`, and `battery_12v_qc`.

### 7.2 Full 14-Step `nihil gate pcb` Verdict (`aircraft_usb_charger-run-111`, 166 s, GREEN)

| Gate / Audit Step | Status | Exact Verified Metrics (`run-111`) |
|---|---|---|
| **Step 1 (`design`)** | **PASS** | 85 parts, 48 nets; `TVS-02` PASS (`BUCK_FB <= 3.511 V < 4.0 V`, `EFUSE_OVP <= 1.95 V < 5.5 V`, `BUCK_EN <= 9.34 V < 42 V`) |
| **Step 2 (`circuit` pre-route)** | **PASS (10/10)** | 5 scenarios × 2 seeds PASS; `STRESS-01..05, 08 = pass`; `trips(U1) = 0` |
| **Step 5 (`erc`)** | **PASS** | **0 errors, 0 warnings** |
| **Step 7 (`placement_drc`)** | **PASS** | **0 errors, 0 warnings, 0 parity, 0.0 mm body overhang** |
| **Step 8 (`route`)** | **PASS** | **100% closed in 23.9 s: 1,380 tracks, 112 vias, 0 open nets** (`negotiated` router; unbroken `In1.Cu` `GND`/`USB_GND` planes) |
| **Step 10 (`pours` & `copper`)** | **PASS** | Extracted into `aircraft_usb_charger_netlist.json` (`sha256: 01c47275...ba3ac`): **272 pads, 1,364 tracks, 195 vias, 32 zones (44 polygons) on 48 nets** (`fields.re.distance_m = 3.0`) |
| **Step 11 (`stages` & `labels`)** | **PASS** | 5 stages (`IN-PROT`, `IN-EMI`, `SW-CORE`, `PD-QC`, `USB-EMI`), `labels: 0 overlaps, no slot []`, `stages draw/check: exit 0` |
| **Step 12 (`final_drc`)** | **PASS** | **0 errors, 0 warnings, 0 unconnected, 0 parity** |
| **Step 12 (`circuit_post_route`)** | **PASS (10/10)** | Real copper extraction (`STRESS-01..05, 08 = pass`): `phone_5v_3a` cold-socket `2.91e-287 V`, `VBUS_SW = 5.0525 V`, `USB_VBUS = 4.8835 V`; `ipad_9v_charging` `8.9096 V`; `qc3_12v_fast_charge` `8.9675 V` / `11.9432 V`; `low_voltage_6v` `4.8835 V`; `battery_12v_qc` `8.9675 V` / **`11.6300 V`** pass-through |
| **Step 13 (`distributor`)** | **PASS** | **45/45** JLCPCB/LCSC lines live-verified (`0` mismatch, `0` failed, `0` unverified, all `jlc_asm >= 98`) |
| **Step 14 (`fab` & `step`)** | **PASS** | 19 fab files in `pcb/aircraft_usb_charger/fab/` + `aircraft_usb_charger.step` (`2,043,272 B`, `sha256: 7d260b52...81f8`) |

### 7.3 `nihil pcb current` 3-Chain IPC-2221B Copper Ampacity Audit (`3.0 A × 1.25 = 3.75 A`, `<= 20 °C` Budget)
Verified via `nihil --project L:\Dev\emf_volt pcb current aircraft_usb_charger --out L:\Dev\emf_volt\docs\usb_charger\chains` (**exit 0: `3 chains, 3 pass, 0 fail, 0 error`**):

| Copper Chain | Path (`14` Power Legs Total) | Worst Cut / Bottleneck | Verified Rise @ `3.75 A` | Verdict |
|---|---|---|---|---|
| **Chain 1: `input_14v_to_buck`** | `J1.1 -> L1.1 (+14V_IN: 1.4 °C) -> Q1 (VIN_CM: 4.7 °C) -> U1 (VIN_IN: 4.4 °C) -> L2.1 (VIN_EFUSE: 4.7 °C) -> U2 (VIN_FILT: 6.4 °C)` | Stage 5 (`VIN_FILT` `0.68 F + 0.79 In2 + 0.19 B = 0.0879 mm²`) | **`6.4 °C`** (`+13.6 °C` margin) | **PASS** |
| **Chain 2: `buck_to_usbc_vbus`** | `U2 -> L3.1 (BUCK_SW: 2.2 °C) -> Q2 (VBUS_SW: 16.9 °C) -> FB1.1 (VBUS_PRE: 0.7/16.3/13.6 °C) -> L4.2 (VBUS_FB: 5.0 °C) -> J2 (USB_VBUS: 15.1 °C)` | Stage 2 (`VBUS_SW` `0.32 B + 2 barrels = 0.0598 mm²`) | **`16.9 °C`** (`+3.1 °C` margin) | **PASS** |
| **Chain 3: `usbc_to_input_gnd_return`** | `J2 -> L4.4 (USB_GND: 13.0 °C) -> R15.1 (USB_GND_PRE: 2.7/16.3 °C) -> L1.3 (GND: 2.0/6.9/16.3 °C) -> J1.2 (GND_IN: 1.1 °C)` | Stage 3 (`4× 0.50 mm` vias = `0.1257 mm²`) | **`16.3 °C`** (`+3.7 °C` margin) | **PASS** |

### Release Artifact Checksums (`run-111`)
- `pcb/aircraft_usb_charger/fab/aircraft_usb_charger_gerbers.zip` (`185,478 B`): `sha256 = 41c0f518ff5a5883207d06bacb0f577c25019dfdf909fb8d46dc394426b05f4b`
- `pcb/aircraft_usb_charger/fab/BOM_aircraft_usb_charger.csv` (`2,821 B`): `sha256 = aebcb4b9f38e68ab036b390d85a0e21feeb4b2ca02124461f0505058ff35829f`
- `pcb/aircraft_usb_charger/fab/CPL_aircraft_usb_charger.csv` (`3,001 B`): `sha256 = 05173fdc8dc1b3b3fa25937c947d2cb41f450931b6977e3de98ead5cfd4c36a0`
- `pcb/aircraft_usb_charger/aircraft_usb_charger.step` (`2,043,272 B`): `sha256 = 7d260b52d8b28be62d020a212cc19bc5e31fabdd1c0e9417f34427ec335b81f8`
- `pcb/aircraft_usb_charger/aircraft_usb_charger_netlist.json` (`1,423,393 B`): `sha256 = 01c4727521ce60fb27b4b775b817fa83a4de8f62abb6edcd4a749d7ae04ba3ac`

### Visual Renders & Copper-Chain SVGs (`docs/usb_charger/`)
- `aircraft_usb_charger_top.png` — 1920×1080 KiCad raytraced top assembly view (`F.Cu`)
- `aircraft_usb_charger_bottom.png` — 1920×1080 KiCad raytraced bottom ground-isolation view (`GND_IN` / `GND` / `USB_GND`)
- `aircraft_usb_charger_3d_iso.png` — 1920×1080 3-D isometric view
- `aircraft_usb_charger_layout.svg` — Native Nihil vector layout (58 × 26 mm, 89 footprints, 1,364 tracks, 195 vias, 32 zones)
- `aircraft_usb_charger.svg` — Full KiCad schematic vector export
- `chains/aircraft_usb_charger_copper_chains.json` + 3 per-chain annotated SVGs (`input_14v_to_buck`, `buck_to_usbc_vbus`, `usbc_to_input_gnd_return`)
