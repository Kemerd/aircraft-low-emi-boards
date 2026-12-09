# Avionics Anti-EMF PWM Motor Amplifier Enclosure Rev B Specification (Half-Height `28 mm` `PA612-CF15` • `6/6` `#6-32` Studs • Folded `F3`/`F4`)

**Assembly ID:** `pwm_amp_anti_emf_enclosure`  
**Target PCB:** [`pcb/pwm_amp_anti_emf/`](../../pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py) (`150.0 × 70.0 × 1.6 mm` Rev B, 4L `[2,1,1,2]` oz, `6/6` bolted `#6-32` Keystone `8191` studs, 90°-folded `F3`/`F4` `RKEF500` PTCs over Kapton-taped `SH1` -> `11.2 mm` max Z, `< 0.75 W` FET loss — zero heatsink needed!, locked `#226`)  
**CAD Builder:** [`cad/pwm_amp_anti_emf_enclosure/build_pwm_amp_anti_emf_enclosure.py`](../../cad/pwm_amp_anti_emf_enclosure/build_pwm_amp_anti_emf_enclosure.py)  
**Hangar Print, Assembly & Wiring Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `50` parts, **height slashed `-37.5%` (`44.8 -> 28.0 mm`!)**, **fleet-unified `#6-32 × 1"` lid screws & `Phillips #2` + `11/32"` tools ONLY** (ZERO CNC machining, ZERO heatsink, ZERO brass heat-set inserts, ZERO loose PCB spacers, ZERO Phillips `#1`, ZERO Allen/hex keys!), **`~78.8 g` (`~3.6 h`)** sliced `PA612-CF15` (`93.43 g` 100%-solid CAD upper bound), **`~228 g` (`8.0 oz`)** sliced / **`242.3 g` (`8.5 oz`)** solid flight-ready total, **`0 / 1,225`** strict B-Rep clashes (`nihil render --clash`: `clash: none among 50 parts`), **`0`** tool-access hits across all `6/6` studs + `4` lid screws + `4` airframe mounts, **`0.00 mm²`** structural overhang (`min_wall = 2.00 / 1.82 mm`, `0` thin / `2,770` rays), `nihil guide build --check` **`21 steps, 50 paths cast, 0 problems`**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (Half-Height `28 mm`, `6/6` Barrier Cells & `H1` RF Lug) | 3D Clash-Check Verification (`0 / 1,225` Clashes) |
|---|---|
| ![Anti-EMF PWM Amp Hero](enclosure_pwm_iso_hero.png) | ![Anti-EMF PWM Amp Clash Check](enclosure_pwm_clash_check.png) |

| Top Plan — Engraved Roof, Solid Bumper Pad & `6/6` `#6-32` Bays | Underside View — Per-Stud `±X` Lacing Lips & `±Y` `#8-32` Studs |
|---|---|
| ![Anti-EMF PWM Amp Top Vents](enclosure_pwm_top_vents.png) | ![Anti-EMF PWM Amp Bottom Mounts](enclosure_pwm_bottom_mounts.png) |

![Anti-EMF PWM Amp Dimensioned Engineering & Exploded Sheet](enclosure_pwm_engineering_sheet.png)

---

## 2. Half-Height Folded-PTC Retention, `6/6` Barrier-Strip & Zero-Allen-Key Architecture

1. **Half-Height `28.0 mm` Envelope (`-37.5%` Shorter vs. Rev A!) with Folded `F3`/`F4` `RKEF500` PTCs & Soft Silicone Lid Bumper (ZERO Rigid Clamping!):**
   - Board #5 Rev B folds both `Littelfuse RKEF500` PTC wafers (`F3`/`F4`) **90° horizontally (`-X`) over Kapton-taped `SH1`** (`5.08 mm` shield + `0.07 mm` `3M 5413` amber Kapton strip = `5.15 mm`), hovering with a **`1.65 mm` open air gap** (`Z = 6.8..9.8 mm` nom / `10.9 mm` worst-case max above PCB), cutting overall enclosure height from `44.8 mm` down to **`28.0 mm`** (`-16.8 mm`)!
   - Polymeric PTC fuses expand slightly in thickness (`+0.3–0.5 mm`) during a fault trip and **MUST NEVER be rigidly clamped**. `vented_lid` provides **`4.10 mm` rigid `PA612-CF15` ceiling clearance** even at `10.9 mm` worst-case PTC tolerance (`5.20 mm` nominal), with a dedicated **solid inner-roof PSA landing patch** directly above `F3`/`F4` carrying a **`3.5 mm` (`~1/8"`) ultra-soft `<= 20 Shore 00` open-cell silicone foam anti-vibration bumper** (Rogers BISCO `HT-870`, `25.8 × 51.0 mm`, `1.47 g`, `1.66 mm` modeled nominal free gap — zero rigid compression!).
   - Both the `3M 5413` amber Kapton strip (`kapton_shield_tape`) and the soft silicone foam bumper (`silicone_ptc_bumper`) are explicitly modeled 3D parts verified in Nihil's automatic assembly guide (`Step 5: kapton_shield_tape -> Steps 6–7: F3/F4 -> Step 14: silicone_ptc_bumper on vented_lid -> Step 15: vented_lid`).
