# Avionics Anti-EMF PWM Motor Amplifier Enclosure — Hangar Print, Assembly & Installation Guide

This is the complete builder's handbook for printing, assembling, wiring, and flight-installing the **Zero-CNC, Zero-Allen-Key `PA612-CF15` + US SAE** PTC-safe vented housing for the `pwm_amp_anti_emf` Rev A (`150.0 × 64.0 mm`, universal **`12–30 V / 5 A` power**, **`9–28 V` `SIG1/2`** Garmin GSA 28 compatible, `4× 60 V` PTCs) bidirectional motor amplifier.

- **Zero CNC machining, zero heatsink (`< 0.75 W` FET loss!), zero brass heat-set inserts, zero loose PCB standoffs, zero Allen/hex keys!**
- **Total flight-ready weight:** **`~232 g` (`8.2 oz`) sliced** (`~91 g` `PA612-CF15` at `4–5` walls + `25–35%` Gyroid infill; **`247.2 g` / `8.7 oz`** 100%-solid CAD upper bound including populated 4L PCBA + SAE hardware & `H1` copper RF lug).
- **Mechanical & PTC-clearance engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/pwm_amp_anti_emf_enclosure/out/stl/`](../../cad/pwm_amp_anti_emf_enclosure/out/stl/) (`base_tray.stl`, `vented_lid.stl`)

---

## 1. Required Hangar Tools (3 Common Hand Tools + 1 Drill Bit!)

- **Drill bit (1 size):** `#23` (`3.91 mm`, or `5/32"` `3.97 mm`) to chase the 4 corner lid holes in `vented_lid` (plus `#10` / `3/16"` for aircraft shelf mounting holes).
- **Hand tools (ZERO Allen keys!):**
  - **`Phillips #2`** screwdriver (`4×` Keystone `8191` power/motor studs `J1/J3/J4/J5` WITH lid ON, `4× #6-32 × 3/8"` PCB screws, `4× #6-32 × 1-1/2"` lid screws)
  - **`Phillips #1`** or `3.0 mm` slotted screwdriver (`J2` `SIG IN` 2-pos `5.0 mm` screw terminal block WITH lid ON)
  - **`11/32"`** socket or nut driver (`4× #8-32` airframe Nylocs on the `±Y` mounting ears)
- **Avionics consumables:**
  - Insulated `#6` PIDG ring-lug crimper + heat gun + dual-wall adhesive heat-shrink
  - `16 AWG` `MIL-W-22759/16` Tefzel twisted pairs (`24V` IN & `OUT1/OUT2` motor) + `22 AWG` shielded twisted pair (`J2` `SIG IN`) + `1/4"` flat tinned-copper RF ground braid (`<= 4"`!)
  - Waxed lacing cord (`AA-52080`) or heat-stabilized Nylon 6/6 zip ties (`<= 2.2 mm` wide), paste wax / beeswax, torque-seal paste, optional white paint pen (to highlight engraved roof legends)

---

## 2. 3D Printing & Bench Post-Processing (`PA612-CF15` — Support-Free!)

Both STLs verify **`0.00 mm²` structural overhang** and **`>= 1.97 mm` measured minimum wall** (`0` thin samples).

### Filament Prep & Recommended Slicer Profile (`PA612-CF15`)
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C @ 1.8 MPa / 175 °C @ 0.45 MPa`, `138 MPa` flex). *(Drop-in UL 94 V-0 alternates: `Bambu Lab PC FR` or `Polymaker Fiberon PPS-GF20`.)*
- **Drying (mandatory for nylon-CF):** Dry spool at **`70–80 °C`** (`8–12 h`, or up to `100 °C` per Polymaker Fiberon TDS) before printing and feed directly from a sealed dry box (`< 20% RH`).
- **Printer & slicer profile:**
  - **Nozzle & layer:** `0.4 mm` **hardened steel** (`270–290 °C`), **`0.20 mm` layer height**, `0.45 mm` line width
  - **Build plate & fan:** Textured PEI w/ glue stick or Magigoo PA at **`45–50 °C`**, room-temp chamber (`<= 50 °C`), **part cooling fan `OFF` (`0%`)**
  - **Walls / Perimeters:** **`4–5` walls** (`1.6–2.0 mm` solid perimeter with `0.4 mm` nozzle) — guarantees **the `2.0–2.4 mm` vented lid, terminal dividers, and every `#6-32` self-tap boss print 100% solid!**
  - **Infill (thick base floor, ears & lips only):** **`25–35%` Gyroid infill** (`5` top / `5` bottom layers) inside `base_tray`'s floor, `±Y` mounting ears, and `±X` lacing lips — saves **`~15%` (`~15 g`) filament & print time** with zero loss in strength!
  - **Supports:** **`OFF`** (`0.00 mm²` structural overhang; `0.40 mm` recessed roof legend is `0.72 mm` wide = `1.5` nozzle widths!)

