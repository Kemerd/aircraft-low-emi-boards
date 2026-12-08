# 40 A (560 W) Bus Converter Enclosure — Zero-Custom-Metal Hangar Print, Assembly & Installation Guide

This is the complete builder's handbook for printing, assembling, wiring, and flight-installing the **Zero-Custom-Metal, Zero-Allen-Key `PA612-CF15` + US SAE** composite-airframe enclosure for the `aircraft_40a_bus` 40 A (560 W) converter.

- **ZERO CNC machining, ZERO saw-cut spreader bars, ZERO drilling or tapping in aluminum, ZERO Formex sheets, ZERO brass heat-set inserts, ZERO Allen/hex keys!**
- **Total flight-ready weight:** **`~910 g` (`2.01 lb`) sliced** (`~191 g` `PA612-CF15` at `4–5` walls + `25–35%` Gyroid infill; **`959.5 g` / `2.12 lb`** 100%-solid CAD upper bound including `$7` `120×69×36 mm` heatsink + `$3` silicone pad + male `#10-32` brass studs + populated 6L PCBA — **`~700 g` lighter & `~$44–$55` cheaper** than Rev A `SK 49`!).
- **Mechanical & thermal engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/aircraft_40a_bus_enclosure/out/stl/`](../../cad/aircraft_40a_bus_enclosure/out/stl/) (`base_tray.stl`, `vented_lid.stl`, `cradle_leg_in.stl`, `cradle_leg_out.stl`)

---

## 1. Required Hangar Tools (Zero Metalwork, Zero Allen Keys!)

Only basic US avionics hand tools are required — **no hacksaws, no metal drills, no taps, no countersinks, no hex keys:**

- **Drill bit (2 sizes — plastic & composite bulkhead only):**
  - `#23` (`3.91 mm`, or `5/32"` `3.97 mm`) to chase the 4 lid screw holes in `vented_lid`
  - `13/64"` (`5.16 mm`) to drill the 4 `#10-32` mounting holes in your composite aircraft bulkhead
- **Drivers & sockets (3 everyday tools!):**
  - **`Phillips #1` / `#2`** screwdriver (`#4-40` PCB screws, `#6-32 × 1"` lid screws, `#8-32 × 3/4"` cradle-leg screws)
  - **`11/32"`** wrench or socket (`#8-32` cradle-leg Nylocs)
  - **`3/8"` deep nut driver / socket** (`#10-32` brass terminal jam nuts, `#10-32` cable Nylocs WITH lid ON, AND `#10-32` bulkhead hex bolts/Nylocs!)
- **Avionics consumables:**
  - Inch-pound torque driver (`4–35 in-lbf`), heavy-duty `6/8 AWG` PIDG ring-lug crimper, heat gun + dual-wall adhesive heat-shrink
  - `6 AWG` (`14V OUT`) & `8 AWG` (`28V IN`) `MIL-W-22759/16` (Tefzel) red/black twisted pairs + `1/4"`–`3/8"` flat tinned-copper RF ground braid
  - MIL-STD waxed lacing cord (`AA-52080`) or heat-stabilized Nylon 6/6 zip ties (`<= 3.5 mm` wide), paste wax / beeswax (first self-tap pass), torque-seal witness paste

---

## 2. 3D Printing & Post-Processing (`PA612-CF15` — 4 Support-Free STLs)

All four printed parts verify **`0.00 mm²` unsupported overhang** (`4,800` wall-thickness rays, `0` thin samples).

### Filament Prep & Recommended Slicer Profile (`PA612-CF15`)
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C @ 1.8 MPa / 175 °C @ 0.45 MPa`, `138 MPa` flex). *(Drop-in UL 94 V-0 alternates: `Bambu Lab PC FR` or `Polymaker Fiberon PPS-GF20`.)*
- **Drying (mandatory for nylon-CF):** Dry spool at **`70–80 °C`** (`8–12 h`, or up to `100 °C` per Polymaker Fiberon TDS) before printing and feed from a sealed dry box (`< 20% RH`).
- **Printer & slicer profile:**
  - **Nozzle & layer:** `0.4 mm` **hardened steel** (`270–290 °C`, brass wears out rapidly on 15% CF!), **`0.20 mm` layer height**, `0.45 mm` line width
  - **Build plate & fan:** Textured PEI w/ glue stick or Magigoo PA at **`45–50 °C`**, room-temp chamber (`<= 50 °C`), **part cooling fan `OFF` (`0%`)** for max Z-layer fusion
  - **Walls / Perimeters:** **`4–5` walls** (`1.6–2.0 mm` solid perimeter with `0.4 mm` nozzle) — guarantees **`1.8–2.0 mm` vented lid walls, every `#4-40`/`#6-32` self-tap screw boss, and the `3/8"` brass-stud hex pockets print 100% solid!**
  - **Infill (thick base, ear & cradle-foot sections only):** **`25–35%` Gyroid infill** (`5` top / `5` bottom layers) inside `base_tray`'s thicker floor/ears, `vented_lid`'s `4.4 mm` terminal divider, and the `5.0 mm` continuous-CF cradle legs — saves **`~20–25%` (`~50 g`) filament mass & print time** with zero loss in bolt-clamping or `20 G` crash strength!
  - **Supports:** **`OFF`** (`0.00 mm²` overhang on all 4 STLs!)

