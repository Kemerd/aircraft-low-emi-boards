# Avionics Anti-EMF PWM Motor Amplifier Enclosure Rev B — Hangar Print, Assembly & Installation Guide

This is the complete builder's handbook for printing, assembling, wiring, and flight-installing the **Half-Height `28.0 mm` (`-37.5%` shorter!), Zero-CNC, Zero-Allen-Key `PA612-CF15` + US SAE** barrier-strip housing for the `pwm_amp_anti_emf` Rev B (`150.0 × 70.0 mm`, universal **`12–30 V / 5 A` power**, **`9–28 V` `SIG1`/`SIG2`** Garmin GSA 28 compatible, `6/6` bolted `#6-32` studs, 90°-folded `F3`/`F4` PTCs over Kapton-taped `SH1`) bidirectional motor amplifier.

- **Zero CNC machining, zero heatsink (`< 0.75 W` FET loss!), zero brass heat-set inserts, zero loose PCB standoffs, zero Phillips `#1`, zero Allen/hex keys!**
- **Total flight-ready weight:** **`~228 g` (`8.0 oz`) sliced** (`~78.8 g` / `~3.6 h` `PA612-CF15` at `4–5` walls + `25–35%` Gyroid infill; **`242.3 g` / `8.5 oz`** 100%-solid CAD upper bound including populated 4L Rev B PCBA + `1.47 g` soft silicone lid bumper + SAE hardware & `H1` copper RF lug).
- **Mechanical & folded-PTC engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/pwm_amp_anti_emf_enclosure/out/stl/`](../../cad/pwm_amp_anti_emf_enclosure/out/stl/) (`base_tray.stl`, `vented_lid.stl`)

---

## 1. Required Hangar Tools (2 Common Hand Tools + 1 Drill Bit!)

- **Drill bit (1 size):** `#23` (`3.91 mm`, or `5/32"` `3.97 mm`) to chase the 4 corner lid holes in `vented_lid` (plus `#10` / `3/16"` for aircraft shelf mounting holes).
- **Hand tools (ZERO Allen keys, ZERO Phillips `#1`!):**
  - **`Phillips #2`** screwdriver — drives ALL `6/6` Keystone `8191` `#6-32` studs (`J4/J5/J2/J6/J1/J3` WITH lid ON!), `4× #6-32 × 3/8"` PCB screws, AND `4× #6-32 × 1"` fleet-unified lid screws!
  - **`11/32"`** socket or nut driver — torques the `4× #8-32` airframe Nylocs on the `±Y` mounting ears!
- **Avionics & PTC-fold consumables:**
  - **`3M 5413` `1–2 mil` amber Kapton (polyimide) tape** (`> 6 kV`, `260 °C`) — applied over `+X` half of `SH1` (`BMI-S-230-C`) roof + `2 mm` `+X` edge wrap BEFORE folding `F3`/`F4`!
  - **Ultra-soft `<= 20 Shore 00` open-cell silicone foam sponge** (`25 × 50 × 3.5 mm`, e.g., Rogers BISCO `HT-870` w/ PSA backing) — adhered to the solid inner roof pad of `vented_lid` for vibration damping with **ZERO rigid PTC clamping!**
  - Insulated `#6` PIDG ring-lug crimper + heat gun + dual-wall adhesive heat-shrink
  - `16 AWG` `MIL-W-22759/16` Tefzel twisted pairs (`PWR+/PWR-` & `OUT1/OUT2`) + `20–22 AWG` shielded twisted pair w/ `#6` PIDG ring lugs (`SIG1/SIG2`) + `1/4"` flat tinned-copper RF ground braid (`<= 4"`!)
  - Waxed lacing cord (`AA-52080`) or heat-stabilized Nylon 6/6 zip ties (`<= 2.2 mm` wide), paste wax / beeswax, torque-seal paste, optional white paint pen

---

## 2. 3D Printing & Bench Post-Processing (`PA612-CF15` — Support-Free!)

Both STLs verify **`0.00 mm²` structural overhang** and **`>= 1.82 mm` measured minimum wall** (`0` thin samples).

