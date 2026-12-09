# Avionics Anti-EMF PWM Motor Amplifier Enclosure Specification (`PA612-CF15` • `29 mm` PTC Free-Expansion • Zero Allen Keys)

**Assembly ID:** `pwm_amp_anti_emf_enclosure`  
**Target PCB:** [`pcb/pwm_amp_anti_emf/`](../../pcb/pwm_amp_anti_emf/gen_pwm_amp_anti_emf.py) (`150.0 × 64.0 × 1.6 mm`, 4L `[2,1,1,2]` oz, `4× 60 V` PTCs, `< 0.75 W` FET loss — zero heatsink needed!, locked `#166` & `#170`)  
**CAD Builder:** [`cad/pwm_amp_anti_emf_enclosure/build_pwm_amp_anti_emf_enclosure.py`](../../cad/pwm_amp_anti_emf_enclosure/build_pwm_amp_anti_emf_enclosure.py)  
**Hangar Print, Assembly & Wiring Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `45` parts, **ZERO CNC machining, ZERO heatsink, ZERO brass heat-set inserts, ZERO loose PCB spacers, ZERO Allen/hex keys**, **`~91 g`** sliced `PA612-CF15` (`106.18 g` 100%-solid CAD upper bound), **`~232 g` (`8.2 oz`)** sliced / **`247.2 g` (`8.7 oz`)** solid flight-ready total, **`0 / 990`** strict B-Rep clashes (`nihil render --clash`: `clash: none among 45 parts`), **`0`** tool-access hits across all `5` terminals + `4` lid screws + `4` airframe mounts, **`0.00 mm²`** structural overhang (`min_wall = 2.00 / 1.97 mm`, `0` thin / `2,775` rays), `nihil guide build --check` **`18 steps, 44 paths cast, 0 problems`**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (PTC-Safe Shroud, Twin Louvers & `H1` RF Lug) | 3D Clash-Check Verification (`0 / 990` Clashes) |
|---|---|
| ![Anti-EMF PWM Amp Hero](enclosure_pwm_iso_hero.png) | ![Anti-EMF PWM Amp Clash Check](enclosure_pwm_clash_check.png) |

| Top Plan — Engraved Roof, IP2X Exhaust & Shrouded Bays | Underside View — `±X` Lacing Lips & `±Y` `#8-32` Captive Studs |
|---|---|
| ![Anti-EMF PWM Amp Top Vents](enclosure_pwm_top_vents.png) | ![Anti-EMF PWM Amp Bottom Mounts](enclosure_pwm_bottom_mounts.png) |

![Anti-EMF PWM Amp Dimensioned Engineering & Exploded Sheet](enclosure_pwm_engineering_sheet.png)

---

## 2. PTC Free-Expansion, Shrouded Terminal & Zero-Allen-Key Architecture

1. **Free-Expansion Clearance for Both `29.0 mm` Littelfuse `RKEF500` Radial PTC Fuses (`F3` & `F4`):**
   - Polymeric PTC resettable fuses physically expand when tripping under a motor short-circuit (`24 V -> 64 mA` clamp!) and MUST NEVER touch a lid wall or potting compound.
   - `vented_lid`'s `Z_LID_INNER = 42.40 mm` roof provides **`2.80 mm` vertical free-expansion air gap** directly above `F3`/`F4` (`39.60 mm` tip) and **`6.05 mm` radial free-expansion air gap** to the `±Y` sidewalls — backed by overhead `2.4 × 16.6 mm` IP2X exhaust slots and twin rows of `40°` pointed diamond side louvers (`1,522.7 mm²` total IP2X open chimney area!).
2. **Shrouded Open-Top Input (`-X`) & Motor Output (`+X`) Terminal Bays (Lid Stays ON!):**
   - **`-X` Input Bay:** Houses `J4` (`PWR+` universal `12–30 V` Keystone `8191`), `J5` (`PWR-` Keystone `8191`), and `J2` (`SIG1/2` `9–28 V` Garmin GSA 28-compatible 2-pos `5.0 mm` Würth `691137710002` terminal block). A solid `2.0 mm` dielectric barrier fin separates `J4 (PWR+)` from `J5 (PWR-)`, while `base_tray` provides a dedicated `-X` wire-entry U-notch right at `J2` (`Y ∈ [-22..-10]`) so `22 AWG` twisted control leads enter horizontally!
   - **`+X` Motor Output Bay:** Houses `J1` (`OUT1`) and `J3` (`OUT2`) Keystone `8191` `#6-32` studs separated by a `3.0 mm` central dielectric divider wall.
   - All `5` terminal positions accept straight-down `Phillips #2` (`J1/J3/J4/J5`) and `Phillips #1` / slotted (`J2`) screwdrivers **WITH `vented_lid` INSTALLED**, flanked below by integrated `±X` 3-slot strain-relief cable-lacing lips.