### Mandatory Build-Plate Orientations & Mass (Solid B-Rep vs. Realistic Sliced)

| STL File | Mandatory Orientation | Solid CAD Mass (100%) | Realistic Sliced Mass (`4–5` walls + `25–35%` Gyroid) | Why This Orientation Matters |
|---|---|---:|---:|---|
| `base_tray.stl` | **`+Z` up** (flat bottom on bed) | `87.34 g` | **`~66 g`** | Center `120×69` heatsink drop-in window, captive `3/8"` hex brass-stud pockets (`3.7 mm` floor), outer THT wells, `#4-40` PCB bosses & `#6-32` pilasters print `0.00 mm²` overhang. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat roof on bed) | `48.85 g` | **`~47 g`** | `2.0 mm` roof & walls print ~100% solid via `4–5` walls; IP2X exhaust slots, `D16`/`D17` LED ports, `4.4 mm` barrier & `40°` side louvers print support-free. |
| `cradle_leg_in.stl` | **`+Y` up (FLAT ON SIDE FACE!)** | `52.21 g` | **`~39 g`** | **CRITICAL:** Side-printing routes **continuous XY carbon fibers around every Z-bend & gusset (`25.7×` SF @ `20 G`!)**; `42°` teardrop bores & `40°` airflow window print `0.00 mm²` overhang. |
| `cradle_leg_out.stl` | **`+Y` up (FLAT ON SIDE FACE!)** | `52.21 g` | **`~39 g`** | Exact mirror continuous-CF side-print of `cradle_leg_in` (`0.00 mm²` overhang). |
| **Combined** | **4 STLs (support-free)** | **`240.59 g`** (`$16.84`) | **`~191 g`** (**`~$13.37`**) | Saves **`~50 g` (`-21%`)** filament & hours of print time with zero structural compromise! |

### Optional Post-Print Annealing & Bench Prep
1. **Optional `100 °C` post-print anneal (strongly recommended for `+70 °C` avionics bays):** Bake all 4 parts flat on a tray at **`100 °C` for `16 hours`**, then cool slowly inside the oven. Relieves print stress and unlocks the full **`175 °C` (`0.45 MPa`)** HDT ceiling (as-printed HDT is already `114 °C` @ `1.8 MPa`).
2. **Chase `vented_lid` 4 corner holes (Nihil Guide Step 25):** Chase the 4 corner lid screw holes in `vented_lid` with a **`#23` (`3.91 mm`)** drill bit at low RPM so `#6-32 × 1"` pan screws slip cleanly and pull `vented_lid` down tight.
3. **Pre-thread `base_tray` pilot bores on the bench:** Do NOT drill out the 6 `#4-40` PCB pilot bores (`2.42 mm`) or 4 `#6-32` lid pilaster bores (`2.98 mm`). Wax a spare screw and cut threads straight down once by hand before installing the PCB so zero polymer shavings ever touch electronics!

---

## 3. Off-the-Shelf Commodity Thermal Parts (Zero Machining!)

Order these two generic parts directly off Amazon, AliExpress, DigiKey, or McMaster — **drop straight in out of the box with zero cutting, drilling, or tapping:**

1. **Heatsink (`$6–$9`):** Search **`"120x69x36mm aluminum heatsink black"`** (`120.0 × 69.0 × 36.0 mm`, `16` longitudinal fins, `~297 g`, black-anodized `6063`). Verify outer dimensions are `<= 120.4 × 69.2 mm` so it slides cleanly into `base_tray`'s `120.8 × 69.4 mm` window.
   - *Thermal Envelope Reminder:* With `>= 1.0 m/s` avionics bay airflow, this `$7` heatsink runs **full `40 A` (`560 W`) @ `+70 °C`** (`T_hs ≈ 79–82 °C`, `+54 °C` FET margin); fanless (`0.0 m/s`) it runs `40 A` up to `+45 °C` or **`30–32 A` continuous @ `+70 °C`**. For a sealed dead-still `0.0 m/s` `+70 °C` full-`40 A` bay, swap to a generic **`250 × 100 × 25 mm`** black extrusion (`~$16–$22`) + single `6.0 -> 5.5 mm` `6 W/m·K` pad (still zero custom metal!).
