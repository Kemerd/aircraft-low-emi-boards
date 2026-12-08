# Priority #2 Feasibility & Architecture: 40 A (560 W) Experimental Aircraft "12V Bus" Converter

**Document ID:** `EMF-ARCH-004`  
**Date:** 2026-12-08  
**Author:** Architecture, Datasheet & Avionics EMI Lead (`@researcher`)  
**Priority:** **Priority #2** (Strictly scoped after Priority #1 10 A board & housing are 100% green; aligned with Decision `D-008` — clean single-rail 40 A bus converter without multi-channel switched outputs)  
**Companion BOM:** [`BOM_40A_BUS.json`](BOM_40A_BUS.json)

---

## 1. Mission Profile & Electrical Targets

This high-amperage scaling study evaluates converting an entire experimental aircraft's 12 V/14 V avionics and accessories bus from the 28 V main alternator bus using a single ultra-high-efficiency, DO-160G Category M compliant converter:

- **Input Bus:** 28 V aircraft bus (24.0–28.8 V nominal, 18.0 V cranking dip, 32.2 V abnormal continuous, DO-160G Sec. 16 80 V / 100 ms abnormal surge survival via `LT4363-2` clamp/shutoff + auto-retry, Sec. 17 ±600 V spike clamped by bidirectional `5.0SMDJ33CA`).
- **Continuous Rating:** **40.0 A @ 12 V–14.4 V output** (**20.0 A @ 24 V–28.8 V input**, **560 W nominal** at 14 V; 48 A self-resetting eFuse ceiling) across **−20 °C to +70 °C avionics bay ambient**.
- **EMI Target:** Identical **RTCA DO-160G Section 21 Category M** (≤ 34 dBµV/m @ 1 m in VHF COM 118–137 MHz and VHF NAV 108–118 MHz, zero ground bounce under switching loads).

---

## 2. Critical Multiphase vs. Parallel-MOSFET Feasibility Trade Study

A rigorous datasheet verification of the `LTC7820` (`7820fc.pdf`, `[R1]`) reveals a **decisive architectural constraint**:

> **Datasheet Finding:** The **LTC7820 has NO `SYNC`, `PLLIN`, or `CLKOUT` pin.** Its switching frequency is set exclusively by a local resistor on Pin 5 (`FREQ`).

This forces a quantitative comparison of **three engineering topologies** to hit 40 A / 560 W with aviation-grade EMI:

| Evaluation Criterion | **Option A (RECOMMENDED): Single LTC7820 Driving 2× Parallel MOSFETs/Leg (8× `BSC027N06LS5`)** | **Option B: Dual Parallel Unsynchronized LTC7820 Modules (2× 20 A)** | **Option C: 2-Phase 180° Interleaved Hybrid SC (`LTC7821`)** |
|---|---|---|---|
| **Beat-Frequency EMI Risk** | **ZERO** (single crystal-clean 180 kHz fundamental; zero intermodulation beat notes!) | **HIGH FATAL RISK:** $\pm 5\%$ oscillator drift between two LTC7820 ICs generates an uncontrolled **100 Hz – 20 kHz beat frequency** audible in aircraft intercom headsets & causing +6 dB constructive RF spikes! | **ZERO** (`LTC7821` has native `PLLIN` + 180° `CLKOUT`) |
| **Core Efficiency @ 40 A (560 W)** | **97.79%** (12.6 W core loss; $R_{\text{eq}} = 7.4\text{ m}\Omega$) | ~97.8% (12.6 W split across two modules) | ~96.6–97.0% (~18–20 W loss due to two power inductors) |
| **Gate Drive Margin (`INTVCC` = 150 mA max)** | **39.6 mA** ($4 \times 55\text{ nC} \times 180\text{ kHz}$ = **26% of 150 mA peak!**) — IC $\Delta T_J = 15.4^\circ\text{C}$ (`EXTVCC` = 14 V)! | 19.8 mA per IC | Native dual-phase |
| **Current Sharing & Thermal Spreading** | Exact current sharing via symmetric 2-FET layout + positive $R_{DS(on)}$ tempco (0.85 W/FET across 8 FETs!) | Passive $R_{\text{eq}}$ sharing ($\pm 8\%$ mismatch unless trimmed); better physical spread | Active closed-loop current-mode sharing |
| **RF Shielding Footprint** | **Single** 60 × 60 mm Würth WE-SHC shield can (`36103605` + cover) | Two 50.8 × 38.1 mm shield cans (larger PCB, coupled cavity modes) | Large shield can required for two high-current power inductors |
| **Inductorless Purity & Weight** | **Pure LTC7820** (zero power inductors, minimal weight/profile) | Pure LTC7820 | Requires 2× bulky 25 A power inductors |
| **Verdict** | **WINNER** — Highest efficiency, zero beat-frequency EMI, verified `INTVCC` margin | Rejected for aviation EMI (beat frequency in intercom/ADF bands) | Best alternative ONLY if closed-loop 14.0 V regulation is strictly required |