### Build-Plate Orientations & Mass (Solid B-Rep vs. Realistic Sliced)

| STL File | Build-Plate Orientation | Solid CAD Mass (100%) | Realistic Sliced Mass (`4–5` walls + `25–35%` Gyroid) | Notes |
|---|---|---:|---:|---|
| `base_tray.stl` | **`+Z` up** (flat bottom on bed) | `53.10 g` | **`~41 g`** | `4` integral `#6-32` PCB bosses, `H1` `+Y` RF notch, `J2` `-X` wire notch, `±Y` `#8-32` hex ears & `±X` lacing lips print `0.00 mm²` overhang. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat engraved roof on bed) | `53.08 g` | **`~50 g`** | High-clearance `F3/F4` PTC zone (`2.8 mm` top / `6.05 mm` radial free expansion), roof vents, twin `40°` diamond side louvers & `0.40 mm` engraved roof legends print support-free! |
| **Combined** | **2 STLs (support-free)** | **`106.18 g`** (`$7.43`) | **`~91 g`** (**`~$6.37`**) | Compact `169.4 × 100.0 × 44.8 mm` footprint fits any standard FDM bed. |

### Optional Post-Print Annealing & Hole Prep
1. **Optional `100 °C` post-print anneal (`16 hours`):** Place both parts flat on a tray at **`100 °C` for `16 h`** and cool inside the oven to unlock the full **`175 °C` (`0.45 MPa`)** HDT ceiling.
2. **Optional white paint-fill:** Rub white paint marker into the recessed roof legends (**`ANTI-EMF PWM AMP 12-30V 5A`**, **`PWR+`**, **`PWR-`**, **`SIG1/2`**, **`OUT1`**, **`OUT2`**, **`RF`**) and wipe clean with IPA for high-contrast cockpit legibility.
3. **Chase `vented_lid` 4 corner holes (Nihil Guide Step 12):** Chase the 4 corner holes in `vented_lid` with a **`#23` (`3.91 mm`)** drill bit at low RPM. Do NOT drill `base_tray`'s `2.98 mm` `#6-32` pilot bores — wax a spare `#6-32` screw and pre-thread once on the bench before seating the PCB!

---

## 3. Production Unit Cost Rollup (Batch COGS: Qty 5 / Qty 25 / Qty 100)

Per-unit enclosure & mechanical hardware COGS *(excludes populated PCBA & its `4×` Keystone `8191` studs / `J2` TB)*:

| Item | Qty / Unit | Specification / Supplier Reference | Qty 5 (ea) | Qty 25 (ea) | Qty 100 (ea) |
|---|---:|---|---:|---:|---:|
| **3D-Printed `PA612-CF15` (2 STLs)** | `~91 g` sliced (`106.2 g` solid) | Polymaker Fiberon `PA612-CF15` (`4–5` walls + `25–35%` Gyroid; `$34.99/500g` -> bulk) | `$6.37` | `$5.64` | `$4.91` |
| **PCB `#6-32 × 3/8"` Pan + Washers** | 4 + 4 | ASME B18.6.3 `#6-32 × 3/8"` Phillips #2 pan + `#6` narrow washer, 18-8 SS | `$0.44` | `$0.32` | `$0.22` |
| **Lid `#6-32 × 1-1/2"` Self-Tap Screws** | 4 | ASME B18.6.3 `#6-32 × 1-1/2"` Phillips #2 pan self-tap, 18-8 SS | `$0.68` | `$0.50` | `$0.36` |
| **Airframe `#8-32 × 3/4"` Stud Stacks** | 4 + 4 + 4 | `#8-32 × 3/4"` SS hex studs + `#8` washers + `#8-32` Nylocs *(same SKU as 10 A & 6-Ch!)* | `$0.95` | `$0.68` | `$0.49` |
| **`H1` `CHASSIS_RF` Ground Lug** | 1 | Tinned copper `#6` uninsulated ring terminal (for `1/4"` flat copper RF braid) | `$0.25` | `$0.18` | `$0.12` |
| **Total Mechanical + Hardware COGS** | **25 HW + 2 STL** | **Zero CNC, zero heatsink, zero inserts, zero Allen keys (`4–5` walls + `25–35%` Gyroid)** | **`$8.69`** | **`$7.32`** | **`$6.10`** |

*Note:* 100%-solid CAD filament upper bound adds `+$1.05/$0.93/$0.81`.

---

## 4. Step-by-Step Bench Assembly (Verified Nihil 18-Step Order)

1. **Load `4×` Captive `#8-32 × 3/4"` Airframe Mounting Studs (`base_tray`, Step 1):**
   - Drop all `4× #8-32 × 3/4"` SS hex screws straight down into the `4` top-open `11/32"` hex pockets on `base_tray`'s `±Y` mounting ears (`92.0 × 86.0 mm` pattern). Lightly tape across the pocket tops during bench assembly.