2. **Dielectric Silicone Thermal Pad (`$2–$3`):** Generic **`120 × 62 × 1.5 mm` `6 W/m·K` silicone thermal pad** (`> 6 kVAC` dielectric rating, e.g., Gelid GP-Extreme / Thermalright Odyssey / Aairhut `120×120×1.5 mm` sheet cut in half with scissors = 2 units per `$5` sheet!).

---

## 4. Complete Mechanical + Thermal BOM & Production Batch COGS (`Qty 5 / Qty 25 / Qty 100`)

| Item | Qty / Unit | Specification / Supplier Reference | Qty 5 (ea) | Qty 25 (ea) | Qty 100 (ea) |
|---|---:|---|---:|---:|---:|
| **3D-Printed `PA612-CF15` (4 STLs)** | `~191 g` sliced (`240.6 g` solid) | Polymaker Fiberon `PA612-CF15` (`4–5` walls + `25–35%` Gyroid; `$34.99/500g` -> bulk) | `$13.37` | `$11.84` | `$10.31` |
| **Commodity Finned Heatsink** | 1 | Generic Amazon/AliExpress **`120 × 69 × 36 mm`** black anodized `6063` (0 holes!) | `$8.50` | `$7.00` | `$5.50` |
| **Dielectric Silicone Thermal Pad** | 1 | Commodity **`120 × 62 × 1.5 mm`** `6 W/m·K` silicone pad (`> 6 kVAC`, scissor-cut) | `$3.00` | `$2.40` | `$1.80` |
| **Male `#10-32` Brass Power Studs (`J1..J4`)** | 4 stacks (20 pcs) | `4×` `#10-32 × 3/4"` C36000 brass hex bolts + `4×` `#10` bronze Belleville washers + `4×` `#10-32` brass thin jam nuts + `4×` `#10` SS narrow washers + `4×` `#10-32` SS Nylocs | `$3.60` | `$2.80` | `$2.10` |
| **PCB `#4-40` & `H5` RF Ground Lug** | 13 pcs | `6× #4-40 × 3/8"` Phillips pan + `6× #4` narrow washers (18-8 SS) + `1×` copper `#4` ring lug | `$0.85` | `$0.62` | `$0.45` |
| **Lid `#6-32` Self-Tap Screws** | 4 | `#6-32 × 1"` Phillips #2 pan Type F / Plastite, 18-8 SS *(same SKU as 10 A!)* | `$0.55` | `$0.40` | `$0.28` |
| **Cradle Leg `#8-32` Clamps** | 12 pcs | `4× #8-32 × 3/4"` Phillips #2 pan + `4× #8` narrow washers + `4× #8-32` Nylocs (18-8 SS) | `$1.10` | `$0.82` | `$0.60` |
| **Composite Bulkhead `#10-32` Mounts** | 12 pcs | `4× #10-32 × 1"` SS hex bolts + `4× 5/8"` `AN970-3` SS fender washers + `4× #10-32` Nylocs | `$2.20` | `$1.65` | `$1.25` |
| **Total Mechanical + Thermal + HW COGS** | **61 HW + 4 STL + HS + Pad** | **Zero custom metal, zero Allen keys — saves `$44–$55+` & `-700 g` vs. Rev A!** | **`$33.17`** | **`$27.53`** | **`$22.29`** |

*Note:* 100%-solid CAD filament upper bound adds `+$3.47/$3.07/$2.68`. Single-prototype upfront retail 100-packs + 500 g spool + heatsink + pad (`~$115`) supplies enough hardware for **5–10+ units** (and pairs with the verified PCBA BOM in [`COST_AND_BUILD_SUMMARY.md`](../architecture/COST_AND_BUILD_SUMMARY.md) for total system COGS of **`$249 / $196 / $164`** at `Qty 5 / 25 / 100`!).

---

## 5. Step-by-Step Bench Assembly (Verified Nihil 31-Step Build Order)

