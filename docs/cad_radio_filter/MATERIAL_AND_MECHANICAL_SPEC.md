# 6-Channel Avionics RF Firewall Enclosure Rev B Specification (Slim `110 mm` `PA612-CF15` • 24 `#6-32` Barrier Bays • Zero Allen Keys)

**Assembly ID:** `aircraft_radio_filter_enclosure`  
**Target PCB:** [`pcb/aircraft_radio_filter/`](../../pcb/aircraft_radio_filter/gen_aircraft_radio_filter.py) (`96.0 × 168.0 × 1.6 mm` narrowed Rev B `-24 mm`, 4L `[2,1,1,2]` oz Lead-Free HASL, `+40.8 dB` VHF COM retune, locked `#220`/`#221` AUDIT PASS)  
**CAD Builder:** [`cad/aircraft_radio_filter_enclosure/build_aircraft_radio_filter_enclosure.py`](../../cad/aircraft_radio_filter_enclosure/build_aircraft_radio_filter_enclosure.py)  
**Hangar Print, Assembly & Wiring Guide:** [`BUILD_GUIDE.md`](BUILD_GUIDE.md)  
**Verification Status:** **PASS** — `107` parts, **overall width shrunk `-29.4 mm` (`139.4 -> 110.0 mm` / `4.33 in`!)**, **ZERO CNC machining, ZERO brass heat-set inserts, ZERO loose PCB spacers, ZERO Allen/hex keys**, **`~110.4 g` (`~5.0 h`)** sliced `PA612-CF15` (`130.86 g` 100%-solid CAD upper bound), **`~505 g` (`1.11 lb`)** sliced / **`525.2 g` (`1.16 lb`)** solid flight-ready total, **`0 / 5,671`** strict B-Rep clashes (`nihil render --clash`: `clash: none among 107 parts`), **`0`** tool-access hits across all `25` studs + `4` lid screws + `4` airframe mounts, **`0.00 mm²`** structural overhang (`min_wall = 2.00 / 1.96 mm`, `0` thin / `2,741` rays), `nihil guide build --check` **`55 steps, 106 paths cast, 0 problems`**

---

## 1. Visual Verification Renders

| 3/4 Isometric Hero (24 Barrier Bays, `J100` RF Bay & Engraved Roof) | 3D Clash-Check Verification (`0 / 5,671` Clashes) |
|---|---|
| ![6-Ch RF Firewall Hero](enclosure_radio_filter_iso_hero.png) | ![6-Ch RF Firewall Clash Check](enclosure_radio_filter_clash_check.png) |

| Top Plan — Engraved `CH1..CH6`, `+ / -`, `BUS IN` / `RADIO OUT` & `J100` | Underside View — `±X` 6-Ch Lacing Ledges & `±Y` `#8-32` Captive Studs |
|---|---|
| ![6-Ch RF Firewall Top Labels](enclosure_radio_filter_top_labels.png) | ![6-Ch RF Firewall Bottom Mounts](enclosure_radio_filter_bottom_mounts.png) |

![6-Ch RF Firewall Dimensioned Engineering & Exploded Sheet](enclosure_radio_filter_engineering_sheet.png)

---

## 2. Barrier-Strip Terminal, Engraved Roof & Zero-Allen-Key Architecture

Engineered specifically for wiring a full Garmin GTN 650 / GTR 205 / GTX 345 / GPS 175 experimental-aircraft avionics stack inside a tight cockpit avionics bay with zero risk of shorting adjacent power/return studs:

1. **Ultra-Slim `110.0 mm` (`-29.4 mm` / `-1.16 in` Narrower!) Architecture with 24 Isolated Open-Top `#6-32` Barrier-Strip Cells:**
   - Matching the narrowed `96.0 × 168.0 mm` Rev B PCB (`-24.0 mm`), Rev B tucks all `4× #6-32 × 1"` corner lid pilasters flush onto the `±Y` ends `(±46.5, ±89.2)` (`0.0 mm` added X width!) and streamlines the `±X` 6-channel cable-lacing rails to `4.0 mm/side` (`2.0 mm` tie slot + `2.0 mm` outer bar), dropping overall enclosure width from `139.4 mm` down to **`110.0 mm`** (`102.0 mm` core shroud!).
   - Every single `Keystone 8191` `#6-32` brass terminal (`X = ±42.6 mm`) sits centered inside its own **`10.0–10.3 mm (Y) × 14.8 mm (X)`** open-top cell separated by solid **`2.0 mm` (intra-channel `+`/`-`)** and **`2.2 mm` (inter-channel `CHk`/`CHk+1`)** `PA612-CF15` dielectric barrier fins (`Z = 16.42 .. 28.60 mm`).
   - All `24` `#6-32` binding screws accept a straight-down **`Phillips #2` screwdriver (`Ø7.5 mm` OD) WITH `vented_lid` INSTALLED** while keeping every screw head safely recessed **`3.33 mm`** below the roof plane.
   - `base_tray`'s split plane (`Z = 16.40 mm`) sits **`5.38 mm` below** the Keystone `8191` ring-lug seating plane (`Z = 21.78 mm`), allowing `14–16 AWG` insulated `#6` PIDG ring-lug harnesses to exit straight out `±X` directly above the **integrated `±X` 6-channel strain-relief cable-lacing rails** (`12` vertical tie slots per side — one directly below every single stud!).
2. **Dedicated `-Y` `J100` `CHASSIS_RF` Flat Copper Ground-Braid Bay:**
   - A wide **`14.4 × 13.2 mm`** open-top bay centered on **`J100 (-21.3, -78.8)`** opens cleanly out the `-Y` wall between the two `-Y` `#8-32` airframe ears (`15.7 mm` clear to left ear!), enabling straight-down `Phillips #2` torquing WITH `vented_lid` ON and a wide straight exit for a `1/4"`–`3/8"` flat tinned-copper RF ground braid (`<= 4"` per the Composite Grounding Playbook!).
3. **Crisp `0.40 mm` Bed-Face Engraved Roof Wiring Legend (`2.00 mm` Solid Roof Underneath!):**
   - Globally Shapely-unified straight-stroke MIL-STD vector legends (`0.68 mm` uniform stroke width, `0.40 mm` = `2` layers deep on the `2.40 mm` inverted build-plate roof -> **`2.00 mm` solid roof beneath every letter!**) permanently label **`BUS IN`**, **`6-CH RF`**, **`RADIO OUT`**, **`CH1 COM1 10A`** through **`CH6 AUX 8A`**, **`+` / `-`** polarity markers beside all `24` bays, and **`<- J100 RF GND`**. Wipe white paint marker across the recessed letters on black `PA612-CF15` for instant Mil-Spec panel contrast!
4. **Zero-Insert, Zero-Allen-Key Fleet Hardware (`Phillips #2` + `11/32"` ONLY):**
   - `6× #6-32 × 3/8"` Phillips #2 pan + `#6` narrow SS washers self-tap directly into `6` integral `PA612-CF15` bosses (`H1..H6`, `6.75 mm` bite; `4.88 mm` under-board clearance beneath `1.52 mm` Keystone THT legs and `5.50 mm` beneath bottom `0603` Y-caps!).
   - `4× #6-32 × 1"` Phillips #2 pan self-tap lid screws tucked flush on `±Y` corners (`13.18 mm = 3.76× D` bite — **same SKU as 10 A, 40 A & Rev B PWM Amp!**).
   - `4× #8-32 × 3/4"` captive SS hex airframe studs + `#8` washers + `#8-32` Nylocs on `±Y` mounting ears (`88.0 × 202.0 mm` pattern, `100%` clear of all `24` `±X` wires & `J100` braid — **same SKU as 10 A & PWM Amp!**).

---

## 3. Standardized Fleet Polymer Selection (`PA612-CF15`)

| Role | Filament (`catalog_id`) | UL 94 Rating | HDT (`1.8 / 0.45 MPa`) | Flex Strength | Verdict |
|---|---|---|---:|---:|---|
| **Primary (Fleet Standard)** | **Polymaker Fiberon `PA612-CF15`** (`polymaker-fiberon-pa612-cf15`) | HB @ `1.5 mm` | **`114 °C / 175 °C`** | **`138.0 MPa`** | **SELECTED** — Rigid barrier fins, `>10¹² Ω` static-dissipative, high HDT for `+70 °C` avionics bays, crisp recessed engraving. |
| **UL 94 V-0 Alternate** | **Bambu Lab PC FR** (`bambu-lab-bambu-filament-pc-fr`) | **V-0** (`70 °C` aged) | `108 °C / 113 °C` | `94 MPa` | **APPROVED V-0 ALTERNATE** — Direct drop-in. |
| **Aerospace Fuel/Temp Upgrade** | **Polymaker Fiberon `PPS-GF20`** (`polymaker-fiberon-pps-gf20`) | **V-0** @ `1.5 mm` | **`125.8 °C / 236.3 °C`** | `118 MPa` | **APPROVED UPGRADE** — Skydrol/fuel immune. |

