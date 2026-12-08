# 10 A 28V→14V Avionics Converter Enclosure — Hangar Build, Assembly & Installation Guide

This is the complete builder's handbook for printing, assembling, wiring, and flight-installing the **Featherweight `PA612-CF15` + US SAE** enclosure for the `aircraft_28v_14v_sc` 10 A LTC7820 low-EMI converter.

- **Zero CNC machining, zero brass heat-set inserts, zero loose standoffs, zero Allen/hex keys!**
- **Total flight-ready weight:** **`~188 g` (`6.6 oz`) sliced** (`~54 g` `PA612-CF15` at `4–5` walls + `25–35%` Gyroid infill; **`196.5 g` / `6.93 oz`** 100%-solid CAD upper bound including populated 6-layer PCBA + `38.7 g` US SAE stainless hardware & copper RF lug).
- **Mechanical & thermal engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/aircraft_28v_14v_enclosure/out/stl/`](../../cad/aircraft_28v_14v_enclosure/out/stl/) (`base_tray.stl`, `vented_lid.stl`)

---

## 1. Required Tools & Consumables

Only standard US experimental-aircraft hangar hand tools are needed:

- **Drill bit (1 size):** `#23` (`3.91 mm`, or `5/32"` `3.97 mm` substitute) to chase the 4 lid screw clearance holes in `vented_lid`.
- **Drivers & sockets (ZERO Allen/hex keys!):**
  - `Phillips #1` / `#2` screwdriver (drives BOTH the `4× #4-40 × 3/8"` PCB screws AND `4× #6-32 × 1"` self-tapping lid screws!)
  - `11/32"` deep socket (`7 mm` deep socket as well if building Rev A with Würth M4 REDCUBE terminals) + `11/32"` nut driver/wrench for the `#8-32` airframe Nylocs
  - Inch-pound torque screwdriver (`4–20 in-lbf` range)
- **Electrical & aircraft consumables:**
  - Insulated ring-lug crimper (`M22520`-style or PIDG ratchet crimper) + heat gun
  - `14 AWG` `MIL-W-22759/16` (Tefzel) aircraft wire (red/black twisted pairs) + `1/4"` flat tinned-copper RF ground braid
  - MIL-STD waxed lacing cord (`AA-52080`) or heat-stabilized Nylon 6/6 / Tefzel zip ties (`<= 2.4 mm` wide)
  - Torque-seal witness paste (e.g., Vibra-TITE Viz-Torque) & paste wax / beeswax (lubricates first self-tap pass in `PA612-CF15`)

---

## 2. 3D Printing & Bench Post-Processing (`PA612-CF15`)

Both printed parts are **100% support-free (`0.00 mm²` overhang)** with lean `2.0 mm` walls.

### Filament Prep & Recommended Slicer Profile (`PA612-CF15`)
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C @ 1.8 MPa / 175 °C @ 0.45 MPa`, `138 MPa` flex). *(Drop-in UL 94 V-0 alternates: `Bambu Lab PC FR` or `Polymaker Fiberon PPS-GF20`.)*
- **Drying (mandatory for nylon-CF):** Dry spool at **`70–80 °C`** (`8–12 h`, or up to `100 °C` per Polymaker Fiberon TDS) before printing and feed directly from a sealed dry box (`< 20% RH`).
- **Printer & slicer profile:**
  - **Nozzle & layer:** `0.4 mm` **hardened steel** (abrasive 15% CF ruins brass!), **`270–290 °C`**, **`0.20 mm` layer height**, `0.45 mm` line width
  - **Build plate & fan:** Textured PEI w/ glue stick or Magigoo PA at **`45–50 °C`**, room-temp chamber (`<= 50 °C`), **part cooling fan `OFF` (`0%`)** for max Z-layer fusion
  - **Walls / Perimeters:** **`4–5` walls** (`1.6–2.0 mm` solid perimeter with `0.4 mm` nozzle) — guarantees **`1.8–2.0 mm` vented lid walls & every `#4-40`/`#6-32` self-tap screw boss print 100% solid!**
  - **Infill (thick base/ear/divider sections only):** **`25–35%` Gyroid infill** (`5` top / `5` bottom layers) inside thicker mounting ears, base floor, and terminal dividers — cuts `~20–25%` filament mass & print time with zero loss in bolt-clamping or thread-pullout strength!
  - **Supports:** **`OFF`** (`0.00 mm²` overhang on both STLs)