1. **Load the `4×` Captive Male `#10-32` C36000 Brass Power Studs into `base_tray` (Step 1):**
   - Drop all **`4× #10-32 × 3/4"` C36000 solid brass hex bolts** straight into the four top-open `3/8"` (`9.75 mm` AF) anti-rotation hex pockets inside `base_tray` (`J1..J4` at `±96.0, ±15.5 mm`), **threaded shanks pointing straight UP!**
   - Verify each brass hex head seats flat against its `3.70 mm` solid insulating floor and cannot rotate.
2. **Seat the 40 A PCBA, Lock Brass Studs & Attach `H5` Copper `CHASSIS_RF` Lug (Steps 2–3):**
   - Lower the populated `aircraft_40a_bus` PCBA straight down onto the 4 upward-pointing brass studs (`Ø5.10 mm` PTHs) and 6 integral `PA612-CF15` `#4-40` bosses — orient **`-X` (`28V IN`)** left and **`H5 (-1.0, +37.5)`** toward `base_tray`'s `+Y` RF-lug exit notch!
   - **Pre-crimp your `1/4"`–`3/8"` flat tinned-copper RF ground braid (`<= 150 mm` / `6"`)** into the `#4` uninsulated tinned-copper ring lug BEFORE placing it on the PCB. Seat the lug flat onto bare ENIG pad **`H5 (-1.0, +37.5)`** pointing straight out the `+Y` notch.
   - Install **`6× #4` plain washers + `6× #4-40 × 3/8"` Phillips pan screws** into `H1..H6` (`H5` washer sits on top of the copper lug). Snug in a criss-cross sequence to **`0.45 N·m` (`4.0 in-lbf`)** — stop gently when seated!
   - **Permanently lock the `4×` male `#10-32` brass studs to the PCB:** On each stud (`J1..J4`), drop **`1× #10` silicon-bronze Belleville disc spring washer** (dome side UP!) directly onto the `13 mm` ENIG pad, then spin on **`1× #10-32` C36000 solid brass thin jam nut** and torque with a **`3/8"` deep nut driver** to **`2.0 N·m` (`18 in-lbf`)** while `base_tray`'s hex pocket reacts 100% of the torque! *(Zero twisting stress on PCB copper; Belleville maintains lifelong preload against FR-4 thermal creep!)*
3. **Install `vented_lid` (Steps 25–26):**
   - Confirm all 4 corner lid bores are chased `#23` (`3.91 mm`).
   - Align `vented_lid` so its **`Ø3.6 mm` `D16` / `D17` LED ports** align over the `+Y` status LEDs and the 4 open-top terminal bays sit cleanly around `J1..J4`.
   - Drive **`4× #6-32 × 1"` Phillips #2 pan self-tap screws** straight down in a criss-cross pattern to **`0.60 N·m` (`5.3 in-lbf`)** (`12.38 mm = 3.5× D` bite).
4. **Drop In the `1.5 mm` Silicone Pad, Commodity `120×69×36` Heatsink & Cradle Legs (Steps 27–29):**
   - Flip the closed enclosure upside down onto a clean bench mat (`vented_lid` roof down).
   - Peel both liners off the **`120 × 62 × 1.5 mm` `6 W/m·K` silicone pad** and center it flat onto the clean 2 oz B.Cu bottom thermal zone inside `base_tray`'s `120.8 × 69.4 mm` window.
   - Drop the **`120 × 69 × 36 mm` black-anodized heatsink** (flat baseplate against the silicone pad, 16 fins pointing UP toward you) straight into `base_tray`'s center window!
   - Seat **`cradle_leg_in`** (`-X`) and **`cradle_leg_out`** (`+X`) so their `5.0 mm` continuous-CF cradle arms rest cleanly across `8.0 mm` of each heatsink fin end and their upper bolt flanges align with `base_tray`'s `±X` ears.
   - Insert **`4× #8-32 × 3/4"` Phillips #2 pan screws** from `base_tray`'s top ears down through the cradle legs, add **`4× #8` narrow washers + `4× #8-32` Nylocs**, and tighten evenly (`1.8 N·m` / `16 in-lbf` with `Phillips #2` + `11/32"` wrench). As the 4 screws draw tight, the cradle legs positively compress the `1.5 mm` silicone pad to **`1.20 mm` (`20%` deflection)** with rock-solid `20 G` retention and ZERO heatsink holes!

---

## 6. Composite Bulkhead Installation, `6/8 AWG` Wiring & Pre-Flight Checkout