3. **`H1` `+Y` Copper `CHASSIS_RF` Ground-Strap Lug & Engraved `0.40 mm` Roof Legends:**
   - A tinned copper `#6` ring lug bolts directly onto bare `H1 (-69.5, +26.5)` and exits straight out a molded `+Y` wall notch (`16.5 mm` clear of the `-X/+Y` mounting ear!) for a `<= 4"` flat braided copper RF ground strap to the airframe avionics ground bus.
   - `0.40 mm` planar MIL-STD vector legends on the `2.40 mm` roof (`2.00 mm` solid roof underneath -> `0` thin rays!) clearly mark **`ANTI-EMF PWM AMP 12-30V 5A`**, **`PWR+`**, **`PWR-`**, **`SIG1/2`**, **`OUT1`**, **`OUT2`**, and **`RF`**.
4. **Zero-Allen-Key Fleet Hardware (`Phillips #1/#2` + `11/32"` ONLY):**
   - `4× #6-32 × 3/8"` Phillips #2 pan + `#6` narrow SS washers into integral `PA612-CF15` corner bosses (`6.75 mm` bite; `4.40 mm` clear air beneath THT pins & `5.30 mm` beneath bottom `SOT-23`!).
   - `4× #6-32 × 1-1/2"` Phillips #2 pan self-tap lid screws (`9.68 mm = 2.76× D` bite).
   - `4× #8-32 × 3/4"` captive SS hex airframe studs + `#8` washers + `#8-32` Nylocs on `±Y` mounting ears (`92.0 × 86.0 mm` pattern — **same SKU as 10 A & 6-Ch Filter!**).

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
| **Core Shroud Envelope** | **`156.0 × 70.0 × 44.8 mm`** | Lean `2.0 mm` walls + `2.4 mm` engraved roof clearing `29.0 mm` `RKEF500` PTCs |
| **Overall Footprint (w/ Ears & Ledges)** | **`169.4 × 100.0 × 44.8 mm`** | `61.25 mm` total Z including `16.45 mm` captive `#8-32` stud drop below `Z = 0` |
| **Airframe `#8-32` Mounting Pattern** | **`92.0 × 86.0 mm`** | `4×` captive `#8-32 × 3/4"` SS hex studs + `#8` washers + `#8-32` Nylocs on `±Y` flanks |
| **Printed `PA612-CF15` (`2` STLs)** | **`~91 g` sliced / `106.18 g` solid** | `base_tray` (`~41 g` / `53.10 g`) + `vented_lid` (`~50 g` / `53.08 g`) @ `4–5` walls + `25–35%` Gyroid |
| **SAE Hardware & `H1` Copper RF Lug** | **`50.74 g`** | `4×` `#6-32` PCB + `4×` `#6-32×1-1/2"` lid + `4×` `#8-32` airframe + `4×` terminal screws + copper lug |
| **Populated Anti-EMF PWM PCBA (Ref.)** | **`90.28 g`** | `150 × 64 × 1.6 mm` + `BMI-S-230` + `F3/F4` `RKEF500` + `L1/L2/L3/L6` + `C1` + `J1..J5` |
| **Total Flight-Ready Unit Mass** | **`~232 g` sliced / `247.2 g` solid** | **`8.2 oz` sliced (`8.7 oz` solid)** · CG `[-0.59, +0.99, +15.64] mm` |
| **3D B-Rep Interference Audit** | **`0 / 990` clashes** | **PASS** across all `45` solid parts (`nihil render --clash`: `clash: none among 45 parts`) |
| **Tool Access (3D Sweep)** | **`0` hits** | **PASS** — `Phillips #2` on `J1/J3/J4/J5` & lid, `Phillips #1` on `J2` w/ lid ON, `11/32"` on ears |
| **PTC Free-Expansion Clearance** | **`2.80 mm` top / `6.05 mm` radial** | **PASS** (`>= 2.0 mm` required around `F3/F4` `RKEF500` wafers — zero lid contact!) |
| **Under-Board Clearances** | **`4.40 mm` THT / `5.30 mm` SMD** | **PASS** (`>= 3.0 mm` required beneath `2.0 mm` THT pins & `1.1 mm` bottom `SOT-23`) |
| **IP2X Chimney Ventilation** | **`1,522.7 mm²`** | Roof `876.5` + twin `40°` side louvers `282.2` + lower intake `364.0 mm²` (`<= 2.8 mm` IP2X) |
| **FDM Support-Free Printability** | **`0.00 mm²` structural overhang** | Watertight `2/2`; `min_wall = 2.00 / 1.97 mm` (`0` thin / `2,775` rays) |
| **`PA612-CF15` `0.6%` Shrinkage Fits** | **`1.20 mm` / `2.00 mm`** | Required `1.112 mm` (`lid/base`) & `1.100 mm` (`base/PCB`) — **PASS** |
| **Nihil Assembly Guide (`--check`)** | **`18 steps, 44 paths, 0 problems`** | `0` forced paths — exit 0 |