---

## 4. Dimensions, Mass Breakdown & Live Verification Summary

Every figure below is read directly from [`aircraft_radio_filter_enclosure_cad.json`](../../cad/aircraft_radio_filter_enclosure/out/aircraft_radio_filter_enclosure_cad.json) and [`parts.json`](../../cad/aircraft_radio_filter_enclosure/out/parts.json):

| Parameter | Verified Value | Notes / Limit |
|---|---:|---|
| **Core Shroud Envelope** | **`102.0 × 174.0 × 28.6 mm`** | Lean `2.0 mm` perimeter walls + `2.4 mm` engraved roof (`2.0 mm` floor under engraving) |
| **Overall Footprint (w/ Ears & Rails)** | **`110.0 × 216.0 × 28.6 mm`** | **`-29.4 mm` (`-1.16 in`) slimmer width vs. Rev A!** `45.05 mm` total Z w/ `16.45 mm` stud drop |
| **Airframe `#8-32` Mounting Pattern** | **`88.0 × 202.0 mm`** | `4×` captive `#8-32 × 3/4"` SS hex studs + `#8` washers + `#8-32` Nylocs on `±Y` ends |
| **Printed `PA612-CF15` (`2` STLs)** | **`~110.4 g` sliced / `130.86 g` solid** | `base_tray` (`~61.3 g` / `78.56 g`) + `vented_lid` (`~49.2 g` / `52.30 g`) @ `4–5` walls + `25–35%` Gyroid (`~5.0 h`) |
| **DIY Self-Print Cost (`PA612-CF15` + Power)** | **`~$12.26` (1 kg) / `~$13.36` (500 g)** | `$0.11/g` (1 kg) or `$0.12/g` (500 g) Polymaker Fiberon spool + `140 W × 5.0 h × $0.16/kWh` (`$0.11`) |
| **SAE Hardware & `25×` Terminal Screws** | **`70.69 g`** | `6×` `#6-32` PCB + `4×` `#6-32×1"` lid + `4×` `#8-32` airframe stacks + `25×` `#6-32` terminal screws |
| **Populated 6-Ch RF Filter Rev B PCBA** | **`323.68 g`** | `96 × 168 × 1.6 mm` + `12× PLT10HH` + `6× XAL` + `8× EEH-ZA` + `25× Keystone 8191` |
| **Total Flight-Ready Unit Mass** | **`~505 g` sliced / `525.2 g` solid** | **`1.11 lb` sliced (`1.16 lb` solid)** · CG `[-0.46, +0.80, +13.55] mm` (`-35 g` lighter vs. Rev A!) |
| **3D B-Rep Interference Audit** | **`0 / 5,671` clashes** | **PASS** across all `107` solid parts (`nihil render --clash`: `clash: none among 107 parts`) |
| **Tool Access (3D Sweep)** | **`0` hits** | **PASS** — `Phillips #2` (`Ø7.5 mm`) on all `25` studs w/ lid ON + `4` lid screws; `11/32"` on `4` ears |
| **Internal & Terminal Clearances** | **`4.88 / 5.40 / 3.33 mm`** | `4.88 mm` under Keystone pins (`5.50 mm` under `0603`), `5.40 mm` cap headroom, `3.33 mm` screw recess |
| **IP2X Passive Cooling Vents** | **`1,383.7 mm²`** | `84` roof slots (`1,266.7 mm²`) + `9` lower intake notches (`117.0 mm²`), `<= 2.6 mm` IP2X safe |
| **FDM Support-Free Printability** | **`0.00 mm²` structural overhang** | Watertight `2/2`; `min_wall = 2.00 / 1.96 mm` (`0` thin / `2,741` rays); `0.40 mm` bed legend `<= 0.68 mm` micro-bridge |
| **`PA612-CF15` `0.6%` Shrinkage Fits** | **`1.30 mm` / `2.00 mm`** | Required `1.220 mm` (`lid/base` over `170 mm`) & `1.208 mm` (`base/PCB` over `168 mm`) — **PASS** |
| **Nihil Assembly Guide (`--check`)** | **`55 steps, 106 paths, 0 problems`** | `0` forced paths — exit 0 |