### Filament Prep & Recommended Slicer Profile (`PA612-CF15`)
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C @ 1.8 MPa / 175 °C @ 0.45 MPa`, `138 MPa` flex). *(Drop-in UL 94 V-0 alternates: `Bambu Lab PC FR` or `Polymaker Fiberon PPS-GF20`.)*
- **Drying (mandatory for nylon-CF):** Dry spool at **`70–80 °C`** (`8–12 h`, or up to `100 °C` per Polymaker Fiberon TDS) before printing and feed directly from a sealed dry box (`< 20% RH`).
- **Printer & slicer profile:**
  - **Nozzle & layer:** `0.4 mm` **hardened steel** (`270–290 °C`), **`0.20 mm` layer height**, `0.45 mm` line width
  - **Build plate & fan:** Textured PEI w/ glue stick or Magigoo PA at **`45–50 °C`**, room-temp chamber (`<= 50 °C`), **part cooling fan `OFF` (`0%`)**
  - **Walls / Perimeters:** **`4–5` walls** (`1.6–2.0 mm` solid perimeter with `0.4 mm` nozzle) — guarantees **the `2.0–2.4 mm` vented lid, all `6` barrier-strip dividers, and every `#6-32` self-tap boss print 100% solid!**
  - **Infill (thick base floor, ears & lips only):** **`25–35%` Gyroid infill** (`5` top / `5` bottom layers) inside `base_tray`'s floor, `±Y` mounting ears, and `±X` lacing lips — saves **`~16%` (`~14.6 g`) filament & print time** with zero loss in strength!
  - **Supports:** **`OFF`** (`0.00 mm²` structural overhang; `0.40 mm` recessed roof legend is `0.68 mm` wide = `1.5` nozzle widths!)

### Build-Plate Orientations, Print Time & Mass (Solid B-Rep vs. Realistic Sliced)

| STL File | Build-Plate Orientation | Solid CAD Mass (100%) | Realistic Sliced Mass (`4–5` walls + `25–35%` Gyroid) | Est. Print Time (`~22 g/hr`) | Notes |
|---|---|---:|---:|---:|---|
| `base_tray.stl` | **`+Z` up** (flat bottom on bed) | `56.19 g` | **`~43.8 g`** | `~2.0 h` | `4` integral `#6-32` PCB bosses, `H1` `+Y` RF notch, `±Y` `#8-32` hex ears & per-stud `±X` lacing lips print `0.00 mm²` overhang. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat engraved roof on bed) | `37.24 g` | **`~35.0 g`** | `~1.6 h` | Half-height `28.0 mm` shroud, `6/6` `#6-32` barrier cells, solid inner silicone-bumper pad, IP2X vents, `40°` louvers & `0.40 mm` engraved roof legends! |
| **Combined** | **2 STLs (support-free)** | **`93.43 g`** | **`~78.8 g`** | **`~3.6 h`** | Sleek `169.4 × 106.0 × 28.0 mm` half-height package fits any standard FDM bed. |

### Optional Post-Print Annealing, Paint-Fill & Hole Prep
1. **Optional `100 °C` post-print anneal (`16 hours`):** Place both parts flat on a tray at **`100 °C` for `16 h`** and cool inside the oven to unlock the full **`175 °C` (`0.45 MPa`)** HDT ceiling.
2. **Optional white paint-fill:** Rub white paint marker into the recessed roof legends (**`ANTI-EMF PWM AMP 12-30V 5A`**, **`REV B`**, **`PWR+`**, **`PWR-`**, **`SIG1`**, **`SIG2`**, **`OUT1`**, **`OUT2`**, **`RF`**) and wipe clean with IPA for high-contrast cockpit legibility.
3. **Chase `vented_lid` 4 corner holes (Nihil Guide Step 13):** Chase the 4 corner holes in `vented_lid` with a **`#23` (`3.91 mm`)** drill bit at low RPM. Do NOT drill `base_tray`'s `2.98 mm` `#6-32` pilot bores — wax a spare `#6-32` screw and pre-thread once on the bench before seating the PCB!

---

## 3. DIY Home Self-Print & Batch Mechanical Cost Rollup

Per-unit enclosure & mechanical hardware cost *(excludes populated PCBA & its `6×` Keystone `8191` studs/screws which ship on the board)*:

| Item | Qty / Unit | Specification / Supplier Reference | DIY Self-Print (500 g Spool) | DIY Self-Print (1 kg Spool) | Batch Qty 100 |
|---|---:|---|---:|---:|---:|
| **3D-Printed `PA612-CF15` (2 STLs)** | `~78.8 g` sliced (`93.4 g` solid) | Polymaker Fiberon `PA612-CF15` (`$0.12/g` 500 g / `$0.11/g` 1 kg spool; `4–5` walls + `25–35%` Gyroid) | `$9.46` | `$8.67` | `$5.52` |
| **Printer Electricity (`~3.6 h`)** | `0.50 kWh` | `140 W` enclosed FDM avg × `3.6 h` × `$0.16/kWh` | `$0.08` | `$0.08` | `$0.08` |
| **Soft Silicone Lid Bumper (`HT-870`)** | 1 | `25 × 50 × 3.5 mm` `<= 20 Shore 00` open-cell silicone foam w/ PSA + `3M 5413` Kapton strip | `$0.75` | `$0.75` | `$0.35` |
| **PCB `#6-32 × 3/8"` Pan + Washers** | 4 + 4 | ASME B18.6.3 `#6-32 × 3/8"` Phillips #2 pan + `#6` narrow washer, 18-8 SS | `$0.44` | `$0.44` | `$0.22` |
| **Lid `#6-32 × 1"` Self-Tap Screws** | 4 | ASME B18.6.3 `#6-32 × 1"` Phillips #2 pan self-tap, 18-8 SS *(fleet-unified w/ 10 A, 40 A & 6-Ch!)* | `$0.55` | `$0.55` | `$0.28` |
| **Airframe `#8-32 × 3/4"` Stud Stacks** | 4 + 4 + 4 | `#8-32 × 3/4"` SS hex studs + `#8` washers + `#8-32` Nylocs *(same SKU as 10 A & 6-Ch!)* | `$0.95` | `$0.95` | `$0.49` |
| **`H1` `CHASSIS_RF` Ground Lug** | 1 | Tinned copper `#6` uninsulated ring terminal (for `1/4"` flat copper RF braid) | `$0.25` | `$0.25` | `$0.12` |
| **Total Mechanical + Hardware Cost** | **25 HW + Bumper + 2 STL** | **Zero CNC, zero heatsink, zero inserts, zero Allen keys (`4–5` walls + `25–35%` Gyroid)** | **`$12.48`** | **`$11.69`** | **`$7.06`** |

*Note:* 100%-solid CAD filament upper bound (`93.4 g`) adds `+$1.75` (500 g spool) / `+$1.61` (1 kg spool). Print-service quotes run `~$35–$55`, so printing at home saves `~$25–$45` per enclosure!

---

## 4. Step-by-Step Bench Assembly (Verified Nihil 21-Step Order)

1. **Load `4×` Captive `#8-32 × 3/4"` Airframe Mounting Studs (`base_tray`, Step 1):**
   - Drop all `4× #8-32 × 3/4"` SS hex screws straight down into the `4` top-open `11/32"` hex pockets on `base_tray`'s `±Y` mounting ears (`92.0 × 92.0 mm` square pattern). Lightly tape across the pocket tops during bench assembly.
2. **Prepare the `pwm_amp_anti_emf` Rev B PCBA — `SH1` + Kapton + 90°-Folded `F3`/`F4` (Steps 4–7):**
   - Solder **`SH1` (`Laird BMI-S-230-F`)** and snap on **`BMI-S-230-C`** (`Z = 5.08 mm`).
   - Apply a continuous strip of **`1–2 mil` amber `3M 5413` Kapton tape** across the `+X` half of `SH1`'s roof (`X ∈ [-2..+24.4]`, `Y ∈ [-19..+19]`) and wrap `2 mm` down `SH1`'s `+X` vertical wall (`Z = 5.15 mm`).
   - Bend **`F3` & `F4` (`RKEF500`)** leads cleanly `90°` horizontally (`-X`) at least `2.0 mm` below the epoxy shoulder so both wafers hover **`~1.65–1.70 mm` in open air above Kapton-taped `SH1`** (`Z = 6.8..9.8 mm` nom / `10.9 mm` max), with `2.90 mm` lateral gap between `F3` & `F4`. Trim bottom leads `<= 1.5 mm`!
3. **Seat PCBA & Bolt `H1` Copper `CHASSIS_RF` Lug (Steps 2–3):**
   - Pre-crimp your `1/4"` flat tinned-copper RF ground braid (`<= 100 mm` / `4"`) into the `#6` uninsulated copper ring lug BEFORE seating it on the PCB.
   - Lower the PCBA straight onto `base_tray`'s `4` integral `#6-32` corner bosses with **`H1 (-69.5, +29.5)` aligned to the `+Y` RF-lug exit notch**.
   - Place the `#6` copper RF lug directly onto bare `H1` pointing straight out `+Y`, add `4× #6` washers + `4× #6-32 × 3/8"` Phillips #2 pan screws at `H1..H4`, and torque gently to **`0.55 N·m` (`4.9 in-lbf`)**.