### Composite Bulkhead Mounting (`265.0 × 52.0 mm` Pattern, `8.0 mm` Open Fin Plenum)
- Drill **`4× 13/64"` (`5.2 mm`)** holes on an exact **`265.0 mm (X) × 52.0 mm (Y)`** (`10.433" × 2.047"`) rectangle in your avionics shelf or composite bulkhead.
- **Airflow orientation:** The `120 × 69 × 36 mm` heatsink's 16 fins run along the **`X` (`120 mm`) axis**, wide open at both ends (`44.2 mm` clear to each cradle leg!) and through the **`8.0 mm` air plenum** beneath all 16 fin tips. Orient the `X` axis parallel to avionics cooling airflow (or vertical on a bulkhead for natural chimney draft!).
- Drop **`4× #10-32 × 1"` SS hex bolts** straight down through the outboard cradle feet (`3/8"` socket clears `base_tray` ears!). Underneath the composite bulkhead, install **`4× 5/8"` (`15.88 mm` OD) `AN970-3` stainless fender washers** + **`4× #10-32` SS Nylocs** (`3.5 N·m` / `31 in-lbf`, `>= 2` full threads protruding past nylon collar; apply torque-seal).

### Composite Airframe RF Ground Strap & High-Current `6 / 8 AWG` Power Wiring (Lid Stays ON!)
- Bolt the free end of the `+Y` `H5` copper RF ground braid directly to your aircraft's **single-point avionics ground bus / RF reference plate** (`<= 150 mm` / `6"` run). *(Optional extra shielding tip: scrape a tiny spot of anodize on one outer fin corner of the `120×69×36` heatsink and add a short `#18` crimp lug jumper from the `H5` braid if desired for Faraday counterpoise coupling.)*
- Connect all 4 power cables directly onto the exposed **male `#10-32` C36000 brass studs** using a **`3/8"` deep nut driver WITH `vented_lid` INSTALLED:**

| End | Stud | Net | Recommended Wire (`MIL-W-22759/16`) | Ring Lug, Hardware & Torque |
|---|---|---|---|---|
| **`-X` (Input)** | `J1` (`+Y`) | **`+28V_IN`** (`20 A` cont / `25 A` CB) | `8 AWG` Red, twisted tightly with `J2` | Insulated `#10` PIDG lug + `#10` SS washer + `#10-32` SS Nyloc (`2.5 N·m` / `22 in-lbf`) |
| **`-X` (Input)** | `J2` (`-Y`) | **`RTN_28V`** | `8 AWG` Black, twisted tightly with `J1` | Insulated `#10` PIDG lug + `#10` SS washer + `#10-32` SS Nyloc (`2.5 N·m` / `22 in-lbf`) |
| **`+X` (Output)** | `J3` (`+Y`) | **`+14V_OUT`** (`40 A` cont / `50 A` CB) | `6 AWG` Red, twisted tightly with `J4` | Insulated `#10` PIDG lug + `#10` SS washer + `#10-32` SS Nyloc (`2.5 N·m` / `22 in-lbf`) |
| **`+X` (Output)** | `J4` (`-Y`) | **`RTN_14V`** | `6 AWG` Black, twisted tightly with `J3` | Insulated `#10` PIDG lug + `#10` SS washer + `#10-32` SS Nyloc (`2.5 N·m` / `22 in-lbf`) |

- Cover every ring-lug crimp barrel with dual-wall adhesive heat-shrink and lash the exiting `6/8 AWG` twisted pairs firmly through `vented_lid`'s `42°` central-barrier lacing slots so zero harness vibration loads the studs.

### Pre-Flight Electrical & Thermal Verification Checklist
- [ ] **Dielectric isolation (MANDATORY BEFORE POWER-UP!):** Using a DMM / megohmmeter (`>= 100 VDC`), verify **`> 10 MΩ`** from EVERY male brass stud (`J1, J2, J3, J4`) to the `120 × 69 × 36 mm` heatsink AND to the `H5` `CHASSIS_RF` braid!
- [ ] **RF ground bond check:** Verify **`< 0.05 Ω`** from the free end of the `H5` copper braid to the PCB `BMI-S-207` RF shield can.
- [ ] **No-load bring-up:** Power up via current-limited `28.0 VDC` bench supply (`2 A` limit) -> confirm **Green `D16` (`14V_OK`)** visible through left roof port, **Red `D17` (`FAULT`)** off, `V_out ≈ 13.8–14.0 VDC`.
- [ ] **40 A thermal soak & VHF COM sweep:** Run `40 A` continuous (`560 W`) with realistic avionics bay airflow (`>= 1.0 m/s`) for `45 min` -> verify heatsink baseplate stays `<= 12–15 °C` above ambient (`<= 82 °C` projected @ `+70 °C`), brass studs stay cool (`< +5 °C` rise), and VHF COM (`118–137 MHz`, squelch broken) is dead quiet!