### Print Orientations & Mass (Solid B-Rep vs. Realistic Sliced)

| STL File | Build-Plate Orientation | Solid CAD Mass (100%) | Realistic Sliced Mass (`4–5` walls + `25–35%` Gyroid) | Notes |
|---|---|---:|---:|---|
| `base_tray.stl` | **`+Z` up** (flat bottom on bed) | `39.83 g` | **`~30–32 g`** | Top-open `#8-32` hex pockets, integral `#4-40` PCB bosses & `#6-32` pilasters print 100% solid via `4–5` walls; thick ears/floor use `25–35%` Gyroid. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat roof on bed) | `23.18 g` | **`~22–23 g`** | `2.0 mm` walls & roof print ~100% solid under `4–5` perimeters; zero supports (`42°` louvers & `36°` rails). |
| **Combined** | **2 STLs (support-free)** | **`63.01 g`** (`$4.41`) | **`~52–55 g`** (**`~$3.65–$3.85`**) | Saves `~15–20%` total filament & print time over solid fill with zero structural penalty. |

### Optional Post-Print Annealing & Bench Prep
1. **Optional `100 °C` post-print anneal (recommended for `+70 °C` avionics bays):** Place both parts flat on a baking tray in a convection oven at **`100 °C` for `16 hours`**, then cool slowly in the oven. Relieves residual print stress and unlocks the full **`175 °C` (`0.45 MPa`)** HDT ceiling (as-printed HDT already exceeds `114 °C` @ `1.8 MPa`).
2. **Chase the 4 lid clearance bores (Nihil Guide Step 13):** Using a **`#23` (`3.91 mm`)** drill bit at low RPM in a hand drill or pin vise, chase the 4 corner lid screw holes in `vented_lid`. This guarantees a free close-fit slip so the `#6-32 × 1"` pan-head screws clamp `vented_lid` tightly onto `base_tray` without jacking the lid up.
3. **Do NOT drill out the `base_tray` pilot bores:** Leave the 4 integral PCB boss bores (`2.42 mm` for `#4-40`) and 4 corner pilaster bores (`2.98 mm` for `#6-32`) as printed. Lightly wax a spare screw and pre-cut the threads straight down by hand once on the bench before installing the PCB so zero polymer chips fall onto the circuit board!

---

## 3. Complete Enclosure Hardware BOM & Production Batch COGS (`Qty 5 / Qty 25 / Qty 100`)

| Item | Qty | Specification / Supplier Reference | Qty 5 (ea) | Qty 25 (ea) | Qty 100 (ea) |
|---|---:|---|---:|---:|---:|
| **3D-Printed Parts (2×)** | `~54 g` sliced (`63.0 g` solid) | Polymaker Fiberon `PA612-CF15` (`4–5` walls + `25–35%` Gyroid; `$34.99 / 500 g` -> bulk) | `$3.78` | `$3.34` | `$2.92` |
| **Airframe Mounting Studs** | 4 | `#8-32 × 3/4"` hex-head machine screw, 18-8 SS (McMaster `92198A197`) | `$0.50` | `$0.36` | `$0.26` |
| **Airframe Washers** | 4 | `#8` ANSI B18.22.1 narrow plain washer, 18-8 SS *(use `1/2"` fender on fiberglass)* | `$0.15` | `$0.10` | `$0.07` |
| **Airframe Locknuts** | 4 | `#8-32` ASME B18.16.6 Nyloc locknut, 18-8 SS (McMaster `91831A009`) | `$0.30` | `$0.22` | `$0.16` |
| **PCB / RF Ground Screws** | 4 | `#4-40 × 3/8"` Phillips pan-head machine screw, 18-8 SS (McMaster `91772A108`) | `$0.28` | `$0.20` | `$0.14` |
| **PCB `#4` Washers** | 4 | `#4` ANSI B18.22.1 narrow plain washer, 18-8 SS (McMaster `92141A005`) | `$0.12` | `$0.08` | `$0.06` |
| **Lid Self-Tap Screws** | 4 | `#6-32 × 1"` Phillips #2 pan-head Type F / Plastite, 18-8 SS (McMaster `90065A155`) | `$0.55` | `$0.40` | `$0.28` |
| **`CHASSIS_RF` Ground Lug** | 1 | Tinned copper `#4` uninsulated ring terminal (`16–14 AWG` / flat braid, TE `34104`) | `$0.25` | `$0.18` | `$0.12` |
| **Total Mechanical + Hardware COGS** | **25 pcs + 2 STL** | **Zero CNC, zero inserts, zero loose standoffs, zero Allen keys (`4–5` walls + `25–35%` Gyroid)** | **`$5.93`** | **`$4.88`** | **`$4.01`** |