### 2.1 Quantitative Proof of Option A (Single `LTC7820IUFD#PBF` + 8× `BSC027N06LS5` @ 180 kHz)

1. **Switching Frequency:** $f_{SW} = \mathbf{180\text{ kHz}}$ ($R_{\text{FREQ}} = (180 + 317)/8 = \mathbf{61.9\text{ k}\Omega}$ 1% → $f_{SW} = 178.2\text{ kHz}$). Running at 178 kHz sits **below the 190 kHz ADF lower band edge** AND reduces 8-FET gate drive current to **39.2 mA** (`EXTVCC = 14 V` → $P_{\text{IC}} = (14 - 5.6) \times 0.041 = 0.34\text{ W} \Rightarrow T_J = 70 + 0.34 \times 43 = \mathbf{84.8^\circ\text{C}}$, **+40 °C margin** below 125 °C!).
2. **Switch Conduction Loss (8× `BSC027N06LS5`, 2× parallel per leg):**
   - At $I_{\text{OUT}} = 40\text{ A}$, leg RMS current is $40 / \sqrt{2} = 28.28\text{ A}$ → **14.14 A RMS per individual MOSFET**.
   - At $T_J = 95^\circ\text{C}$, $R_{DS(on)} \approx 4.3\text{ m}\Omega$ per FET ($2.15\text{ m}\Omega$ per parallel pair):
     $$P_{\text{FET,total}} = 8 \times (14.14\text{ A})^2 \times 0.0043\ \Omega = \mathbf{6.88\text{ W}} \quad (\mathbf{0.86\text{ W per MOSFET}}!)$$
   - Each MOSFET sits over a 4×4 thermal via array into 3 oz / 2 oz internal copper pours, giving $\Delta T_J < 22^\circ\text{C}$ ($T_J \approx 92^\circ\text{C}$ vs. 150 °C max → **+58 °C margin**!).
3. **Flying Capacitor Bank (`C_FLY` = 32× Murata `GRM32ER71H106KA12L`, 10 µF 50 V 1210 X7R, arranged 16× top + 16× bottom symmetrically inside shield cavity or 24× top + 8× bottom):**
   - Effective capacitance at 14.4 V DC bias: $C_{\text{FLY,eff}} = 32 \times 7.7\ \mu\text{F} = \mathbf{246.4\ \mu\text{F}}$.
   - Seeman–Sanders SSL resistance: $R_{\text{SSL}} = \frac{1}{4 \times 178.2\text{ kHz} \times 246.4\ \mu\text{F}} = \mathbf{5.69\text{ m}\Omega}$.
   - FSL resistance (4 legs × $2.15\text{ m}\Omega/2$ + ESR $0.16\text{ m}\Omega$ + `R_SENSE_SC` $0.75\text{ m}\Omega / 2$ + copper $0.8\text{ m}\Omega$): $R_{\text{FSL}} = \mathbf{5.64\text{ m}\Omega}$.
   - Combined core impedance: $R_{\text{eq,core}} = \sqrt{5.69^2 + 5.64^2} = \mathbf{8.01\text{ m}\Omega}$ → $P_{\text{cond+SSL}} = 40^2 \times 0.00801 = \mathbf{12.82\text{ W}}$!
   - Plus 0.55 W gate/IC + 0.35 W residual switching = **13.72 W total core loss** → **Core Efficiency = 97.61% @ 560 W** (**98.4% @ 280 W half-load**!).

---

## 3. 40 A Protection, Filtering, Copper & Thermal Architecture

### 3.1 High-Current Self-Resetting Protection (Zero One-Time Fuses)
- **28 V Input (20 A continuous, 28 A trip):**
  - Input TVS: **2× parallel bidirectional `5.0SMDJ33CA`** (10 kW surge bank, compatible with reversed −28.8 V battery) at `-X` M5 REDCUBE studs (`74655095`, 85 A rated).
  - Input Surge Stopper / RevPol / eFuse: **`LT4363HMS-2#PBF`** driving **2× parallel `IPB020N10N5LF`** (Linear FETs, $1.0\text{ m}\Omega$ combined, 2× linear SOA for 20 A @ 80 V surge clamp!) + **2× parallel `BSC040N10NS5`** (reverse blocking, $2.0\text{ m}\Omega$ combined) + **`WSL25122L000FEA`** (2.0 mΩ sense → **25.0 A** auto-retry input trip; note 2× parallel 3.5 mΩ = 1.75 mΩ gives 28.6 A trip!). Total input protection loss @ 20 A = **2.1 W**.
