# 40 A Bus Converter — Composite-Airframe Standalone Heatsink & Max-Amp Bottleneck Ladder

**Document ID:** `EMF-ARCH-005`  
**Date:** 2026-12-08  
**Author:** Architecture, Datasheet & Avionics EMI Lead (`@researcher`)  
**Audited Hardware:** [`pcb/aircraft_40a_bus/gen_aircraft_40a_bus.py`](../../pcb/aircraft_40a_bus/gen_aircraft_40a_bus.py) (Locked `#73`: `212.0 × 86.0 × 1.6 mm`, 6L `[2,2,2,2,2,2]` oz ENIG) & [`BOM_40A_BUS.json`](BOM_40A_BUS.json)  
**Companion Docs:** [`ARCHITECTURE_40A_BUS.md`](ARCHITECTURE_40A_BUS.md) | [`CITATION.md`](CITATION.md)

---

## 1. Executive Answer: How Many Amps Can the Existing 40 A Hardware Push?

With **ZERO added MOSFETs, ZERO added chokes, and ZERO added capacitors** on the actual built `aircraft_40a_bus` PCB (`#73`), mounted onto a standalone extruded aluminum finned heatsink (**Fischer Elektronik `SK 49 100 SA`**, `0.85 K/W` natural convection / `0.35 K/W` at `1.5 m/s` light airflow, zero aluminum airframe shelf required for a composite aircraft):

| Operating Regime (28 V → 14 V, Zero Added Parts) | **As-Built Untouched** (eFuse `R48..R50 = 1.00 mΩ`) | **Hardware Thermal Ceiling** (Shunt-Resized Only, Same Silicon & Magnetics) | First Limiting Component |
|---|---|---|---|
| **Continuous — +70 °C Avionics Bay (Fanless Natural Conv., `DER-01` Full Derating)** | **45.5 A** (`~605 W`) | **45.5 A** (`~605 W`) | **`L1` / `L11//L12` (`ICMS2321ABEH700N10`)** hits `125 °C` (`-25 °C` margin to `150 °C` max) |
| **Continuous — +70 °C Avionics Bay (Hard Limit, Natural Conv. `0.85 K/W`)** | **48.5 A** (`~643 W`) | **49.5 A** (`~655 W`) | **As-built:** `U3` `LM5069` min trip (`48.5 A`); **Thermal:** `CD1..CD8` `EEH-ZA` hits `105 °C` max (`~49.5 A`) |
| **Continuous — +70 °C Avionics Bay (Light `1.5 m/s` Airflow, `0.35 K/W`)** | **48.5 A** (`~643 W`) | **53.5 A** (`~705 W`) | **As-built:** `U3` `LM5069` min trip (`48.5 A`); **Thermal:** `L1` `ICMS2321` hits `150 °C` (`53.5 A`) & `L2//L3` `PLT10HH` hits `13.7 A/choke` (`53.8 A`) |
| **Continuous — +25 °C Cabin / Bench (Fanless Natural Conv., `0.85 K/W`)** | **48.5 A** (`~645 W`) | **58.5 A** (`~768 W`, `DER-01`) / **59.0 A** (hard) | **As-built:** `U3` `LM5069` min trip (`48.5 A`); **Hardware:** `L2//L3` `PLT10HH` hits `15.0 A/choke` (`59.0 A`) & `L1` `ICMS2321` hits `125 °C` (`58.5 A`) |
| **Short-Term Burst — 60 s (from 40 A steady @ +70 °C bay)** | **48.5 A** guaranteed (`55.0 A` typ) | **60 A** (`~790 W`) | `L1` `ICMS2321` reaches `146.6 °C` (`< 150 °C` max); `BSC027` FETs `120.9 °C`; `SK 49` mass `792 J/K` rises only `+1.9 °C`! |
| **Short-Term Burst — 10 s (from 40 A steady @ +70 °C bay)** | **48.5 A** guaranteed (`55.0 A` typ; `~105 A` instant CB) | **75 A** (`~990 W`) | `BSC027N06LS5` local die hits `134.7 °C` (`+15 °C` to `150 °C`); `L1` `125.5 °C`; `L4` `XAL1010` at `39.4 A < 55 A` `Isat`! |