*Note:* 100%-solid CAD filament upper bound adds `+$0.63/$0.56/$0.48` (`$6.56 / $5.44 / $4.49`). Single-prototype upfront retail 100-packs + one 500 g `PA612-CF15` spool (`~$70`) yields enough filament and hardware for **~9 complete enclosures**!

---

## 4. Step-by-Step Bench Assembly (Verified Nihil Build Order)

Follow this exact sequence (matching `nihil guide build --check` `20 steps, 0 problems`):

1. **Load Captive Airframe Studs (`base_tray`):**
   - Drop all **4× `#8-32 × 3/4"` hex-head stainless screws** straight down into the 4 top-open hex pockets in `base_tray`'s side mounting ears (`72.0 × 76.8 mm` pattern).
   - Seat each hex head fully flush against the `2.6 mm` solid pocket floor; place a small piece of masking tape across the pocket tops during bench assembly so the studs stay captive until airframe installation.
2. **Seat the 10 A Converter PCBA (`aircraft_28v_14v_sc`):**
   - Blow out any stray dust from `base_tray`. Orient the board so the **`-X` (`28V IN`) end** faces the end of `base_tray` that has the **`4.4 mm` tall side-wall RF-lug notch at `Y = +23.0 mm`** (`MH_TL` corner).
   - Lower the PCBA straight down onto the 4 integral `PA612-CF15` standoff bosses. Confirm `1.0 mm` uniform gap all around the PCB edges and verify zero bottom components touch the `base_tray` floor (`4.0 mm` clearance).
   - Install **3× `#4-40 × 3/8"` Phillips pan-head screws + `#4` plain washers** into the three non-lug corners (`FL`, `FR`, `RR`) with a `Phillips #1/#2` screwdriver. Tighten gently to **`0.45 N·m` (`4.0 in-lbf`)** — stop immediately when seated; the molded `PA612-CF15` thread is the torque limit.
3. **Install the `CHASSIS_RF` Composite-Airframe Copper RF Ground-Strap Lug:**
   - Pre-crimp your `1/4"` flat tinned-copper RF ground braid (length `<= 150 mm` / `6"` to the airframe avionics ground bus) into the **`#4` uninsulated tinned-copper ring lug** BEFORE bolting it to the PCB (never crimp on top of the circuit board!).
   - Place the ring lug directly onto the bare ENIG `CHASSIS_RF` mounting pad at **`MH_TL (-54.0, +23.0)`** with the crimp barrel pointing straight out **`-X`** through the molded notch in `base_tray`'s end wall.
   - Add the final **`#4` plain washer** and **`#4-40 × 3/8"` Phillips pan-head screw**, and torque to **`0.45 N·m` (`4.0 in-lbf`)**.
   - *Ohmmeter check right now:* Verify **`< 0.05 Ω`** from the copper RF ground braid directly to the soldered `Laird BMI-S-206` RF shield can!
4. **Install `vented_lid` (4× `#6-32 × 1"` Self-Tapping Screws):**
   - Confirm you chased the 4 corner holes in `vented_lid` with a **`#23` (`3.91 mm`)** drill.
   - Lower `vented_lid` straight down onto `base_tray` with the two **`Ø4.2 mm` LED viewing ports (`+Y` side)** centered directly over `D12` (Green `14V OK`) and `D13` (Red `/FAULT`). The internal stepped alignment rails should slip cleanly into `base_tray` with zero bind.
   - Drive all **4× `#6-32 × 1"` pan-head self-tapping screws** straight down with a `Phillips #2` screwdriver in a criss-cross pattern. Torque to **`0.60 N·m` (`5.3 in-lbf`)** — stop squarely at seat (`11.6 mm = 3.3× D` thread bite in `PA612-CF15`).

---

## 5. Aircraft Installation, Grounding & Wiring