2. **`6/6` Individual Open-Top `#6-32` Barrier-Strip Terminal Cells (Lid Stays ON!):**
   - **`-X` Input Bank (`4` Cells, `12.40 mm` Uniform Pitch):** Houses `J4 (PWR+)`, `J5 (PWR-)`, `J2 (SIG1)`, and `J6 (SIG2)` — all unified bolted `Keystone 8191` `#6-32` studs centered inside four symmetric **`10.20 mm (Y) × 16.5 mm (X)`** open-top barrier cells separated by three **`2.20 mm`** `PA612-CF15` dielectric fins! Eliminates the Rev A rising-cage `J2` block and its `-X` wall notch completely.
   - **`+X` Motor Output Bank (`2` Cells, `28.00 mm` Pitch):** Houses `J1 (OUT1)` and `J3 (OUT2)` `Keystone 8191` `#6-32` studs inside two **`20.50 mm`** barrier cells separated by a `3.00 mm` central dielectric fin.
   - All `6/6` terminal screws stay recessed **`2.71 mm`** below `Z_TOP`, accept a straight-down **`Phillips #2` screwdriver (`Ø7.5 mm` OD) WITH `vented_lid` INSTALLED**, and exit above integrated `±X` per-stud strain-relief lacing lips (`4` slots on `-X` + `2` slots on `+X` directly below every stud!).
3. **`H1` `+Y` Copper `CHASSIS_RF` Ground-Strap Lug & Engraved `0.40 mm` Roof Legends:**
   - A tinned copper `#6` ring lug bolts onto bare `H1 (-69.5, +29.5)` and exits straight out a molded `+Y` wall notch (`13.0 mm` clear of the `-X/+Y` mounting ear!) for a `<= 4"` flat copper RF ground braid.
   - Globally Shapely-unified `0.40 mm` planar MIL-STD vector legends on the `2.40 mm` roof (`2.00 mm` solid roof underneath -> `0` thin rays!) clearly mark **`ANTI-EMF PWM AMP 12-30V 5A`**, **`REV B`**, **`PWR+`**, **`PWR-`**, **`SIG1`**, **`SIG2`**, **`OUT1`**, **`OUT2`**, and **`RF`**.
4. **Fleet-Unified Hardware (`Phillips #2` + `11/32"` ONLY — Zero Allen Keys, Zero Phillips `#1`!):**
   - `4× #6-32 × 3/8"` Phillips #2 pan + `#6` narrow SS washers into integral `PA612-CF15` corner bosses (`6.75 mm` bite; `4.40 mm` under THT pins & `5.30 mm` under bottom `SOT-23`!).
   - **`4× #6-32 × 1"` Phillips #2 pan self-tap lid screws** (`13.80 mm = 3.94× D` bite — **now unified with Enclosures #1, #2, and #5!** Eliminates the one-off `#6-32 × 1-1/2"` SKU!).
   - `4× #8-32 × 3/4"` captive SS hex airframe studs + `#8` washers + `#8-32` Nylocs on `±Y` mounting ears (`92.0 × 92.0 mm` square pattern — **same SKU as 10 A & 6-Ch Filter!**).

---

## 3. Standardized Fleet Polymer Selection (`PA612-CF15`)

| Role | Filament (`catalog_id`) | UL 94 Rating | HDT (`1.8 / 0.45 MPa`) | Flex Strength | Verdict |
|---|---|---|---:|---:|---|
| **Primary (Fleet Standard)** | **Polymaker Fiberon `PA612-CF15`** (`polymaker-fiberon-pa612-cf15`) | HB @ `1.5 mm` | **`114 °C / 175 °C`** | **`138.0 MPa`** | **SELECTED** — Easily handles `+70 °C` avionics bay + tripped PTC warmth (`>10¹² Ω` static-dissipative). |
| **UL 94 V-0 Alternate** | **Bambu Lab PC FR** (`bambu-lab-bambu-filament-pc-fr`) | **V-0** (`70 °C` aged) | `108 °C / 113 °C` | `94 MPa` | **APPROVED V-0 ALTERNATE** — Direct drop-in. |
| **Aerospace Fuel/Temp Upgrade** | **Polymaker Fiberon `PPS-GF20`** (`polymaker-fiberon-pps-gf20`) | **V-0** @ `1.5 mm` | **`125.8 °C / 236.3 °C`** | `118 MPa` | **APPROVED UPGRADE** — Skydrol/fuel immune. |