> **Headline Takeaway for the Owner:**
> - **Untouched off the assembly line:** The converter is rock-solid for **45.5 A continuous at +70 °C** (full `DER-01` avionics derating) and hits its guaranteed electronic soft-stop at **`48.5 A` min / `55.0 A` typical** (`LM5069` output eFuse) — delivering **40 A continuous with generous margin** and **zero hardware sweat**.
> - **On a +25 °C bench or cool cabin (shunt-tuned only, zero added parts):** The exact same silicon, 8 switching FETs, 32 flying caps, and 6L 2 oz copper effortlessly carry **`58–59 A` continuous (`~770 W`)** and **`75 A` 10-second bursts (`~1 kW`)**!

---

## 2. Verified Standalone Heatsink & Thermal Pad Selection (Composite Airframe — `#72`)

Because the experimental aircraft uses a **composite/non-aluminum airframe** (zero structural aluminum shelf cold plate), the 40 A board must reject **`23.6–25.5 W`** (out of **`28.7–30.7 W`** total loss at 40 A, typical vs. worst-case max silicon) purely into ambient avionics-bay air at **+70 °C**, while keeping all MOSFET junctions **≤ 120 °C (≥ 30 °C margin to 150 °C)** and `EEH-ZA` caps **< 105 °C**.

### 2.1 Recommended Primary Heatsink & Zero-CNC Thermal Interface Stack (`#103` / `#107` / `#108`)

| Role | Verified Manufacturer & MPN | Exact Dimensions & Mass | Verified Datasheet Thermal / Electrical Specs | Role in `cad/aircraft_40a_bus_enclosure/` |
|---|---|---|---|---|
| **Primary Extruded Finned Heatsink** | **Fischer Elektronik `SK 49 100 SA`** `[C19]` | **`250.0 (X) × 100.0 (Y) × 28.0 (Z) mm`** (`6.0 mm` flat base, `22.0 mm` fins along **short `100 mm` Y axis**, `~28` tapered fins @ `~9.1 mm` pitch, `~6.25 mm` air channels); **`880 g`** (`8.8 kg/m`, black anodized `EN AW-6060`) | **`R_th = 0.85–0.95 K/W`** natural convection (**`~0.35 K/W`** @ `1.5 m/s` airflow); $\varepsilon \approx 0.85$; $C_{\text{th}} = 792\text{ J/K}$ ($\tau = 673\text{ s}$) | Taps **ALL 6× `#4-40` `CHASSIS_RF` clamping screws (`H1..H6`)** inside its `250 × 100 mm` base (`24.5 mm` X / `12.5 mm` Y edge margin!), doubling as a **full-board bottom RF Faraday counterpoise** with a dedicated `#6-32`/`#8-32` RF ground-strap bolt on the aluminum flange! Elevated **`8.0 mm`** above the composite bulkhead by **3D-printed `PA612-CF15` integral cradle feet** (**ZERO CNC metal Z-brackets!**). |
| **Electrically Insulating Thermal Gap Pad** | **Qty 5–10:** **Henkel / Bergquist `GP5000S35-0.080-02-0816`** (`TGP 5000`, `8"×16"` yields 10 pads!) `[C20]`<br>**Qty 1 Single-Board Alt:** **T-Global `TG-A6200-100-100-2.0`** (`1168-TG-A6200-100-100-2.0-ND`, `$19.94` DigiKey!) `[C25]` | **`2.032 mm` (`0.080"`)** / `2.00 mm` uncompressed → compressed `20%` to **`1.60 mm`** (covers flat bottom zone `X=[45..166.5], Y=[12..74]`) | `GP5000S35`: **`5.0 W/m·K`**, **`> 5,000 VAC`**, fiberglass-reinforced, UL 94 V-0, `-60..+200 °C`<br>`TG-A6200`: **`6.2 W/m·K`**, **`10 kV/mm`** (`20 kV` @ `2 mm`), soft silicone | Sits strictly inside the THT-free bottom thermal zone `X=[45..166.5], Y=[12..74]`. |
| **Zero-CNC Flat-Bar Spreader** | Off-the-Shelf **`1/8"` × `2.5"` 6061-T6 Al Flat Bar** (`3.175 × 63.5 × 120.6 mm`, **`65.6 g`**, `~$3` McMaster — simple saw-cut + 4 drill holes!) | **`120.6 × 63.5 × 3.175 mm`** bolted flat to `SK 49 100 SA` center with thin thermal paste | `k = 167 W/m·K` (`< 0.05 °C` drop); **`3.175 mm` stock flat bar + `1.60 mm` compressed `2.0 mm` gap pad = `4.775 mm` (`3/16"` / `4.76 mm` exact standoff height — ZERO CNC milling!)** | Bridges the `4.76–5.00 mm` PCB standoff height under the flat power core while preserving `>= 2.0 mm` clearance + `Formex GK-17` (`>15 kV`) dielectric sheets under outer THT choke/stud tails! |
| **Zero-Hardware-Bloat `PA612-CF15` Integral Spacer Sleeves + `#4-40` Clamping Screws** | **Polymaker Fiberon `PA612-CF15`** `[C24]` + **6× `#4-40 × 1/2"` SS SHCS + internal-tooth lockwashers** (into `SK 49` base!) | Integral `4.76–5.00 mm` printed sleeves around existing **`3.2 mm` `H1..H6` holes** (free-fit `#4-40` `2.845 mm` major Ø with zero PCB reroute!) | `PA612-CF15`: `1.03 g/cm³`, HDT **`175 °C`** @ `0.45 MPa` / **`114 °C`** @ `1.8 MPa` (`+22..+83 °C` above `91.7 °C` max `SK 49` base!); steel `#4-40` screws + star washers give **`< 2 mΩ`** `CHASSIS_RF`-to-heatsink RF bond! | Eliminates 6 separate metal hex standoffs, 2 CNC Z-brackets (`-115 g`, `-$60`), and all brass heat-set inserts (lid uses 4× `#6-32` self-tapping screws into `PA612-CF15`)! |