### Bulkhead Mounting Pattern
- Drill **4× `Ø4.8–5.0 mm` (`#10` or `3/16"`)** mounting holes on an exact **`72.0 mm (X) × 76.8 mm (Y)`** (`2.835" × 3.024"`) rectangle in your avionics shelf or composite bulkhead (supports shelf thickness `1.5–7.0 mm`).
- Keep `>= 15 mm` clear airspace above the top exhaust vents and along both `±Y` side-louver faces for natural convection.
- Drop the unit's 4 captive `#8-32 × 3/4"` studs straight through the shelf, place `#8` washers (or **`1/2"` OD fender washers** on fiberglass/carbon sandwich panels to prevent core crush) and **`#8-32` Nyloc locknuts** from underneath, and torque to **`1.8 N·m` (`16 in-lbf`)** with an `11/32"` socket (`>= 2` full threads protruding past the nylon ring per AC 43.13-1B). Apply torque-seal witness paste.

### Composite Airframe RF Ground Strap (Critical for VHF COM Quieting!)
- Bolt the free end of the `-X` `CHASSIS_RF` copper ground braid to the aircraft's **single-point avionics ground bus / RF reference plate** using the shortest practical path (`<= 150 mm` / `6"`). Without this low-inductance return, the PCB's common-mode Y-capacitors (`CY1..CY16`) float on a composite airframe and lose `20–30 dB` of VHF-band EMI attenuation!

### Power Wiring & Strain Relief (Lid Stays ON!)
All 4 power terminals sit inside shrouded open-top bays accessible with a straight-down **`11/32"`** (Rev B Keystone `8199` `#6-32`) or **`7 mm`** (Rev A Würth `74651174R` M4) deep socket **without removing `vented_lid`**:

| End | Terminal | Net | Recommended Wire (`MIL-W-22759/16`) | Ring Lug & Torque |
|---|---|---|---|---|
| **`-X` (RF Lug End)** | `J1` (`+Y`) | **`+28V_IN`** (5 A fused / CB) | `14 AWG` Red, twisted with `J2` | Insulated M4 (`#8`) or `#6` ring lug (`1.2 N·m` M4 / `0.9 N·m` `#6-32`) |
| **`-X` (RF Lug End)** | `J2` (`-Y`) | **`28V_RTN`** | `14 AWG` Black, twisted with `J1` | Insulated M4 (`#8`) or `#6` ring lug (`1.2 N·m` M4 / `0.9 N·m` `#6-32`) |
| **`+X` (Output End)** | `J3` (`+Y`) | **`+14V_OUT`** (10 A max) | `14 AWG` Red, twisted with `J4` | Insulated M4 (`#8`) or `#6` ring lug (`1.2 N·m` M4 / `0.9 N·m` `#6-32`) |
| **`+X` (Output End)** | `J4` (`-Y`) | **`14V_RTN`** | `14 AWG` Black, twisted with `J3` | Insulated M4 (`#8`) or `#6` ring lug (`1.2 N·m` M4 / `0.9 N·m` `#6-32`) |

- **Mandatory:** Use **heat-shrink insulated ring terminals** (or slide dual-wall adhesive heat-shrink over every crimp barrel up to the ring eye) so zero bare copper protrudes out the open-top bay walls.
- Route each twisted pair straight out the twin exit channels and lash tightly onto the **`base_tray` end strain-relief lips** through the three `2.4 × 3.4 mm` tie slots using waxed lacing cord or heat-stabilized zip ties so zero cable vibration reaches the PCB solder joints.

---

## 6. Pre-Flight Bench Checkout Checklist

- [ ] **Isolation check (power off):** Measure `> 1 MΩ` between `+28V_IN`/`+14V_OUT` and the `CHASSIS_RF` ground braid (`0` stray strands or shorted lugs).
- [ ] **RF bond check:** Measure `< 0.05 Ω` from the free end of the `CHASSIS_RF` braid to the PCB `BMI-S-206` RF shield can (probe carefully through a center top vent slot or prior to closing lid).
- [ ] **Power-up & LED port visibility:** Apply `28.0 VDC` current-limited (`1 A` bench limit) — confirm **Green `D12` (`14V OK`)** shines cleanly through the left roof port, **Red `D13` (`/FAULT`)** stays off, and output reads **`~13.8–14.0 VDC`**.
- [ ] **10 A thermal soak & VHF COM check:** Run `10 A` load for `30 min` — verify lid remains comfortable and distortion-free, and sweep your aircraft VHF COM transceiver (`118–137 MHz`) with squelch broken to confirm zero switching hash!