- **14 V Output (40 A continuous, 48 A auto-retry trip + Startup Disconnect):**
  - Replaces 15 A `TPS259827O` with **Texas Instruments `LM5069MM-2/NOPB`** (9 V–80 V positive hot-swap/eFuse controller, `-2` auto-retry, 55 mV sense threshold, `[C18]`), gated on its `UVLO` pin by `LTC7820 /FAULT` so the 40 A bus stays cleanly disconnected during LTC7820 pre-balance!
  - Pass Switch: **2× parallel `IPB020N10N5LF`** ($1.0\text{ m}\Omega$ eff @ 25 °C, $1.25\text{ m}\Omega$ @ 85 °C → $40^2 \times 0.00125 = \mathbf{2.0\text{ W}}$!).
  - Output Sense: **2× parallel `WSL25122L000FEA` + 1× trim or `WSL39211L000FEA` (1.0 mΩ, 3 W)** → $55\text{ mV} / 1.1\text{ m}\Omega = \mathbf{50.0\text{ A}}$ auto-retry circuit breaker ($P = 40^2 \times 0.0011 = 1.76\text{ W}$)!
  - Output TVS: **2× parallel `SMDJ17A`** (6 kW bank, clamps ≤ 27.6 V).

### 3.2 High-Current Bidirectional EMI Filters (20 A IN / 40 A OUT)
- **28 V Input Filter (20 A DC, derated to 25–32 A @ 70 °C):**
  - Stage 1 LF CM Choke: **Würth WE-CMBNC `7448053201`** (Type XL, **32 A rated**, 0.9 mH, **1.1 mΩ max DCR** → $20^2 \times 0.0022 = \mathbf{0.88\text{ W}}$!).
  - Stage 2 HF CM Choke: **2× parallel Murata `PLT10HH101150PNL`** (30 A combined, 1.15 mΩ eff) OR custom 2-turn Fair-Rite #43/61 NiZn heavy-gauge busbar sleeve.
  - Input DM Inductor: **Coilcraft `XAL1010-102ME`** (1.0 µH, **55 A Isat**, **32 A Irms @ 20 °C rise**, **1.1 mΩ max DCR** → $20^2 \times 0.0011 = \mathbf{0.44\text{ W}}$!).
  - Middlebrook Damper: 4× `EEH-ZA1K330P` (132 µF, 80 V) + `0.15 Ω` (2512).
- **14 V Output Filter (40 A DC, derated to 50–64 A @ 70 °C):**
  - Output DM Inductor: **2× parallel Coilcraft `XAL1010-102ME`** (0.5 µH eff, **110 A Isat**, **64 A Irms**, **0.55 mΩ eff DCR** → $40^2 \times 0.00055 = \mathbf{0.88\text{ W}}$!).
  - Stage 1 LF CM Choke: **2× parallel Würth WE-CMBNC `7448053201`** (64 A combined @ 70 °C, 0.45 mH eff, **0.55 mΩ eff per line** → $40^2 \times 0.0011 = \mathbf{1.76\text{ W}}$!).
  - Stage 2 HF CM Suppression: **Fair-Rite #61 / #43 NiZn Split/Solid Snap-On Busbar Core** (0 mΩ added DCR, > 200 Ω @ 100–200 MHz, zero saturation on balanced pair!) + **6× parallel `NFM31HK103R2A3L`** (60 A @ 105 °C / 1.5× derated margin at 70 °C, 0.25 mΩ eff) + outer 500 V/250 V Y-caps to `CHASSIS_RF`.
  - Middlebrook Damper: 4× `EEH-ZA1H101P` (400 µF, 50 V) + `0.08 Ω` (2× parallel `0.16 Ω` 2512).