### 2.1B Aircraft Weight Optimization Audit (`#107`: `SK 49 100 SA` vs. `SK 49 75 SA` vs. `SK 42 100 SA` vs. `HeatsinkUSA`)

| Candidate Heatsink | Envelope (`X × Y × Z mm`) | Mass (`g`) | Natural `R_th` (`K/W`) | `T_hs` @ 40 A / 70 °C Still Air (`25.5 W`) | Fits Built `H1..H6` (`±100.5 × ±37.5 mm`)? | Engineering Verdict (`#107`) |
|---|---|---:|---:|---:|---|---|
| **Fischer `SK 49 100 SA` *(PRIMARY)*** | `250 × 100 × 28` (`6 mm` base) | **`880 g`** | **`0.85–0.95`** | **`91.7 °C`** (`+13.3 °C` margin to `105 °C` caps!) | **YES** (`24.5 mm` X / `12.5 mm` Y tap margin!) | **KEEP AS ZERO-COMPROMISE BASELINE.** Real weight savings (`−170 to −200 g`) come from deleting CNC Z-brackets (`−115 g`), `PA612-CF15` lean shroud (`−50 g`), and `1/8"` flat bar (`−12 g`)! |
| **Fischer `SK 49 75 SA`** | `250 × 75 × 28` (`6 mm` base) | `660 g` (`−220 g`) | `1.15–1.25` *(NOT 0.90!)* | `99.3–101.9 °C` (`+3.1..+5.7 °C` margin — marginal!) | **NO — FAILS GEOMETRY!** `75.0 mm` Y length = **`0.0 mm` edge distance** at `H1..H6` (`Y = ±37.5 mm`)! | **REJECTED:** Cannot drill/tap `H1..H6` into a `0.0 mm` knife-edge, and cuts `EEH-ZA` thermal margin in half at 70 °C still air. |
| **Fischer `SK 42 100 SA`** | `200 × 100 × 25` (`4 mm` base) | `467 g` (`−413 g`) | `1.45` (`0.45` @ 1.5 m/s) | `107.0 °C` (**EXCEEDS `105 °C` caps!**) | **NO — FAILS X WIDTH!** `200 mm < 201 mm` `H1..H4` span (`±100.5 mm` overhangs!) | **REJECTED** for still-air & built `212 mm` PCB (`H1..H4` miss edge by `0.5 mm`). |
| **HeatsinkUSA `8.460" × 3.75"`** | `214.9 × 95.3 × 33.0` (`7.6 mm` base) | `731 g` (`−149 g`) | `~1.05` (raw mill $\varepsilon \approx 0.15$) | `~96.8 °C` (worse radiation cooling un-anodized!) | Tight (`6.95 mm` X / `10.1 mm` Y margin) | **REJECTED:** Un-anodized raw finish hurts natural radiation cooling `~20%`, taller (`33 mm`), non-stock US cut fee (`$28`). |
| *Optional Builder Saw-Trim of `SK 49 100 SA`* | *`228 × 90 × 28` (trimmed)* | *`722 g` (`−158 g`)* | *`~0.98`* | *`~95.0 °C` (`+10.0 °C` margin)* | *YES (`6.5 mm` X / `7.5 mm` Y tap margin!)* | *Optional DIY weight-trim tip for weight-obsessed experimental builders; keep unmodified off-the-shelf `SK 49 100 SA` as default zero-machining kit!* |