4. **Apply Soft Silicone Anti-Vibration Lid Bumper & Close `vented_lid` (Steps 13–15):**
   - Confirm the `4` corner lid holes are chased `#23` (`3.91 mm`).
   - **On the bench (Guide Step 14):** Peel and stick the **`25.8 × 51.0 × 3.5 mm` ultra-soft `<= 20 Shore 00` silicone foam bumper** (Rogers BISCO `HT-870`) flat onto the dedicated **solid inner ceiling landing zone** of `vented_lid` directly above `F3`/`F4` (`X ∈ [+1.0..+26.8], Y ∈ [-25.5..+25.5]`). **NEVER use hard rubber, rigid plastic spacers, or glue/epoxy on `F3`/`F4`!**
   - Lower `vented_lid` straight down with **`PWR+ / PWR- / SIG1 / SIG2`** over `-X` and **`OUT1 / OUT2`** over `+X`, and drive **`4× #6-32 × 1"` fleet-unified Phillips #2 pan screws** in a criss-cross pattern (`0.60 N·m` / `5.3 in-lbf`, `13.80 mm = 3.94× D` bite!).

---

## 5. Aircraft Installation, Grounding & Wiring (Lid Stays ON!)

### Bulkhead Mounting (`92.0 × 92.0 mm`) & `H1` RF Ground Braid
- Drill **`4× Ø4.8–5.0 mm` (`#10` or `3/16"`)** holes on a **`92.0 mm × 92.0 mm`** (`3.622" × 3.622"`) square. Fasten underneath with `4× #8` washers (or `1/2"` fenders on composite panels) + `4× #8-32` Nylocs (`1.8 N·m` / `16 in-lbf`, `11/32"` socket; apply torque-seal).
- Bolt the `+Y` `H1` copper RF ground braid directly to your aircraft's single-point avionics ground bus / metal bulkhead (`<= 4"`!).

### `6/6` Unified `#6-32` Stud Wiring Map (All `Phillips #2` Accessible WITH Lid ON!)

| Engraved Roof Legend | Terminal (`#6-32` Stud) | Function / Rating | Recommended Wire (`MIL-W-22759/16`) & Torque |
|---|---|---|---|
| **`PWR+`** (`-X`) | `J4` (`Keystone 8191`) | Universal **`12–30 VDC`** Aircraft Bus Power (`5 A`) | `16 AWG` Red, twisted w/ `J5`, `#6` PIDG lug (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`PWR-`** (`-X`) | `J5` (`Keystone 8191`) | Aircraft Power Return (`RTN_EXT`) | `16 AWG` Black, twisted w/ `J4`, `#6` PIDG lug (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`SIG1`** (`-X`) | `J2` (`Keystone 8191`) | Opto-isolated **`9–28 V` Forward PWM** (Garmin GSA 28) | `20–22 AWG` shielded twisted pair, `#6` PIDG lug (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`SIG2`** (`-X`) | `J6` (`Keystone 8191`) | Opto-isolated **`9–28 V` Reverse PWM** (Garmin GSA 28) | `20–22 AWG` shielded twisted pair, `#6` PIDG lug (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`OUT1` / `OUT2`** (`+X`) | `J1` / `J3` (`Keystone 8191`) | Bidirectional H-Bridge Motor Drive (`5 A` PTC protected) | `16–18 AWG` twisted pair, `#6` PIDG lugs (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`RF`** (`+Y`) | `H1` (`#6` copper lug) | Single-Point `CHASSIS_RF` Airframe Counterpoise | `1/4"` flat tinned-copper braid (`<= 4"` to avionics ground bus / metal rack) |

- Lash every entering and exiting pair directly onto `base_tray`'s aligned `±X` per-stud lacing slots (`4` on `-X`, `2` on `+X`) using waxed lacing cord or Tefzel zip ties.

### Pre-Flight Checkout Checklist
- [ ] **Isolation Check (power off):** Verify **`> 10 MΩ`** between ALL `6` `#6-32` studs (`J1..J6`) and the `H1` `CHASSIS_RF` ground braid, and confirm `> 10 MΩ` from folded `F3`/`F4` leads to `SH1` (`GND`) through the Kapton barrier!
- [ ] **Folded-PTC Soft Retention Check:** Verify `F3`/`F4` hover cleanly (`~1.65 mm`) above amber Kapton-taped `SH1` and that ONLY the ultra-soft `<= 20 Shore 00` silicone foam pad sits above them inside `vented_lid` — zero rigid pressure!
- [ ] **Bidirectional PWM & VHF COM Quieting Check:** Exercise forward/reverse trim/flap PWM (`1–5 kHz`) under load while sweeping VHF COM (`118–137 MHz`, squelch broken) — zero whine, zero clicks, zero GPS degradation!