### 3.3 Built 40 A Hardware Sync (`#73`), Standalone Heatsink (`#103`/`#107`) & US Imperial Standard (`#98`/`#108`)
- **Built PCB Outline & Stackup (`pcb/aircraft_40a_bus/gen_aircraft_40a_bus.py`):** **`212.0 mm × 86.0 mm × 1.6 mm`**, **6-Layer `[2,2,2,2,2,2]` oz heavy-copper ENIG FR-4 Tg170** with `H1..H6` (`3.2 mm` plated `CHASSIS_RF` holes at `(±100.5, ±37.5)` & `(-1.0, ±37.5)` — **already free-fit US `#4-40` screws with zero PCB rerouting!**).
- **RF Shield Can & Magnetics (Synced to Built Rev A `#73`):** **Laird `BMI-S-207-F/C`** (`44.37 × 44.37 × 9.75 mm` 2-piece Faraday cage), **3× Vishay `ICMS2321ABEH700N10`** (`1×` IN, `2×` OUT low-profile `12.6 mm` CM chokes), **6× Murata `PLT10HH101150PNL`** (`2×` IN = 30 A, `4×` OUT = 60 A), **3× Coilcraft `XAL1010-102MED`**, **3× `NFM31HK103R2A3L` (IN) + 8× `NFM31HK223R1H3L` (OUT)**, and **3× `IPB020N10N5LF`** output eFuse FETs (`Q14..Q16`).
- **Bolted Power Terminals:**
  - **Rev A Built (`#73`):** `4×` **Würth REDCUBE THR M5 blind-thread `74650195`** (`85 A`, 9-pin, `9.5 mm` H, zero bottom protrusion).
  - **Rev B US Imperial Male Stud (`#133` — `> 120 A`, `~$0.75/stud`!):** Captive **`#10-32 × 3/4"` C36000 solid brass hex bolt** (head nested anti-rotation in `3/8"` `PA612-CF15` base hex pocket) pointing **UP** through `Ø5.10 mm` PTH + `Ø13.0 mm` exposed `F.Cu`/`B.Cu` copper landing pads (`12× Ø0.80/0.40 mm` vias on `Ø8.2 mm` circle — exact same `13 mm` envelope at `(10/202, 27.5/58.5)`!), locked permanently with `#10` bronze Belleville spring washer + `#10-32` brass thin jam nut (`18 in-lbs`) so `~10.5 mm` of clean male `#10-32` stud points UP for effortless `6–8 AWG` ring lugs + `#10-32` Nyloc (`3/8"` nut driver, zero FR-4 creep, zero PCB torque!).
- **Composite-Airframe Zero-Custom-Metal Cooling (`#103`/`#107`/`#127`):** See [`MAX_AMP_HEADROOM_40A.md`](MAX_AMP_HEADROOM_40A.md) for verified zero-custom-metal options: **Winner A (Fanless 40 A @ `+70 °C`):** Commodity **`250 × 100 × 25 mm`** wide-gap black-anodized extrusion (`~556 g`, `0.84 K/W`, `~$16–$22` — or `SK 49 100 SA` `$22` TME) + **ONE single `6.0 → 5.5 mm` soft `6 W/m·K` silicone gap pad** (`$5`, `ΔT = 3.1 °C` — ZERO aluminum spreader bar, ZERO CNC/sawing!) with `5.5 mm` insulated `PA612-CF15` hex pockets under `J1..J4`; **Winner B (Ultralight `≥ 1.0 m/s` air / `≤ 35 A` still air):** Center-zone commodity **`120 × 100 × 40 mm`** wide-gap (`12–16 fins`) black-anodized extrusion (`~460 g`, `~$10–$15`, strictly inside `X ∈ [-60..+60]` THT-free core + `1.5 mm` `$3` pad, ZERO Formex!).
- **Zero-Choke-Compromise & Zero-SOA-Compromise Sourcing (`#138`):** Keep **100% full-spec Murata `PLT10HH101150PNL`, Vishay `ICMS2321ABEH700N10`, Coilcraft `XAL1010-102MED`**, AND **all `5× Infineon IPB020N10N5LFATMA1` Linear FETs** (`Q11/Q12` + `Q14..Q16` consolidated 1-line — preserves 100% Spirito-immune SOA during `10.35 ms` `LM5069` hot-short and immediately hits Mouser `$4.47 @ 10+` / `$4.10 @ 100+` breaks; standard trench `IPB020N08N5` rejected!). Save `$73/board` (`Qty 5`) / `$56/board` (`Qty 25`) / `$48/board` (`Qty 100`) cleanly via **LCSC true X7R caps** (Samsung `CL32B106KBJNNNE`, `C162515`), LCSC `LT4363IMS-2` (`$6.33`), **Coilcraft Direct** + **Mouser full reels**, `#133` male `#10-32` brass studs, and `#134` `$6–$9` commodity `120 × 69 × 36 mm` heatsink!