### 2.2 Thermal Verification at 40 A Continuous (+70 °C Composite Avionics Bay, Standalone `SK 49 100 SA`)

| Thermal Node | **40 A @ 70 °C Natural Conv. (`0.85 K/W`)** *(Typical / Worst-Max Si)* | **40 A @ 70 °C Light Air `1.5 m/s` (`0.35 K/W`)** | Max Rating | Margin @ 70 °C Natural (Worst-Max Si) |
|---|---|---|---|---|
| **Total System Loss (`P_tot` / `P_to_hs`)** | `28.7 W` (`23.6 W` to HS) / `30.7 W` (`25.5 W` to HS) | `28.4 W` / `30.1 W` | — | **Sys Eff = `95.0%` typ / `94.6%` max-Si** |
| **`SK 49 100 SA` Heatsink Base (`T_hs`)** | **`90.1 °C`** / **`91.7 °C`** | `78.2 °C` / `78.8 °C` | `105 °C` (`EEH-ZA` cap limit) | **`+13.3 °C`** |
| **8× `BSC027N06LS5` Switching FETs (`T_J`)** | **`101.5 °C`** / **`103.5 °C`** | `89.4 °C` / `90.2 °C` | **`150 °C`** (Target `≤ 120 °C`) | **`+46.5 °C`** to `150 °C` (**`+16.5 °C`** below `120 °C` target!) |
| **`U2` `LTC7820IUFD` Controller (`T_J`)** | `95.6 °C` / `97.2 °C` | `83.6 °C` / `84.2 °C` | `125 °C` | **`+27.8 °C`** |
| **`CD1..CD8` `EEH-ZA` Hybrid Polymer Caps** | `90.9 °C` / `92.5 °C` | `78.9 °C` / `79.5 °C` | `105 °C` | **`+12.5 °C`** |
| **`L1` / `L11//L12` `ICMS2321` CM Chokes** | **`111.1 °C`** (`+41.1 °C` self-rise @ `20.2 A`) | `111.0 °C` (lower w/ direct fin/body air) | `150 °C` | **`+38.9 °C`** |

---

## 3. Complete Per-Component Ampacity & Thermal Bottleneck Ladder (`gen_aircraft_40a_bus.py`)

