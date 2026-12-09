# Companion Avionics Ultra-Low-EMI Quick Charge 3.0 / USB-PD 3.0 Charger (`aircraft_usb_charger`, Rev B.4)

**Document Status:** Rev B.4 — Universal **`6 V – 33 V` (14 V & 28 V Aircraft)** Tier 1 Zero-Compromise Production Design Specification (Priority #3, aligned with D-009, `REQUIREMENTS.md`, `pcb/DESIGN_STANDARDS.md`, `#150` universal 14V/28V upgrade, `#249` JLCPCB-neutral silkscreen `"AC USB-C REV B"`, `#272`/`#284` JLCPCB-native SMT `J2` `TYPE-C-31-M-12` `C165948` `+0.45 mm` proud + 8× `1.0 mm` `+`/`-` polarity markers on `D2..D5`, `#295`/`#302` `U2` TI `LM61460AANRJRR` `C2864505` + `U1` TOKMAS `TPS26630RGER` `C52940996` w/ Basic `R1 = 8.2 kΩ` `C25981`, and `#309` Tier 1 zero-compromise drop-ins slashing 10-board JLCPCB SMT BOM to **`$10.79/bd` (`−75.6%`)** with `100%` local stock `>= 289` pcs and **zero** copper/enclosure changes!)  
**Target Board:** `L:\Dev\emf_volt\pcb\aircraft_usb_charger\` — **Thumb-drive-sized `58.0 × 26.0 × 1.6 mm` (`1,508 mm²`)**, 4-layer `[2, 1, 1, 2]` oz ENIG FR-4, double-sided SMT, max top SMT height **`3.60 mm`** (`SH1` shield can; `J2` `TYPE-C-31-M-12` is **`3.26 mm`**; optional `J3` `PHD-2*4A` is **`6.60 mm`** unmated / **`11.40 mm`** mated; `J4` is `4.00 mm` unmated), max bottom height **`2.65 mm`**  
**Primary Power Source:** **Universal `6.0 V – 33.0 V` DC** — accepts BOTH the primary 2:1 `LTC7820` converter's ultra-quiet `12–14 V` rail (lowest VHF EMI) **AND** direct `28 V` aircraft buses (`28.8 V` alternator / `32.2 V` DO-160G abnormal, `34.61 V` eFuse OVP), while staying rock-solid down to `5.24–6.0 V` engine cranking!  
**Verification Verdict:** **`aircraft_usb_charger-run-208` 14/14 GREEN** (`0/0` ERC, `0/0/0/0` final DRC at **`>= 0.18 mm`** 2 oz outer copper rules, `polarity 4 agree / 0 signs over via`, **`12/12` pre- & post-route scenarios PASS** incl. direct `28 V -> 9/12 V -> 32.2 V`, **`50/50` JLCPCB/LCSC live in-stock verified** (`>= 289` pcs local stock across ALL 50 SKUs!), **`3/3` `nihil pcb current` copper chains PASS** `<= 16.8 °C` @ `3.75 A`, **`0`** flagged compliance keywords across silkscreen/BOM/CPL)

---

## 1. Executive Architecture & Modern Aviation RF Immunity Philosophy

Conventional automotive USB chargers ruin experimental aircraft VHF COM (**118–137 MHz**), VOR/ILS (**108–118 MHz**), ILS Glideslope (**329–335 MHz**), ADS-B (**978 / 1090 MHz**), GPS (**L5 1176.45 / L2 1227.60 / L1 1575.42 MHz**), and Bluetooth/Wi-Fi (**2.4 / 5 GHz**) avionics for one dominant physical reason: **common-mode (CM) RF current launched onto the 1 m USB charging cable.** A 1 m USB cable acts as a resonant quarter-wave monopole near 75 MHz, a half-wave dipole directly across 118–137 MHz, and a multi-wavelength traveling-wave radiator across UHF/L-band. Against **RTCA DO-160G Section 21 Category M** ($E_{\max} = 34\text{ dB}\mu\text{V/m} = 50.1\ \mu\text{V/m}$ at $r = 1\text{ m}$), the maximum allowable common-mode current on a resonant cable is:

$$I_{\text{CM,max}} \approx \frac{E_{\max} \cdot r}{60\ \Omega} \approx \frac{50.1\ \mu\text{V/m} \cdot 1\text{ m}}{60\ \Omega} \approx 0.835\ \mu\text{A} \quad (-1.6\text{ dB}\mu\text{A})$$

Less than **1 µA** of VHF CM current on a wingtip camera or cockpit EFB USB cable fails DO-160G Category M. Rev B packs **five defense-in-depth EMI layers** into a **`58.0 × 26.0 mm`** thumb-drive envelope tailored for wing camera bays, overhead cockpit camera installs, and flush panel-mount replacements:

1. **Upstream 2:1 Voltage Halving (`28 V → 14 V` via `LTC7820`):** Running from the primary >98%-efficient 14 V rail instead of raw 28 V immediately cuts buck switch-node $dv/dt$ voltage swing in half (**−6.02 dB intrinsic CM & DM harmonic reduction**), boosts 5 V buck efficiency to **~94–95%**, and doubles minimum on-time margin at 1.858 MHz ($t_{\text{ON}} = 192\text{ ns} \gg 70\text{ ns}$ max at 14 V → 5 V; `81.6 ns > 70 ns` max even at 33 V direct!).
2. **TI HotRod™ Low-EMI Synchronous Buck Core (`LM61460AANRJRR`, `C2864505`, `$1.58`) at 1.858 MHz (`SW-CORE`):** Flip-chip-on-leadframe (`VQFN-HR-14` `RJR0014A`, `4.00 × 3.50 × 0.90 mm`) with symmetrical split `VIN1/PGND1` & `VIN2/PGND2` input loops (`C10/C11` north, `C12/C13` south) eliminates bondwire inductance and cancels near-field magnetic loops (CISPR 25 Class 5 architecture, `TJ_max = 150 °C`, `RthJA = 25 °C/W`). Fixed **`1.858 MHz`** switching (`R8 = 6.8 kΩ`, TI `SNVSBD5D` Eq. 2) sits cleanly above the AM band (`> 1.71 MHz`), satisfies Eq. 7 (`t_ON = 81.6 ns > 70 ns` max at `33 V → 5 V`) and Eq. 10 (`L_min = 2.07 µH <= 2.2 µH` `L3` at `12 V`), and places VHF COM (`118–137 MHz`) at the **63rd–74th harmonic**. Dedicated **`RBOOT = 100 Ω`** (`R24`, `SNVSBD5D` Sec `9.2.2.7` & `#296`) slows SW rise to **`2.7 ns`** (zero overshoot, `-6..10 dB` VHF/GPS harmonic suppression). Pin-for-pin drop-in compatible with AEC-Q100 FPWM + Dual-Random Spread Spectrum **`LM61460AFSQRJRRQ1` (`C2876600`, `$2.64`)** on the exact same footprint & passives!
3. **Low-Profile Board-Soldered 5-Sided Steel RF Shield Can (`Laird BMI-S-202-F` + `BMI-S-202-C`):** Encloses `U2` (`LM61460AANRJRR`), molded composite zero-air-gap alloy inductor `L3` (`cjiang FEXU0420S2R2MBS`, `2.0 mm` tall → **`1.60 mm` air clearance** beneath the `3.60 mm` lid to prevent eddy currents, `23 mΩ` DCR, `8 A` Irms/Isat), and all hot-loop capacitors (`C10..C14`, `C17`, `C18`) inside a **`16.50 × 16.50 × 3.60 mm`** tin-plated steel Faraday cage stitched with a **`<= 2.5 mm` pitch GND via fence** ($\lambda/20$ up to **5.85 GHz**, suppressing cavity radiation through Wi-Fi 5 GHz).
4. **Zero-Sneak-Path 2.0 mm Moat Multi-Band Output Quarantine Wall (`USB-EMI`):** Every conductor exiting to the USB port crosses an explicit RF impedance barrier across a clean **2.0 mm plane moat** (`In1.Cu` & `B.Cu` main `GND` stops at `x = 43.8 mm`; quiet `USB_GND` shield island starts at `x = 45.6 mm`):
   - **`VBUS` + `USB_GND`:** `Chilisin BBUP00321611121Y00` (`FB1`, `120 Ω @ 100 MHz`, `6 A`, `12 mΩ` DCR, `-55..+125 °C`) + `TDK ACM70V-701-2PL-TL00` (`L4`, `700 Ω @ 100 MHz` CM, `4 A @ 125 °C`, AEC-Q200) + **6-decade staggered RF shunt bank** (`C42 10 pF` SRF ~2.3 GHz for GPS L1 & 2.4 GHz BT/Wi-Fi + `C32 33 pF` SRF ~1.2 GHz for ADS-B 978/1090 & GPS L5/L2 + `C33 100 pF` for ILS GS + `C34 1 nF` for VOR/VHF COM + `C35 10 nF` for HF/Marker + `C36 Samsung 10 µF 50 V X7R` port damper) shunting directly to the quiet `USB_GND` plane.
   - **`D+` / `D-` (QC 2.0/3.0 & BC1.2):** `TDK ACM2012H-900-2P-T03` (`L5`, AEC-Q200, **`-40..+105 °C`** → `+35 °C` DER-01 margin at `70 °C` ambient, `90 Ω @ 100 MHz` CM, `0.30 Ω` max DCR — zero attenuation on 0.6 V / 3.3 V QC negotiation).
   - **`CC1` / `CC2` (USB-PD 3.0 BMC):** `2× Murata BLM15HG102SN1D` (`FB2/FB3`, `1,000 Ω @ 100 MHz`, `1.1 Ω` DCR) + `2× 220 pF C0G` (`C30/C31`) directly to `USB_GND` (centered inside USB-PD 3.0 `200–600 pF` spec alongside `CYPD3175`'s internal CC capacitance).
   - **Integrated ESD & 22 V VBUS-Short Protection:** `CYPD3175` natively integrates ±8 kV contact / ±15 kV air IEC 61000-4-2 ESD and 22 V short-to-VBUS OVP on `CC1/CC2/DP0/DM0`, eliminating an external `TPD6S300A` (and eliminating any 3.3 V `VPWR` sneak path across the moat!).
   - **Dual-Option Single-Port Output:** Onboard JLCPCB-native SMT `5 A / 20 V` 16-pin shielded USB-C receptacle **`J2`** (**Korean Hroparts Elec `TYPE-C-31-M-12`, LCSC `C165948`**, `leastPatch=2`, `219k` JLCPCB stock, 4× THT shield slots, front mating lip **`+0.45 mm` proud** of `58.00 mm` FR-4 edge at `X = 58.45 mm` for full `6.28 mm` USB-C click-latch per `#284`!) **plus** compact `2×4` `2.00 mm` external panel-mount breakout header **`J3`** (`BOOMELE PHD-2*4A`) carrying full **QC 3.0 + USB-PD 3.0 + PPS** (`2× VBUS`, `2× USB_GND/SHIELD`, `D+`, `D-`, `CC1`, `CC2`; use **either `J2` OR `J3`** per installation — silkscreened `USE J2 OR J3` on bottom face).
5. **Universal `6–33 V` Bidirectional Input Isolation, Auto-Retry Protection & Optional Panel ON/OFF (`IN-PROT` + `IN-EMI`, `#150`):** Direct-soldered 18 AWG Tefzel flying-lead pads (`J1`, `#96`) → bidirectional `SMBJ33CA` (`D1`, `C78420`, `33 V` VRWM / `53.3 V` clamp) → input `TDK ACM70V-701-2PL-TL00` (`L1`, `80 V`) → exact **TI SLVSE94G Fig. 9-11** reverse-polarity `100 V` N-FET `Q1` (`FH3210GS`, `C5453915`, `4.5 mΩ`, `1.88×` DER-01 above `53.3 V` clamp, `Source = VIN_CM`, `Drain = VIN_IN`) + `Q3` (`2N7002`) → `TPS26630RGER(TOKMAS)` (`U1`, `C52940996`, `R1 = 8.2 kΩ` Basic `C25981` -> **`I_OL ≈ 4.45 A`** auto-retry eFuse safely inside TOKMAS `6.2–75 kΩ` spec, `5.24 V` UVLO, **`34.61 V` OVP** via `R2=220k / R3=56k / R4=10k` clamping `< 36 V` well below `LM61460` `42 V` abs max, `R7=24.9k` on `VIN_IN` keeping `D3` live during faults at `<= 38.6 mW @ 33 V`, optional `J4` ON/OFF switch filtered by `FB4 + C38`) → `cjiang FEXU0420S2R2MBS` (`L2`, `2.2 µH`, `23 mΩ`, `8 A`) damped by an **all-`100 V` ceramic Middlebrook damper** (`R23 = 0.33 Ω` + `3× 4.7 µF 100 V 1210 X7R` `C49451356`, `2.50 mm` tall, `3.03×` DER-01 @ `33 V`) + `100 V` staggered `10 pF / 100 pF / 1 nF` C0G RF shunts.

---

## 2. Silicon/Datasheet & Fabrication Audit Closures (`@verifier` `#52` 6/6 + `#120` 3/3 Closed)

Every silicon/datasheet finding from Rev A (`#52`) and all three Rev B physical/schematic audit defects (`#120`) are closed in Rev B.1:

| # | Audit Finding | Rev B / B.1 Root-Cause Fix |
|---|---|---|
| **1** | Reverse-polarity N-FET orientation & `DRV` pulldown (`TI SLVSE94G Fig. 9-11`, `#52`) | `Q1` (`BSC028N06LS3 G`) wired `Source (1..3) = VIN_CM (IN_SYS)`, `Drain (5) = VIN_IN (U1.IN)`, `Gate (4) = EFUSE_BGATE` — body diode blocks reverse battery (`-60 V`) and reverse current (`0.17 µs`); added `Q3` (`2N7002` SOT-23, `Ciss <= 50 pF`, `G = EFUSE_DRV`, `S = VIN_CM`, `D = EFUSE_BGATE`) for fast gate discharge. |
| **2** | Exact `CYPD3175-24LQXQT` 24-QFN pinout (`Infineon 002-16951 Table 2`, `#52`) | Every pin verified 1:1 against `002-16951 Table 2`: `3 = VBUS_P_CTRL`, `4 = VBUS_C_CTRL` (NC), `5 = VDDD` (stability caps `C23/C24` ONLY — **0 µA external load**!), `6 = VBUS_IN`, `9 = DM0`, `11 = DP0`, `14 = CC1`, `15 = CC2`, `16 = VBUS_MON`, `17 = VBUS_OUT_DISCH`, `18 = VBUS_IN_DISCH`, `19 = CSP` (single-ended `5 mΩ` shunt `R15` via `R16/C26`), `20 = FB`, `21 = GND`, `22 = VSYS` (GND), `23 = XRES` (GND), `24 = VCCD`, `25 = EPAD (GND)`. |
| **3** | External `TPD6S300A` removed (`#52`) | Dropped `U4`; `CYPD3175` integrates ±8/15 kV IEC 61000-4-2 ESD and 22 V VBUS-short OVP directly on `CC1/CC2/DP0/DM0`, keeping `VDDD` 100% unloaded for internal LDO stability. |
| **4** | `D+/D-` CM choke thermal derating (`DER-01` @ `70 °C`, `#52`) | Upgraded `L5` to **`TDK ACM2012H-900-2P-T03`** (AEC-Q200, **`-40..+105 °C`** → `+35 °C` margin, `0.30 Ω` max DCR, `90 Ω @ 100 MHz`, LCSC `C448605`). |
| **5** | `D5` Zener knee leakage on `FB_MID` at 12 V output (`#52`) | Upgraded `D5` to sharp-knee **`BZT52C6V8`** (`6.8 V`, `<= 7.2 V` clamp @ `115 µA`, LCSC `C2120`) and rescaled split top leg to **`R12 = 150 kΩ` + `R20 = 49.9 kΩ` = `199.9 kΩ`** (`19.99 mV/step`, `V_default = 5.052 V`): normal `12 V` puts `V(FB_MID) = 3.55 V << 6.8 V` (**zero Zener leakage**), while a `24.4 V` `SMBJ15A` surge clamps `BUCK_FB <= 7.2 × 47.5 / 97.4 = 3.511 V < 4.0 V` abs max! |
| **6** | `LT8640SIV#PBF` exact `LQFN-24` land pattern (`#52`) | Switched `U2` footprint to **`Package_DFN_QFN:VQFN-24-1EP_4x4mm_P0.5mm_EP2.45x2.45mm`** matching ADI `JV24` `2.45 × 2.45 mm` exposed pad. |
| **7** | **JLCPCB `2 oz` outer copper min width/spacing (`0.165 mm` / `6.5 mil`, `#120` Defect #1)** | Raised all KiCad netclasses, `F.Cu`/`B.Cu` zone clearances, and minimum outer traces to **`>= 0.18 mm` (`7.1 mil`)** with a `0.20 mm` router clearance guardband; verified **`0` outer tracks `< 0.18 mm`** and **`0` DRC clearance errors** at `0.18 mm`! |
| **8** | **Input RF moat bypass by `VIN_IN_In2.Cu` under `L1`/`J1`/`GND_IN` (`#120` Defect #2)** | Deleted `VIN_IN_In2.Cu` (`0 mm²` on `In2.Cu`!) and rotated `U1` to `(10.8, 13.0, 270°, B.Cu)` so `Q1.5 -> U1.1,2` runs as a direct `2 oz` `B.Cu` bar strictly **`X >= 8.20 mm`**; moved `Q3` to `(15.8, 12.1)` and `R2` to `(9.4, 19.2)` so **ZERO post-`L1` pours or components exist west of `X = 8.0 mm`**; bridged `VIN_EFUSE` on `In2.Cu` strictly `X >= 8.20 mm` via twin `4× 0.50 mm` via arrays! |
| **9** | **Dead Red `/FLT` LED `D3` during eFuse shutdown (`#120` Defect #3) + `J3` height** | Rewired `R7` (`24.9 kΩ`, `38.6 mW` @ `33 V <= 50%` DER-01) from `VIN_EFUSE` → **`VIN_IN`** (reverse-polarity protected behind `Q1`, stays energized when `U1` opens `VIN_EFUSE` on OVP/OC/thermal fault so `D3` lights cleanly across `6–33 V`!). Updated `J3` (`PHD-2*4A`) height to exact datasheet **`6.60 mm`** unmated / **`11.40 mm`** mated. |
| **10** | **Universal `6 V – 33 V` (14 V & 28 V Aircraft) Input Upgrade (`#150`)** | Drop-in same-footprint upgrades (zero PCB/enclosure change!): `D1` → **`SMBJ33CA`** (`C78420`, `53.3 V` clamp), `Q1` → **`BSC040N10NS5`** (`C534334`, `100 V` = `1.88×` clamp), `R2/R3/R4 = 220k/56k/10k` (`5.20 V` UVLO / **`34.32 V` OVP** `< 42 V` `LT8640S`), all 15 input-side MLCCs + `C15` upgraded to live-verified **`100 V`** (`>= 3.03×` DER-01 @ `33 V`), `6–33 V` Sandbox slider, and new **`aircraft_28v_direct.cscn`** scenario (`28 V -> 9/12 V -> 32.2 V` abnormal). |
| **11** | **JLCPCB-Native SMT `J2` USB-C (`+0.45 mm` Proud) + External `D2..D5` Polarity Silkscreen (`#272` / `#284`)** | Swapped `J2` from `124019772112A` (`C5430474`, `leastPatch=0`) → **Korean Hroparts Elec `TYPE-C-31-M-12` (`LCSC C165948`, `219k` JLCPCB-native SMT stock, `leastPatch=2`, `5 A / 20 V`, 16-pin, `3.26 mm` H)** placed at **`(54.80, 13.0, rot=90°)`** (`+0.45 mm` proud front face `X = 58.45 mm` for full `6.28 mm` USB-C plug click-latch per `#284`, `0.945 mm < 1.50 mm` overhang, `0.35 mm` inside Enclosure #3 `58.80 mm` cavity!); shifted `B.Cu` `C35/C30/C31` to `X=54.6` clear of `J2` NPTH pegs (`X=52.20`); centered 4× `0.50 mm` `USB_GND` vias at `X=53.90` between `J2.SH` slots; added 8× crisp `1.0 mm` external `+` (Anode) / `-` (Cathode) silkscreen markers outside `D2, D3, D4, D5` (`D1` `SMBJ33CA` is bidirectional); shifted `Q1` `-0.5 mm` (`Y=4.9`) & `C3` `-0.6 mm` (`Y=8.7`) + protected `VIN_EFUSE`/`USB_VBUS`/`USB_GND` keepout corridors (`<= 16.5 °C` @ `3.75 A`). |
| **12** | **Rev B.3 Cost-Down: `U2` TI `LM61460AANRJRR` (`C2864505`) + `U1` TOKMAS `TPS26630RGER` (`C52940996`) + `R1 = 8.2 kΩ` (`#295`/`#296`/`#302`)** | Replaced `$21.09` `LT8640SIV#PBF` (`C674126`) with **TI `LM61460AANRJRR` (`C2864505`, `$1.58`, stock `1,682`, pin-compat w/ AEC-Q100 FPWM+SSFM `LM61460AFSQRJRRQ1` `C2876600` `$2.64`)** on an exact micron-verified TI `SNVSBD5D` (`4223976/H` pp. 55–56) 14-pin `VQFN-HR-14` (`RJR0014A`, `4.00 × 3.50 × 0.90 mm`) footprint + 3D STEP/WRL/JSON in `pcb/aircraft_usb_charger/3d/`; swapped `U1` LCSC `C1850276` (`$11.89`) → **`C52940996`** (`TPS26630RGER(TOKMAS)`, `$0.97`, stock `2,724`, exact same `VQFN-24` footprint) saving **`~$30.43/bd` (`~$304` on 10 boards)**; updated `R1` `4.02 kΩ` (`C23040` Extended) → **JLCPCB Basic `8.2 kΩ` (`C25981`)** per `@verifier` `#302` (`TOKMAS` `GAIN_ILIM = 27.9 µA/A`, `R_ILIM = 5–100 kΩ` rec / `6.2–75 kΩ` char -> **`I_OL ≈ 4.45 A` typ / `4.00–4.90 A`**, avoiding `< 5 kΩ` `MODE=GND` `ILIM` short-circuit lockout and saving `$3` extended fee!). Wired `BIAS (Pin 1) -> GND` (Table 6-1, `VOUT <= 12.6 V`, `BIAS` abs max `16 V`), `R8 = 6.8 kΩ` (`C23212`, `1.858 MHz`), `R24 = 100 Ω` (`C22775`, `RBOOT`, `2.7 ns` rise per Sec `9.2.2.7` & `#296`, replacing `C16`), `R11 = 100 kΩ` (`PGOOD -> VCC`), `R13 = 49.9 kΩ` (`V_OUT(def) = 5.006 V`). Zero enclosure/connector/silkscreen changes! |
| **13** | **Rev B.4 Tier 1 Zero-Compromise BOM Cost-Down (`#309`, `$10.79/bd` 10-bd JLC SMT BOM, 100% Frozen Copper!)** | Applied all 5 zero-compromise Category A drop-ins from `docs/architecture/BOM_COST_OPTIMIZATION_AUDIT.md` (`021af59`) on **100% frozen copper** (zero copper/enclosure changes; ALL 50 LCSC SKUs verified `>= 289` pcs live local stock!): `L2/L3` → **`cjiang FEXU0420S2R2MBS` (`C54777963`, `stk=2,743`, `23 mΩ` = `-35%` DCR, `8 A` Irms/Isat, `2.0 mm` H → `+43 mV` better `12 V` battery pass-through!)**, `7× 4.7 µF 100 V` → **`CCTC TCC1210X7R475K101MT` (`C49451356`, `stk=4,714`, true `X7R`)**, `C36 10 µF 50 V` → **`Samsung CL32B106KBJNNNE` (`C138687`, `stk=49,185`, `X7R`)**, `Q1` → **`XIN FEI HONG FH3210GS` (`C5453915`, `stk=4,805`, `100 V, 4.5 mΩ, 78 A, V_th=2.0 V`)**, `FB1` → **`Chilisin BBUP00321611121Y00` (`C6751041`, `stk=409`, `120 Ω @ 100 MHz, 6 A, 12 mΩ`)**. Set `polarity_signs=False` on `bp.Board` so our 8 crisp `1.0 mm` `+`/`-` silkscreen marks on `D2..D5` stay single with `0` signs over vias! |

---

## 3. Electrical Specification, Voltage Headroom & Operating Corners

| Parameter | Specification | Verified Basis |
|---|---|---|
| **Nominal Input Rail (`+14V_IN`)** | **Universal `14 V` (`11.73–14.13 V`) OR direct `28 V` (`24.0–28.8 V`)** | Runs off `aircraft_28v_14v_sc` (lowest EMI) OR directly off 28 V wing/cockpit bus (`#150`) |
| **Operating Input Window** | **`5.24 V – 33.0 V` DC** continuous (survives `32.2 V` DO-160G abnormal!) | `U1` UVLO = **`5.24 V`**, OVP = **`34.61 V`** (`< 42 V` `LM61460`); `D1 SMBJ33CA` clamps <= **`53.3 V`** |
| **Supported Charging Protocols** | **QC 3.0 (3.6–12.0 V, 200 mV steps)**, **QC 2.0 (5/9/12 V)**, **QC 4.0**, **USB-PD 3.0 + PPS (3.3–11.0 V, 20 mV steps; 5/9/12 V PDOs)**, **BC 1.2 DCP**, **Apple 2.4 A**, **Samsung AFC** | `Infineon CYPD3175-24LQXQT` direct IDAC feedback to `LM61460` (`19.99 mV/step`) |
| **Output Power Profiles** | **5 V / 3.0 A (15 W)**, **9 V / 3.0 A (27 W)**, **12 V / 2.25 A (27 W)** | Continuous at `+70 °C` avionics / wing bay ambient (`LM61460` `TJ_max = 150 °C`) |
| **Default Power-Up Voltage** | **5.006 V** (zero IDAC; `R12=150k + R20=49.9k = 199.9k`, `R13=49.9k`, `V_FB = 1.000 V`) | Post-route `VBUS_SW = 5.0067 V`; trimmed ±20 mV by `CYPD3175` ADC |
| **Input Overcurrent & Reverse Pol.** | **~4.45 A Auto-Retry eFuse** (`R1 = 8.2 kΩ` Basic `C25981`, `4.00–4.90 A` TOKMAS spec), **−60 V** reverse-pol, **0.17 µs** reverse-current block | `TPS26630RGER(TOKMAS)` (`C52940996`) + **`100 V` `FH3210GS`** (`Q1`, `C5453915`) + `2N7002` (`Q3`) |
| **External ON/OFF Control (`J4`)** | Open = **Default ON** (`U1.12` internal `1.2 MΩ` pull-up); shorted to GND = **`21 µA` shutdown** | Isolated by `FB4 (1 kΩ @ 100 MHz)` + `C38 (10 nF)` |
| **Total PCB Copper Drop** | **`<= 16.8 °C` rise @ `3.75 A`** across all 14 power legs | Verified by **3/3 `nihil pcb current` PASS (`<= 16.8 °C` @ `3.75 A`)** |
| **Total Series DC Path Resistance** | **~199 mΩ** @ 25 °C / **~235 mΩ** hot @ 85 °C (`−21 mΩ` lower DCR from `2× FEXU0420S2R2MBS`!) | 12 V battery (`11.73 V`) post-route pass-through = **`11.5290 V`** (`+43 mV` better headroom, inside `11.40–12.60 V` ±5%!) |

### Operating Corner Matrix (Verified in `run-208` Native Post-Route Simulation — 12/12 PASS)

| Aircraft Bus Condition | `+14V_IN` Rail | 5 V / 2.85–3 A | 9 V / 2.8–3 A | 12 V / 2.2 A | `U1` Trips |
|---|---|---|---|---|---|
| **Direct 28 V Bus + 32.2 V Abnormal** | **28.0 → 32.2 V** | **`4.8184 V`** (regulated) | **`8.9395 V`** (regulated) | **`11.9112 V`** (regulated, `32.2 V` ride-through!) | `0` |
| **Post-LTC7820 Alternator (`28.0 V`)** | **14.00 V** | **`4.8184 V`** (`VBUS_SW 5.0067 V`) | **`8.8735 V`** (~25 W iPad) / **`8.9395 V`** | **`11.9112 V`** (regulated) | `0` |
| **Loaded 24 V Battery (`24.0 V`)** | **11.73 V** | **`4.8184 V`** (regulated) | **`8.9395 V`** (regulated) | **`11.5290 V`** (LDO pass-through, `+43 mV` improved!) | `0` |
| **Engine Cranking / Low Bus (`12.0 V`)** | **6.00 V** | **`4.8184 V`** (full 2.85 A!) | Falls back cleanly to 5 V / PPS | N/A (negotiates 5 V / PPS) | `0` |
| **Cold-Socket (No Sink Attached)** | **14.0 / 28.0 V** | **`2.83 × 10⁻²⁸⁷ V`** (`Q2` OFF) | `0 V` (`Q2` OFF) | `0 V` (`Q2` OFF) | `0` |

---

## 4. Middlebrook Stability & Modern 10-Band Aviation RF Verification

### 4.1 All-`100 V` Solid-Ceramic Input DM Filter & Middlebrook Proof (`IN-EMI`, EMC-06)
Every input-side MLCC is **`100 V`** rated (`3.03×` DER-01 @ `33 V`, `1.88×` TVS-02 @ `53.3 V`, `2.50 mm` max height on `B.Cu`, zero wet electrolyte):
- **Filter:** `L2 = 2.2 µH` (`FEXU0420S2R2MBS`, `23 mΩ` DCR, `8 A`), post-`L2` MLCC bank `C7/C10/C12` (`3× 4.7 µF 100 V 1210 X7R`, `C49451356`), parallel RC damping branch **`R23 = 0.33 Ω` (0805 1%) + `C6/C39/C40` (`3× 4.7 µF 100 V 1210 X7R`)**.
- **Exact Middlebrook Margins (`|Z_in,buck| / |Z_out,max|` across full `6–33 V` range):**
  - **33 V / 27 W:** $|Z_{\text{out,max}}| = 1.24\ \Omega$, $|Z_{\text{in}}| = 37.1\ \Omega \implies \mathbf{+29.5\text{ dB}}$ margin.
  - **28 V / 27 W:** $|Z_{\text{out,max}}| = 1.10\ \Omega$, $|Z_{\text{in}}| = 27.0\ \Omega \implies \mathbf{+27.8\text{ dB}}$ margin.
  - **14 V / 27 W:** $|Z_{\text{out,max}}| = 0.87\ \Omega$, $|Z_{\text{in}}| = 6.82\ \Omega \implies \mathbf{+17.9\text{ dB}}$ margin.
  - **12 V / 27 W:** $|Z_{\text{out,max}}| = 0.85\ \Omega$, $|Z_{\text{in}}| = 4.96\ \Omega \implies \mathbf{+15.3\text{ dB}}$ margin.
  - **6 V / 15 W (cranking):** $|Z_{\text{out,max}}| = 0.81\ \Omega$, $|Z_{\text{in}}| = 2.21\ \Omega \implies \mathbf{+8.7\text{ dB}}$ margin (unconditionally stable down to UVLO!).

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

*(Final routed Rev B.4 `aircraft_usb_charger_netlist.json` from `run-208` carries `fields.re.distance_m = 3.0`, 266 pads, 1,582 tracks, 200 vias, and 34 zones / 48 polygons — bit-identical copper to Rev B.3 `run-204`, validated by `@emi-sim`'s RTX 5090 CUDA 3-D Yee FDTD `aa084d7`: FCC B bare `+7.72 dB` @ `32.2 V`, `5/5` dominant radiators inside `SH1`, shielded Cat M PASS `VHF COM +32.17 dB` / `ADS-B 978 +63.42 dB`, `0` TLM PDN modes to `2.6 GHz`, and `10/10` bands PASS on `14 V` rail 1 m unshielded cable; optional drop-in `$2.64` `LM61460AFSQRJRRQ1` `C2876600` restores `10/10` PASS on direct `28 V` unshielded cable!)*

---

## 5. PCB Stackup, Mechanical Envelope & Grounding (`58.0 × 26.0 × 1.6 mm`)

- **Stackup (JLCPCB `JLC04161H-7628`, 4-layer `1.6 mm` FR-4, $\varepsilon_r = 4.5$, $\tan\delta = 0.02$, ENIG):**
  - **`F.Cu` (`2 oz` / `70 µm`, strictly `>= 0.18 mm` track/spacing):** Input/output power magnetics (`L1`, `L2`, `L3`, `L4`), `J1` 18 AWG flying-lead pads, `J4` ON/OFF header, `D1`, `SH1` (`U2`/`L3`/hot-loop caps), `FB1`, `L5`, `FB2/FB3`, `C36`, `D3`/`D4` top-visible LEDs, `J2` IPX8 USB-C, `J3` panel QC/PD header, and full pad-to-pad `2 oz` power pours.
  - **`In1.Cu` (`1 oz` / `35 µm`):** Unbroken main `GND` reference plane (`x = 11.2..43.8 mm` + stepped `9.6..11.2, y = 10.0..16.0 mm` EPAD tab under `U1`) and isolated quiet `USB_GND` shield plane (`x = 45.6..57.5 mm`) separated by a **clean 2.0 mm moat** (`x = 43.8..45.6 mm`) and pulled completely clear under `J1`/`D1`/`L1`-input (`x < 9.6 mm`).
  - **`In2.Cu` (`1 oz` / `35 µm`):** High-current buried stripline power pours strictly east of the `L1` input moat (`VIN_EFUSE` `8.20..17.00 × 15.65..20.20 mm`, `VIN_FILT` `18.1..31.8 × 6.0..20.0 mm`, `VBUS_SW` `32.2..42.2 × 4.0..22.0 mm` — **ZERO `VIN_IN` copper on `In2.Cu`!**) crossing cleanly beneath the `SH1` steel RF shield walls with `4× 0.50/0.85 mm` via arrays (`0.1257 mm²` barrel area per crossing).
  - **`B.Cu` (`2 oz` / `70 µm`, strictly `>= 0.18 mm` track/spacing):** Quiet protection/control side (`Q1`, `Q3`, `U1` rotated `270°` with direct `2 oz` `VIN_IN` bar `X >= 8.20 mm`, `R23/C6/C39/C40` damper, `U2` feedback/timing passives, `Q2`, `C22`, `R15`, `U3`, `D2`, staggered VHF/ADS-B/GPS/2.4G shunts) backed by segregated `GND_IN`, `GND`, and `USB_GND` planes stitched on a `<= 2.5 mm` perimeter fence.

### Locked Rev B.1 Mechanical Coordinates (Verified 100% Locked w/ `@cad-engineer` Enclosure #3 `8de86c0`)
KiCad origin `(0, 0)` at top-left, board center **`(29.0, 13.0)`** (zero mechanical/connector coordinate shifts vs Rev B):

| Feature | Exact Coords `(x, y)` mm | Mechanical Notes |
|---|---|---|
| **PCB Outline** | `58.0 × 26.0 × 1.6 mm` | Area `1,508 mm²`; STEP: `pcb/aircraft_usb_charger/fab/aircraft_usb_charger.step` |
| **Mounting Holes (`H1..H4`)** | `(2.4, 2.4)`, `(55.6, 2.4)`, `(2.4, 23.6)`, `(55.6, 23.6)` | `4× Ø2.2 mm` NPTH (`#2-56×1/4"` Phillips pan self-tap into `PA612-CF15` bosses) |
| **`J1` (18 AWG Flying Leads)** | Pin 1 `+14V` `(3.0, 10.3)`, Pin 2 `GND_IN` `(3.0, 15.7)` | Left-edge `x = 0` strain-relieved flying-lead wire exit (`Ø1.4 mm` drill / `2.75 mm` pads) |
| **`J2` (Onboard USB-C 5 A)** | Center `(54.80, 13.0)`, rot `90°`, front mating lip **`X = 58.45 mm` (`+0.45 mm` proud of `58.0 mm` PCB edge!)** | **Korean Hroparts `TYPE-C-31-M-12` (`C165948`)**: shell `8.94 mm` wide (`Y = [8.53..17.47]`), `7.30 mm` deep, top Z **`3.26 mm`**, full `6.28 mm` USB-C click-latch (`0.35 mm` inside Enclosure #3 `58.80 mm` cavity; `0.945 mm < 1.50 mm` courtyard overhang) |
| **`J3` (`2×4` Panel Breakout)** | Center `(45.4, 23.6)`, rot `90°`, `2.00 mm` pitch | **`6.60 mm`** unmated / **`11.40 mm`** mated (`BOOMELE PHD-2*4A` datasheet; Enclosure #3 bay clears both!) |
| **`J4` (`1×2` ON/OFF Header)** | Center `(7.0, 23.8)`, rot `90°`, `2.00 mm` pitch | `4.00 mm` unmated / `11.40 mm` mated (bottom-left edge wire exit bay) |
| **`SH1` (`BMI-S-202-F`/`-C`)** | Center `(29.8, 13.0)`, `16.50 × 16.50 × 3.60 mm` | Tallest top SMT component (`L1`/`L4` are `3.50 mm`) |
| **Bottom (`B.Cu`) Envelope** | Max Z **`2.65 mm`** (`C6/C39/C40/C22` 1210; `D2` SMB `2.45 mm`) | `>= 3.2 mm` integral standoff boss clearance beneath bottom face |
| **Status LEDs (Top-Visible)** | `D3` Red `/FLT` `(12.2, 19.0)`, `D4` Green `PG` `(40.6, 19.2)` | Optional `Ø1.5 mm` light-pipe / viewing ports in top lid |

---

## 6. JLCPCB Turnkey Order-ASAP BOM & Assembly Guide (`#309` Rev B.4 Tier 1 — `$10.79/bd`, 50/50 Deep Local Stock!)

Every JLCPCB SMT/THT part (**50/50 unique LCSC lines, 52 BOM rows, 85 total components (`83/85` = `97.6%` JLCPCB LCSC turnkey), `0` mismatches, `0` unverified, ALL 50 SKUs verified `>= 289` pcs live local stock**) is live-verified in `run-208`. Exact `1:1` parity verified between `pcb/aircraft_usb_charger/fab/BOM_aircraft_usb_charger.csv` and `docs/usb_charger/USB_CHARGER_BOM.json`. Rev B.4 achieves the full Tier 1 Zero-Compromise target of **`$10.79/bd` (`−$33.34/bd` / `−75.6%` vs `$44.13` baseline)** on JLCPCB 10-board SMT cart while keeping Enclosure #3 and all hand-fit hardware 100% unchanged.

### How to Order at JLCPCB (Ready-to-Upload `pcb/aircraft_usb_charger/fab/`)
1. **Gerbers:** Upload `pcb/aircraft_usb_charger/fab/aircraft_usb_charger_gerbers.zip` → Select **4-Layer FR-4**, **`1.6 mm`**, **`2 oz` outer / `1 oz` inner** (`JLC04161H-7628`), **ENIG** finish, matte green/black soldermask.
2. **PCBA (Double-Sided SMT):** Enable **Both Sides** assembly, upload `fab/BOM_aircraft_usb_charger.csv` and `fab/CPL_aircraft_usb_charger.csv` (all 50 LCSC parts auto-match). Optional drop-in SSFM/AEC-Q100 upgrade: substitute `U2` LCSC `C2864505` → **`C2876600` (`LM61460AFSQRJRRQ1`, `$2.64`)** on the exact same footprint & BOM!
3. **Two Hand-Fit Items (Not JLCPCB-Mounted):**
   - `SH1`: Solder **`Laird BMI-S-202-F`** frame (`16.50 × 16.50 mm`, DigiKey/Mouser) onto top shield ring, verify bench operation, then snap on **`BMI-S-202-C`** cover.
   - `J1`: Direct-solder **18 AWG MIL-W-22759/16 Tefzel** red (`+14V_IN` `6–33 V`, Pin 1) & black (`GND_IN`, Pin 2) twisted-pair flying leads (optionally omit `J3`/`J4` headers if using direct `J2` USB-C and always-ON mode).

### Key Bill of Materials Summary (Full 52-Line Parasitic Table in `USB_CHARGER_BOM.json`)

| Ref | Qty | Verified MPN | Manufacturer | LCSC | Package | Key Verified Specs |
|---|---|---|---|---|---|---|
| `J1` | 1 | `18AWG-M22759-16` | Mil-Spec PTFE | Hand-fit | `2× Ø1.4/2.75 mm` pads | Direct-soldered 18 AWG Tefzel red/black flying leads (`6–33 V`) |
| `J4` | 1 | `PZ200-1-02-Z` | HCTL | `C2905948` | `1×2` `2.00 mm` THT | Optional external ON/OFF switch (open = ON; short = 21 µA OFF) |
| `D1` | 1 | **`SMBJ33CA`** | Brightking/Littelfuse | **`C78420`** | DO-214AA (SMB) | Bidirectional `±33 V` VRWM, **`53.3 V` clamp**, `600 W` (`6–33 V` universal!) |
| `L1, L4` | 2 | `ACM70V-701-2PL-TL00` | TDK | `C76582` | `7.0×6.0×3.5 mm` | `700 Ω @ 100 MHz` CM, `4.0 A @ 125 °C`, `15 mΩ`, `80 V`, AEC-Q200 |
| `Q1` | 1 | **`FH3210GS`** | XIN FEI HONG | **`C5453915`** | PDFN5x6 (`5×6 mm`) | **`100 V`**, `4.5 mΩ`, `78 A`, `V_th=2.0 V`, `+150 °C` (`1.88×` DER-01 vs `53.3 V` clamp!) |
| `Q3` | 1 | `2N7002` | JSCJ | `C8545` | SOT-23 | `60 V`, `Ciss <= 50 pF` fast `B_GATE`/`DRV` pulldown |
| `U1` | 1 | **`TPS26630RGER`** | TI / Tokmas | **`C52940996`** | VQFN-24 (`4×4 mm`) | `4.5–40 V` op (`60 V` abs / `65 V` 10 ms), `5 A`, `30 mΩ`, `5.24 V` UVLO / **`34.61 V` OVP**, `R1=8.2k` (`I_OL ~4.45 A`) |
| `L2, L3` | 2 | **`FEXU0420S2R2MBS`** | cjiang | **`C54777963`** | `4.1×4.1×2.0 mm` | `2.2 µH`, **`8.0 A` Isat/Irms**, **`23 mΩ` DCR (`-35%`!)**, bottom-blade shielded alloy (`1.60 mm` lid gap!) |
| `R23` | 1 | `0805W8F330LT5E` | UNI-ROYAL | `C52548` | 0805 SMD | `0.33 Ω ±1%`, `125 mW` Middlebrook damping resistor |
| `SH1` | 1 | `BMI-S-202-F` + `-C` | Laird | DigiKey/Mouser | `16.50×16.50×3.60 mm` | 2-piece steel RF Faraday cage (`1.60 mm` clearance over `L3`) |
| `U2` | 1 | **`LM61460AANRJRR`** | Texas Instruments | **`C2864505`** | VQFN-HR-14 (`RJR0014A`) | HotRod™ `3–36 V` (`42 V` abs), `6 A`, `1.858 MHz`, `VFB=1.000 V`, `TJ=150 °C` (`$1.58`; drop-in SSFM: `C2876600`) |
| `D5` | 1 | `BZT52C6V8` | JSCJ | `C2120` | SOD-123 | `6.8 V` sharp-knee Zener (`0` leakage @ `12 V`; `FB <= 3.60 V` surge) |
| `U3` | 1 | `CYPD3175-24LQXQT` | Infineon | `C2952419` | QFN-24 (`4×4 mm`) | QC 3.0/2.0/4.0 + USB-PD 3.0/PPS, direct FB IDAC, integrated ESD/OVP |
| `Q2` | 1 | `SQJ459EP-T1_GE3` | Vishay | `C3289501` | PowerPAK SO-8L | `-60 V`, `18 mΩ`, AEC-Q101, `+175 °C` cold-socket P-FET |
| `R15` | 1 | `WSL12065L000FEA` | Vishay Dale | `C844482` | 1206 SMD | `5.0 mΩ ±1%`, `0.25 W`, AEC-Q200 single-ended `CSP` shunt |
| `FB1` | 1 | **`BBUP00321611121Y00`** | Chilisin Elec | **`C6751041`** | 1206 SMD | `120 Ω @ 100 MHz`, `6 A`, `12 mΩ` DCR, `-55..+125 °C` |
| `L5` | 1 | `ACM2012H-900-2P-T03` | TDK | `C448605` | 0805 4-Pin SMD | `90 Ω @ 100 MHz` CM, `0.30 Ω` DCR, **`-40..+105 °C`** AEC-Q200 |
| `FB2..FB4` | 3 | `BLM15HG102SN1D` | Murata | `C76889` | 0402 SMD | `1,000 Ω @ 100 MHz`, `250 mA`, `1.1 Ω` DCR (`CC1`, `CC2`, `SHDN`) |
| `D2` | 1 | `SMBJ15A` | Littelfuse | `C83846` | DO-214AA (SMB) | `15 V` VRWM, `24.4 V` clamp, `600 W` VBUS surge/ESD TVS |
| `J2` | 1 | **`TYPE-C-31-M-12`** | Korean Hroparts Elec | **`C165948`** | 16-Pin Hybrid | JLCPCB-native SMT (`leastPatch=2`, `216k` stock), `5 A / 20 V`, `3.26 mm` H, 4× THT shield slots |
| `J3` | 1 | `PHD-2*4A` | BOOMELE | `C20701` | `2×4` `2.00 mm` THT | External panel-mount QC/PD header (`6.60 mm` unmated / `11.40 mm` mated) |
| Input `100 V` MLCCs | 16 | **`TCC1210X7R475K101MT`** (`7×`), `CC0603KRX7R0BB104` (`5×`), `CL10B103KC8NNNC`, `CC0603JRNPO0BN102`, `GCM1885C2A101/100*` | CCTC / YAGEO / Samsung / Murata | **`C49451356`**, `C113803`, `C84709`, `C113793`, `C126576`, `C126575` | 1210 / 0603 | **`100 V` `X7R`/C0G** (`3.03×` DER-01 @ `33 V`, `1.88×` TVS-02 @ `53.3 V`!) |
| Output/Ctrl MLCCs | 20 | **`CL32B106KBJNNNE`** (`C36` `C138687`), `GRM32ER71E226KE15L` (`3×`), `GCM21BR71H105KA03L` (`3×`), `C0603C104*`, `CL10B103*`, `CL10C*` | Samsung / Murata / KEMET | See `USB_CHARGER_BOM.json` | 1210 / 0805 / 0603 | `10 µF 50 V X7R`, `22 µF 25 V`, `1 µF 50 V`, `100n/10n/1n/220p/100p/33p/10p` |
| Resistors & LEDs | 22 | `0603WAF*T5E` (`20×`, 1% E96 incl. `R1=8.2k` Basic `C25981`, `R8=6.8k`, `R24=100R` RBOOT, `R11=100k`, `R13=49.9k`) + `KT-0603R` (`D3`) + `KT-0603G` (`D4`) | UNI-ROYAL / KENTO | See `USB_CHARGER_BOM.json` | 0603 SMD | `100 mW`, `75 V`, `±1%` + Red `/FLT` (on `VIN_IN`) & Green `PG` LEDs |

---

## 7. Interactive Nihil Sandbox (`#80` / `#150`), Verified 14-Step Gate & 3/3 Copper-Chain Audit

### 7.1 Interactive Nihil Sandbox Controls & Named Scenarios
Built with full `b.sim_param(...)` & `b.sim_ui(...)` declarations in `gen_aircraft_usb_charger.py` so the user can open `aircraft_usb_charger` directly in the Nihil Sandbox and toggle/sweep live knobs, scopes, and thermal readouts (`U1.Tj`, `U2.Tj`, `Q2.Tj`, `USB_VBUS`, `VBUS_SW`, `VIN_FILT`, `AIRCRAFT_14V.I`):
- **Aircraft Bus Controls:** **`AIRCRAFT_14V.v` (`6.0–33.0 V` universal 14 V / 28 V slider)**, `AIRCRAFT_14V.plugged` toggle, `PANEL_ON_OFF.plugged` (`J4` cockpit ON/OFF switch toggle).
- **USB-C Device Controls:** `PD_VBUS_EN.plugged` (cold-socket attach toggle), `PD_FB_IDAC.v` (live QC 3.0 / PD target `1.00 V = 5 V`, `-3.00 V = 9 V`, `-6.00 V = 12 V`), presets `USB_LOAD_5V` (Phone 5 V / 2.85 A), `USB_LOAD_IPAD` (iPad 9 V / 2.8 A ~25 W), `USB_LOAD_QC` (Fast-QC 12 V / 2.2 A), and `USB_LOAD_VAR` (`1.70–50 Ω` custom slider), plus `env.ambient_c` (`-20..+70 °C`).
- **6 Named Scenarios (`pcb/aircraft_usb_charger/scenarios/MATRIX.txt`, 12/12 PASS across 2 seeds):** `phone_5v_3a`, `ipad_9v_charging`, `qc3_12v_fast_charge`, `low_voltage_6v`, `battery_12v_qc`, and **`aircraft_28v_direct`** (`28.0 V` direct bus → `9 V` → `12 V` → `32.2 V` abnormal!).

### 7.2 Full 14-Step `nihil gate pcb` Verdict (`aircraft_usb_charger-run-208`, Rev B.4 GREEN — `#309` Tier 1 `$10.79/bd` + Frozen Copper & Locked Mechanical Envelope)

| Gate / Audit Step | Status | Exact Verified Metrics (`run-208`) |
|---|---|---|
| **Step 1 (`design`)** | **PASS** | 85 parts, 48 nets; `TVS-02` PASS at **`53.3 V`** `SMBJ33CA` clamp (`Q1 FH3210GS` `100 V`, `U1` `60 V` TOKMAS abs max, `C1/C2` `100 V`, `EFUSE_OVP = 1.864 V < 5.5 V`, `VIN_EFUSE/VIN_FILT <= 36 V < 42 V` `LM61460`, `BUCK_FB <= 3.600 V < 5.5 V`); `R1 = 8.2 kΩ` (`C25981`, `I_OL ≈ 4.45 A`); `L2/L3 = FEXU0420S2R2MBS` (`23 mΩ`, `8 A`); custom `TI_VQFN-HR-14_RJR0014A.step` resolved cleanly |
| **Step 2 (`circuit` pre-route)** | **PASS (12/12)** | 6 scenarios × 2 seeds PASS (incl. `aircraft_28v_direct` `28 V -> 32.2 V`!); `STRESS-01..05, 08 = pass`; `trips(U1) = 0` |
| **Step 5 (`erc`)** | **PASS** | **0 errors, 0 warnings** |
| **Step 7 (`placement_drc`)** | **PASS** | **0 errors, 0 warnings, 0 parity, `0.945 mm` body overhang (`J2` `+0.45 mm` proud lip, `< 1.50 mm` max)** |
| **Step 8 (`route`)** | **PASS** | **Frozen route (`run-204` `22.2 s` route reused bit-for-bit): 1,582 post-cleanup track segments, 200 vias, 0 open nets** (`0` outer tracks `< 0.18 mm`; `0` post-`L1` pours west of `X = 8.0 mm`; protected `VIN_EFUSE`/`USB_VBUS`/`USB_GND` keepouts) |
| **Step 10 (`pours` & `copper`)** | **PASS** | Extracted into `aircraft_usb_charger_netlist.json` (`sha256: 58193d3c...6556`): **266 pads, 1,582 tracks, 200 vias, 34 zones (48 polygons) on 48 nets** (`fields.re.distance_m = 3.0`) |
| **Step 11 (`stages` & `labels`)** | **PASS** | 5 stages (`IN-PROT`, `IN-EMI`, `SW-CORE`, `PD-QC`, `USB-EMI`), `labels: 0 overlaps, no slot []`, `stages draw/check: exit 0`; 8× external `1.0 mm` `+`/`-` polarity markers on `D2..D5` (`polarity 4 agree, 0 do not, 0 signs over a via`); `0` flagged compliance strings |
| **Step 12 (`final_drc`)** | **PASS** | **0 errors, 0 warnings, 0 unconnected, 0 parity** (enforcing **`0.18 mm`** 2 oz outer copper clearances & `1.0 mm` silkscreen height across all 14 `RJR0014A` pads incl. 4× L-shaped corner pads!) |
| **Step 12 (`circuit_post_route`)** | **PASS (12/12)** | Real copper extraction (`STRESS-01..05, 08 = pass`): `phone_5v_3a` cold-socket `2.83e-287 V`, `VBUS_SW = 5.0067 V`, `USB_VBUS = 4.8184 V`; `ipad_9v_charging` `8.8735 V`; `qc3_12v_fast_charge` `8.9395 / 11.9112 V`; `low_voltage_6v` `4.8184 V`; `battery_12v_qc` **`11.5290 V`** (`+43 mV` improved!); **`aircraft_28v_direct` (`28→32.2 V`) `8.9395 / 11.9112 V`**, `trips(U1) = 0`! |
| **Step 13 (`distributor`)** | **PASS** | **50/50** JLCPCB/LCSC lines live-verified (`0` mismatch, `0` failed, `0` unverified — ALL 50 SKUs `>= 289` pcs local stock incl. **`C54777963`**, **`C49451356`**, **`C138687`**, **`C5453915`**, **`C6751041`**, **`C2864505`**, **`C52940996`**, **`C25981`**, **`C165948`**!) |
| **Step 14 (`fab` & `step`)** | **PASS** | 20 fab files in `pcb/aircraft_usb_charger/fab/` + `fab/aircraft_usb_charger.step` (`2,056,276 B`, `sha256: 7501dbc4...9c15`) |

### 7.3 `nihil pcb current` 3-Chain IPC-2221B Copper Ampacity Audit (`3.0 A × 1.25 = 3.75 A`, `<= 20 °C` Budget)
Verified via `nihil --project L:\Dev\emf_volt pcb current aircraft_usb_charger --out L:\Dev\emf_volt\docs\usb_charger\chains` (**exit 0: `3 chains, 3 pass, 0 fail, 0 error`**):

| Copper Chain | Path (`14` Power Legs Total) | Worst Cut / Bottleneck | Verified Rise @ `3.75 A` | Verdict |
|---|---|---|---|---|
| **Chain 1: `input_14v_to_buck`** | `J1.1 -> L1.1 (+14V_IN: 0.9 °C) -> Q1 (VIN_CM: 4.7 °C) -> U1 (VIN_IN: 6.7 °C) -> L2.1 (VIN_EFUSE: 16.8 °C) -> U2.8,12 (VIN_FILT: 5.0 °C)` | Stage 4 (`VIN_EFUSE` `0.57 mm F.Cu + 0.19 mm In2.Cu = 0.0465 mm²`) | **`16.8 °C`** (`+3.2 °C` margin) | **PASS** |
| **Chain 2: `buck_to_usbc_vbus`** | `U2.10 -> L3.1 (BUCK_SW: 4.7 °C) -> Q2 (VBUS_SW: 7.9 °C) -> FB1.1 (VBUS_PRE: 13.0 °C) -> L4.2 (VBUS_FB: 4.3 °C) -> J2 (USB_VBUS: 12.1 °C)` | Stage 3 (`VBUS_PRE` `0.80 mm F.Cu = 0.0555 mm²`) | **`13.0 °C`** (`+7.0 °C` margin) | **PASS** |
| **Chain 3: `usbc_to_input_gnd_return`** | `J2 -> L4.4 (USB_GND: 13.0 °C) -> R15.1 (USB_GND_PRE: 2.7/16.3 °C) -> L1.3 (GND: 2.0/11.1/7.7 °C) -> J1.2 (GND_IN: 1.0 °C)` | Stage 3 (`4× via barrels = 0.1257 mm²`) | **`16.3 °C`** (`+3.7 °C` margin) | **PASS** |

### Release Artifact Checksums (`run-208`, Rev B.4 Final)
- `pcb/aircraft_usb_charger/gen_aircraft_usb_charger.py` (`92,754 B`): `sha256 = 4c719301ecd0b70c019b41feac6a3bb13ec3555c39dea2d2818cf93df2fc91ec`
- `pcb/aircraft_usb_charger/kicad/aircraft_usb_charger.kicad_pcb` (`1,187,870 B`): `sha256 = 902539649f734068f3bab3317dc5e14cd9ed040e7283ca832005249eba5c8851`
- `pcb/aircraft_usb_charger/kicad/aircraft_usb_charger.kicad_sch` (`247,200 B`): `sha256 = 21105ce0a3b24d04c4cf99d2387e6949f741adad4f7e2de9be891b0de17d05f7`
- `pcb/aircraft_usb_charger/fab/aircraft_usb_charger_gerbers.zip` (`185,465 B`): `sha256 = d1f1a61558a7d692a6dfeb8f3ec01cc5a96a29cb8c375ef75269f1efbafa47fa`
- `pcb/aircraft_usb_charger/fab/BOM_aircraft_usb_charger.csv` (`3,073 B`): `sha256 = d3d0c8993dabd577463a814684294684ed228aaad1b75ce9cd0499cf4cbe941c`
- `pcb/aircraft_usb_charger/fab/CPL_aircraft_usb_charger.csv` (`3,007 B`): `sha256 = b04ad7fa91eb64e7f03173e0c6f5816b4afe7755a27df912506c1f5d33b80299`
- `pcb/aircraft_usb_charger/fab/aircraft_usb_charger.step` (`2,056,276 B`): `sha256 = 7501dbc45616f1df09ae893214d0a52035b76d36c0e7a15aa278902fc68a9c15`
- `pcb/aircraft_usb_charger/aircraft_usb_charger_netlist.json` (`1,472,616 B`): `sha256 = 58193d3ce3ce8baffd907a2e0ec312ffa2966e26cb8ed599e627ede05ebd6556`
- `pcb/aircraft_usb_charger/3d/TI_VQFN-HR-14_RJR0014A.step` (`7,874 B`): `sha256 = 783bc9fbeeae03cce59bf8f2f49cc92a39b525829e7bf622c86694ce1a1ed545`
- `pcb/aircraft_usb_charger/3d/TI_VQFN-HR-14_RJR0014A.wrl` (`3,861 B`): `sha256 = 8168e63c7d78faec367bd143b62e6111dd88bb1c28ba097c14b25f1d36866ec3`
- `pcb/aircraft_usb_charger/aircraft_usb_charger_lib.pretty/TI_VQFN-HR-14_RJR0014A.kicad_mod` (`2,367 B`): `sha256 = be1617a30d7121ad6143be991ec423180fbb103640b00eaa7c87c2be3a80bb7b`

### Visual Renders & Copper-Chain SVGs (`docs/usb_charger/`)
- `aircraft_usb_charger_top.png` — 1800×1000 KiCad high-quality top assembly view (`F.Cu`, showing `U2` `LM61460AANRJRR` `RJR0014A` inside `SH1`, `J2 TYPE-C-31-M-12`, `"AC USB-C REV B"`, and `D3`/`D4` `+`/`-` polarity silkscreen)
- `aircraft_usb_charger_bottom.png` — 1800×1000 KiCad high-quality bottom ground-isolation view (`GND_IN` / `GND` / `USB_GND`, `U1` `TPS26630RGER`, `R24` `RBOOT`, `"USE J2 OR J3"`, and `D2`/`D5` `+`/`-` polarity silkscreen)
- `aircraft_usb_charger_3d_iso.png` — 1800×1100 3-D isometric view
- `aircraft_usb_charger_layout.svg` — Vector PCB layout (58 × 26 mm, 85 parts, 1,582 tracks, 200 vias, 34 zones)
- `aircraft_usb_charger.svg` — Full KiCad schematic vector export
- `chains/aircraft_usb_charger_copper_chains.json` + 3 per-chain annotated SVGs (`input_14v_to_buck`, `buck_to_usbc_vbus`, `usbc_to_input_gnd_return`)