2. **Seat the `pwm_amp_anti_emf` Rev A PCBA & Bolt `H1` Copper `CHASSIS_RF` Lug (Steps 2–3):**
   - Confirm **`SH1` (`Laird BMI-S-230-F`/`-C`)** shield frame & snap-on lid are soldered and that both `29.0 mm` **`F3` / `F4` `RKEF500` PTC wafers** stand straight up with zero tilt.
   - Pre-crimp your `1/4"` flat tinned-copper RF ground braid (`<= 100 mm` / `4"`) into the `#6` uninsulated copper ring lug BEFORE seating it on the PCB.
   - Lower the PCBA straight onto `base_tray`'s `4` integral `#6-32` corner bosses with **`-X` (`J4/J5/J2`) aligned to the `-X` `J2` wire U-notch** and **`H1` (`-69.5, +26.5`) aligned to the `+Y` RF-lug exit notch**.
   - Place the `#6` copper RF lug directly onto bare `H1` pointing straight out the `+Y` notch, add `4× #6` washers + `4× #6-32 × 3/8"` Phillips #2 pan screws at `H1..H4`, and torque gently to **`0.55 N·m` (`4.9 in-lbf`)**.
3. **Close `vented_lid` (Steps 12–13):**
   - Confirm the `4` corner lid holes are chased `#23` (`3.91 mm`) and verify **`F3`/`F4` PTCs stay 100% untouched** (`2.80 mm` top / `6.05 mm` radial free expansion air gap — NEVER glue, foam, or pot the PTC zone!).
   - Lower `vented_lid` straight down with **`PWR+ / PWR- / SIG1/2`** over `-X` and **`OUT1 / OUT2`** over `+X`, and drive `4× #6-32 × 1-1/2"` Phillips #2 pan screws in a criss-cross pattern (`0.60 N·m` / `5.3 in-lbf`, `9.68 mm = 2.76× D` bite).

---

## 5. Aircraft Installation, Grounding & Wiring (Lid Stays ON!)

### Bulkhead Mounting (`92.0 × 86.0 mm`) & `H1` RF Ground Braid
- Drill **`4× Ø4.8–5.0 mm` (`#10` or `3/16"`)** holes on a **`92.0 mm (X) × 86.0 mm (Y)`** (`3.622" × 3.386"`) rectangle. Fasten underneath with `4× #8` washers (or `1/2"` fenders on composite panels) + `4× #8-32` Nylocs (`1.8 N·m` / `16 in-lbf`, `11/32"` socket; apply torque-seal).
- Bolt the `+Y` `H1` copper RF ground braid directly to your aircraft's single-point avionics ground bus / metal bulkhead (`<= 4"`!).

### Power, Opto Control & Motor Wiring (All Accessible WITH Lid ON!)

| Engraved Roof Legend | Terminal | Function / Rating | Recommended Wire (`MIL-W-22759/16`) & Torque |
|---|---|---|---|
| **`PWR+`** (`-X`) | `J4` (`#6-32` stud) | Universal **`12–30 VDC`** Aircraft Bus Power (`5 A`) | `16 AWG` Red, twisted w/ `J5`, `#6` PIDG lug (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`PWR-`** (`-X`) | `J5` (`#6-32` stud) | Aircraft Power Return (`0 V` reference) | `16 AWG` Black, twisted w/ `J4`, `#6` PIDG lug (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`SIG1/2`** (`-X`) | `J2` (`5.0 mm` TB) | Opto-isolated **`9–28 V` PWM Control** (e.g., Garmin GSA 28) | `22 AWG` shielded twisted pair via `-X` U-notch (`Phillips #1` / `3 mm` slotted) |
| **`OUT1` / `OUT2`** (`+X`) | `J1` / `J3` (`#6-32`) | Bidirectional H-Bridge Motor Drive (`5 A` PTC protected) | `16 AWG` twisted pair, `#6` PIDG lugs (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`) |
| **`RF`** (`+Y`) | `H1` (`#6` lug) | Single-Point `CHASSIS_RF` Airframe Counterpoise | `1/4"` flat tinned-copper braid (`<= 4"` to avionics ground bus / metal rack) |

- Lash all entering and exiting twisted pairs firmly onto `base_tray`'s `±X` 3-slot strain-relief lips using waxed lacing cord or Tefzel zip ties.

### Pre-Flight Checkout Checklist
- [ ] **Isolation Check (power off):** Verify **`> 10 MΩ`** between `J4/J5/J1/J3/J2` and the `H1` `CHASSIS_RF` ground braid.
- [ ] **PTC Free-Expansion Visual Check:** Shine a flashlight through the top roof exhaust slots above `F3`/`F4` — verify both yellow `RKEF500` PTC wafers sit completely free in open air with zero contact against `vented_lid`.
- [ ] **Bidirectional PWM & VHF COM Quieting Check:** Exercise forward/reverse trim/flap PWM (`1–5 kHz`) under load while sweeping VHF COM (`118–137 MHz`, squelch broken) — zero whine, zero clicks, zero GPS degradation!