Every single series component along the power path from `J1/J2` (`28V_IN`) through the 8-FET `LTC7820` core to `J3/J4` (`14V_OUT`), ranked from **tightest bottleneck (#1)** to **highest headroom (#13)**:

| Rank | RefDes & Built Part (`gen_aircraft_40a_bus.py`) | Path & Parallel Qty | Rating / Limit Basis (Verified Datasheet) | **Max Continuous `I_OUT` @ +70 °C** *(Natural `SK 49`)* | **Max Continuous `I_OUT` @ +25 °C** *(Natural `SK 49`)* | Notes / First-Order Bottleneck Behavior |
|---:|---|---|---|---:|---:|---|
| **#1 (Elec)** | **`U3` `LM5069MM-2` + `R48..R50`** (`3× WSL25123L000FEA18 = 1.00 mΩ`) | Output eFuse (`14 V`, `3×` 2 W shunts) | `V_CL = 48.5 mV min / 55.0 mV typ / 61.5 mV max` (`SNVS452G`); shunt `DER-01` 50% P (`3 W` of `6 W`) = `54.8 A` | **`48.5 A` min** (`55.0 A` typ) | **`48.5 A` min** (`55.0 A` typ) | **Hard electronic trip as-built!** Swapping `R48..R50` to `3× 2.5 mΩ` unlocks hardware headroom without adding parts. |
| **#2 (Therm)** | **`L1` (IN) & `L11 // L12` (OUT)** — **Vishay `ICMS2321ABEH700N10`** | `1×` IN (`I_in ≈ 0.506 I_out`), `2×` OUT (`0.50 I_out` ea) | `20 A @ +40 °C` rise, `30 A @ +100 °C` rise, `1.3 mΩ` max, `T_max = 150 °C` (`Doc #34675`) | **`45.5 A`** (`125 °C` `DER-01`) / **`53.5 A`** (`150 °C` abs) | **`58.5 A`** (`125 °C` `DER-01`) / **`64.5 A`** (`150 °C` abs) | **#1 true physical hardware bottleneck!** `L1` (1× IN) & `L11//L12` (2× OUT) share the exact same current density (`~0.50× I_out` per choke). |
| **#3 (Therm)** | **`CD1..CD8` `EEH-ZA1K330P` / `1H101P` + `SK 49 100 SA`** | Middlebrook damping caps on `SK 49` (`0.85 K/W` nat) | `EEH-ZA` `T_max = 105 °C` (10,000 h rating); tracks `T_hs + 1 °C` | **`49.5 A`** (nat `0.85 K/W`) / **`68 A`** (`1.5 m/s` air) | **`74 A`** (nat `0.85 K/W`) | Only limits in dead-still `+70 °C` natural convection; light `1.5 m/s` airflow completely removes this ceiling! |
| **#4 (Mag)** | **`L2 // L3` (IN) & `L7..L10` (OUT)** — **Murata `PLT10HH101150PNL`** | `2×` IN (`0.253 I_out` ea), `4×` OUT (`0.250 I_out` ea) | `15.0 A @ ≤ 65 °C`, linearly derated to **`13.7 A @ 70 °C`**, `0 A @ 125 °C` (`JEFL243B`) | **`53.8 A`** (IN) / **`54.8 A`** (OUT) | **`59.0 A`** (IN) / **`60.0 A`** (OUT) | **#1 hardware ceiling at +25 °C bench (`59 A`)!** Well-matched to `ICMS2321` (`#2`). |
| **#5 (Si)** | **`Q1..Q8` — 8× Infineon `BSC027N06LS5`** (`2×/leg` switching core) | Core (`I_rms/FET = I_out / 2√2`) | `3.9 mΩ max @ 4.5 V 25 °C` (`~5.4 mΩ @ 100 °C`), `T_Jmax = 150 °C`, `R_th,j-hs ≈ 6.5 K/W` | **`51.0 A`** (`125 °C` `DER-01`) / **`60.0 A`** (`150 °C` max) | **`68.5 A`** (`125 °C` `DER-01`) / **`76 A`** (`150 °C` max) | Core silicon has massive headroom (`64.5 A` @ `125 °C` even at `70 °C` with `1.5 m/s` air!). |
| **#6 (Cu)** | **6L `[2,2,2,2,2,2]` oz Copper Pours (`VIN_SC_PRE` neck vs buses)** | Narrowest `4.5 mm` 2-layer input neck; main buses `12–25 mm` 2–4 layers | IPC-2221B `ΔT = 20 °C` / `30 °C`: `VIN_SC_PRE` `23.9 A / 28.6 A` IN; `V14_OUT` `166 A` OUT! | **`47.9 A`** (`ΔT=20 °C` neck) / **`57.2 A`** (`ΔT=30 °C`) | **`57.2 A+`** (`ΔT=30 °C` neck); main buses **`> 97 A`** | Main 40 A output pours (`110–166 A` @ `20 °C` rise) are virtually unlimited; only the short `4.5 mm` `VIN_SC_PRE` stub (`X=[76..80.5]`) warms slightly above `50 A` out. |
| **#7 (Elec)** | **`U1` `LT4363HMS-2` + `R2 // R3`** (`2× 3.0 mΩ = 1.50 mΩ`, 4 W) | Input eFuse (`28 V` side) | `V_SNS = 45 mV min / 50 mV typ` (`4363fb`) → `30.0 A min / 33.3 A typ` IN | **`57.3 A` min** (`63.7 A` typ) | **`57.5 A` min** (`63.9 A` typ) | Cleanly coordinated above `LM5069` output eFuse (`48.5–55.0 A`). |
| **#8 (Cap)** | **`FL1..FL3` (IN) & `FL4..FL11` (OUT)** — **Murata `NFM31HK103R2A3L`** | `3×` IN (`30 A`), `8×` OUT (`80 A`) | `10 A @ ≤ 105 °C` each (`6 A @ 125 °C`, `JEMCPS-02916`) | **`58.5 A`** (IN `30 A`) / **`80.0 A`** (OUT) | **`58.8 A`** (IN `30 A`) / **`80.0 A`** (OUT) | Input 3× bulkhead (`30 A` @ `≤ 105 °C`) matches `PLT10HH` (`#4`). |
| **#9 (Mag)** | **`L4` (IN) & `L5 // L6` (OUT)** — **Coilcraft `XAL1010-102MED`** | `1×` IN, `2×` OUT (`1.0 µH`, `1.1 mΩ`) | `32 A @ +20 °C`, `43.5 A @ +40 °C`, `55 A Isat`, `T_max = 165 °C` | **`62.5 A`** (`+20 °C`) / **`84 A`** (`+40 °C`) | **`62.5 A`** (`+20 °C`) / **`84 A`** (`+40 °C`) | Saturation ceiling is `~105 A` out (`55 A` IN). Not a bottleneck! |
| **#10 (Elec)** | **`U2` `LTC7820` `ISENSE` (`R16 // R17 = 1.00 mΩ` + `100 Ω / 100 nF`)** | Core OCP (`VIN_SC_PRE → VIN_SC`) | `45–50 mV / 1.00 mΩ = 45–50 A` filtered input (`~71–86 A` out incl. ripple) | **`~71.6 A` min** (`~86 A` avg) | **`~72 A` min** (`~86 A` avg) | Safely above both `LM5069` & `LT4363` eFuses. |
| **#11 (Term)** | **`J1..J4` — Würth `74650195` M5 Blind-Thread REDCUBE** | Opposing-end bolted studs (`9×` PTH pins) | `85 A` rated @ `20 °C` (`-55..+150 °C`, `0.2 mΩ`), blind M5 thread | **`~75–85 A`** (cable-limited) | **`85.0 A`** | Zero bottom protrusion risk over `SK 49 100 SA` heatsink! |
| **#12 (Si)** | **`Q9/Q10` (`2× BSC040`), `Q11/Q12` (`2× IPB020`), `Q14..Q16` (`3× IPB020`)** | Input & output protection pass FETs | `2.0 mΩ` IN rev, `1.0 mΩ` IN surge, `0.67 mΩ` OUT eFuse (`T_Jmax = 150–175 °C`) | **`> 80 A`** (`T_J < 110 °C` @ 60 A) | **`> 95 A`** | Massive silicon & SOA margin. |
| **#13 (Cap)** | **`CF1..CF32` — 32× Murata `GRM32ER71H106KA12L`** (`C_FLY`) | Flying cap bank (`I_rms/cap = I_out / 32`) | `5 mΩ` ESR/cap → at `80 A`, only `2.5 A/cap` (`31 mW`, `< 1.3 °C` rise!) | **`> 85 A`** (thermal) | **`> 95 A`** (thermal) | Output voltage droop (`R_eq ≈ 8.2 mΩ` → `0.66 V` @ 80 A) is minor compared to chokes. |

---

## 4. What Single Upgrade Unlocks 55–60 A Continuous at +70 °C? (For Future Reference)

Because `#2` (`ICMS2321` CM chokes), `#3` (`EEH-ZA` + still-air heatsink), `#4` (`PLT10HH` CM chokes), and `#1` (`LM5069` sense shunts) are so tightly balanced between **`45.5 A` and `54 A`** at `+70 °C`, the board is **extraordinarily well-balanced** — zero parts are wildly under-sized!
- **To run `50 A` continuous (`~660 W`) at `+70 °C` with ZERO PCB changes:** Add **`1.5 m/s` light avionics cooling airflow** (drops `SK 49` to `0.35 K/W`, drops `EEH-ZA` from `106 °C` → `85 °C`, drops `BSC027` FETs from `124 °C` → `102 °C`) and change ONLY the 3 output sense resistors `R48..R50` from `3.0 mΩ` to `2.5 mΩ` (`58 A` min / `66 A` typ `LM5069` trip). `L1` (`ICMS2321`) runs at `~138 °C` (`12 °C` under its `150 °C` rating; cooler with direct airflow across its body!).
- **Above `55 A` continuous at `+70 °C`:** Requires adding a 2nd parallel input `ICMS2321`, 1 extra input `PLT10HH` + `NFM31HK`, and wider `VIN_SC_PRE` copper — confirming **`40 A` continuous (`45.5 A` `DER-01` / `48.5 A` untouched limit)** is the exact sweet spot of this hardware!