---

## 4. Dimensions, Mass Breakdown & Live Verification Summary

Every figure below is read directly from [`pwm_amp_anti_emf_enclosure_cad.json`](../../cad/pwm_amp_anti_emf_enclosure/out/pwm_amp_anti_emf_enclosure_cad.json) and [`parts.json`](../../cad/pwm_amp_anti_emf_enclosure/out/parts.json):

| Parameter | Verified Value | Notes / Limit |
|---|---:|---|
| **Core Shroud Envelope** | **`156.0 × 76.0 × 28.0 mm`** | **`-16.8 mm` (`-37.5%`) shorter than Rev A!** `2.0 mm` walls + `2.4 mm` engraved roof |
| **Overall Footprint (w/ Ears & Ledges)** | **`169.4 × 106.0 × 28.0 mm`** | `44.45 mm` total Z including `16.45 mm` captive `#8-32` stud drop below `Z = 0` |
| **Airframe `#8-32` Mounting Pattern** | **`92.0 × 92.0 mm`** | `4×` captive `#8-32 × 3/4"` SS hex studs + `#8` washers + `#8-32` Nylocs on `±Y` flanks |
| **Printed `PA612-CF15` (`2` STLs)** | **`~78.8 g` sliced / `93.43 g` solid** | `base_tray` (`~43.8 g` / `56.19 g`) + `vented_lid` (`~35.0 g` / `37.24 g`) @ `4–5` walls + `25–35%` Gyroid (`~3.6 h`) |
| **DIY Self-Print Cost (`PA612-CF15` + Power)** | **`~$8.75` (1 kg) / `~$9.54` (500 g)** | `$0.11/g` (1 kg) or `$0.12/g` (500 g) Polymaker Fiberon spool + `140 W × 3.6 h × $0.16/kWh` (`$0.08`) |
| **Soft Silicone Lid Bumper (`HT-870`)** | **`1.47 g`** | `25.8 × 51.0 × 3.5 mm` `<= 20 Shore 00` open-cell silicone sponge adhered inside lid roof |
| **SAE Hardware & `H1` Copper RF Lug** | **`48.60 g`** | `4×` `#6-32` PCB + `4×` `#6-32×1"` lid + `4×` `#8-32` airframe + `6×` terminal screws + copper lug |
| **Populated Anti-EMF PWM Rev B PCBA** | **`98.84 g`** | `150 × 70 × 1.6 mm` + `BMI-S-230` + Kapton + folded `F3/F4` + `L1/L2/L3/L6` + `C1` + `6×` Keystone `8191` |
| **Total Flight-Ready Unit Mass** | **`~228 g` sliced / `242.3 g` solid** | **`8.0 oz` sliced (`8.5 oz` solid)** · CG `[-5.55, +0.75, +11.66] mm` |
| **3D B-Rep Interference Audit** | **`0 / 1,225` clashes** | **PASS** across all `50` solid parts (`nihil render --clash`: `clash: none among 50 parts`) |
| **Tool Access (3D Sweep)** | **`0` hits** | **PASS** — `Phillips #2` on ALL `6/6` studs w/ lid ON + `4` lid screws; `11/32"` on `4` ears |
| **Folded-PTC & Soft Bumper Margins** | **`1.65 / 4.10 / 1.66 mm`** | `1.65 mm` above Kapton `SH1`, `4.10 mm` rigid ceiling @ `10.9 mm` max, `1.66 mm` soft bumper gap |
| **Under-Board & Terminal Clearances** | **`4.40 / 5.30 / 2.71 mm`** | `4.40 mm` under THT pins, `5.30 mm` under SMD, `4.80 mm` `C1` room, `2.71 mm` screw recess |
| **IP2X Chimney Ventilation** | **`1,229.4 mm²`** | Roof `700.8` + `40°` side louvers `164.6` + lower intake `364.0 mm²` (`<= 2.8 mm` IP2X) |
| **FDM Support-Free Printability** | **`0.00 mm²` structural overhang** | Watertight `2/2`; `min_wall = 2.00 / 1.82 mm` (`0` thin / `2,770` rays) |
| **`PA612-CF15` `0.6%` Shrinkage Fits** | **`1.20 mm` / `2.00 mm`** | Required `1.112 mm` (`lid/base`) & `1.100 mm` (`base/PCB`) — **PASS** |
| **Nihil Assembly Guide (`--check`)** | **`21 steps, 50 paths, 0 problems`** | `0` forced paths — auto-orders Kapton -> folded `F3`/`F4` -> lid bumper -> lid! |
