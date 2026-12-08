# 40 A (560 W) Bus Converter Enclosure — Zero-CNC Hangar Fabrication, Assembly & Installation Guide

This is the complete builder's handbook for printing, drilling/tapping, assembling, wiring, and flight-installing the **Zero-CNC `PA612-CF15` + US SAE + `SK 49 100 SA`** composite-airframe enclosure for the `aircraft_40a_bus` 40 A (560 W) converter.

- **Zero CNC machining, zero brass heat-set inserts, zero loose machined spacers!** Every metal operation requires only a hacksaw/bandsaw, hand drill (or drill press), and `#4-40` + `#8-32` taps.
- **Total flight-ready weight:** **`1,658.2 g` (`3.66 lb`)** (`119.0 g` printed `PA612-CF15` + `880.0 g` `SK 49 100 SA` + `199.9 g` bar stock/pad/SAE hardware + `459.3 g` populated PCBA).
- **Mechanical & thermal engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/aircraft_40a_bus_enclosure/out/stl/`](../../cad/aircraft_40a_bus_enclosure/out/stl/) (`lower_collar.stl`, `vented_lid.stl`, `air_gap_foot_in.stl`, `air_gap_foot_out.stl`)

---

## 1. Required Hangar Tools, Drills & Taps

- **Cutting & metal prep:**
  - Hacksaw, miter saw (non-ferrous blade), or bandsaw + flat file (to cut `1/8" × 2-1/2"` 6061 flat bar to `5.25"`)
  - Center punch, calipers/ruler, cutting fluid (WD-40 or Tap Magic Aluminum)
  - Maroon Scotch-Brite pad or `Ø8–11 mm` brass wire wheel (to remove black anodize at the 7 RF-bond spot-faces) + conductive antioxidant (`Alodine 1201` pen or `Noalox / Penetrox`)
- **Drills & taps (US imperial):**
  - `#43` (`2.26 mm`) tap drill + **`#4-40 UNC` plug & bottoming taps** (`10×` holes in `SK 49`)
  - `#29` (`3.45 mm`) tap drill + **`#8-32 UNC` plug tap** (`5×` thru-holes in `SK 49`)
  - `#31` (`3.05 mm`, or `1/8"` `3.18 mm`) clearance drill + **`82°` countersink** (for the 4 holes in the `1/8"` spreader bar + chasing the 6 integral `#4-40` sleeves in `lower_collar`)
  - `#23` (`3.91 mm`, or `5/32"` `3.97 mm`) clearance drill (to chase the 4 lid screw holes in `vented_lid`)
  - `13/64"` (`5.16 mm`) drill (for the 4 composite bulkhead `#10-32` mounting holes)
- **Drivers & sockets:**
  - `3/32"` hex key (`#4-40` PCB clamps), `9/64"` hex key (`#8-32` air-gap feet & bare-`SK 49` RF lug), `5/32"` hex key (`#10-32` bulkhead studs)
  - `Phillips #2` screwdriver (`#6-32 × 1"` lid screws + `#4-40 × 3/8"` spreader flatheads)
  - **`3/8"` deep socket** (`#10-32` Nylocs & Rev B Keystone `8196` terminals) + **`8 mm` deep socket** (Rev A Würth `74650195` M5 terminal bolts)
  - Inch-pound torque driver (`5–35 in-lbf`), blue Loctite `242` (removable), torque-seal witness paste, heavy-duty `6/8 AWG` ring-lug crimper, thermal paste (thin film under bar stock)

---

## 2. 3D Printing & Annealing (`PA612-CF15` — 4 Support-Free Parts)

All four printed parts verify **`0.00 mm²` unsupported overhang** and **`>= 2.00 mm`** minimum wall thickness.

### Filament Prep & Slicer Settings
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C @ 1.8 MPa / 175 °C @ 0.45 MPa`, `138 MPa` flex).
- **Drying (mandatory):** **`100 °C` for `10 hours`** before printing; feed from a dry box (`< 20% RH`).
- **Printer settings:** `0.4 mm` **hardened steel** nozzle at `270–290 °C`, `45–50 °C` textured PEI bed w/ glue stick or Magigoo PA, room-temp chamber, **cooling fan `OFF` (`0%`)**, `0.20 mm` layers, `0.45 mm` line width, **`5` perimeters**, `5` top/bottom layers, `35%` gyroid infill (`60%` gyroid or `6` perimeters recommended on the 2 air-gap feet for maximum `20 G` stiffness!), **Supports: `OFF`**.

### Mandatory Build-Plate Orientations

| STL File | Orientation | Printed Mass | Why This Orientation Matters |
|---|---|---:|---|
| `lower_collar.stl` | **`+Z` up** (flat bottom rim on bed) | `16.38 g` | Open perimeter collar, 6 integral `3/16"` PCB spacer sleeves, lower intake notches & `#6-32` pilot bores print support-free. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat roof on bed) | `51.70 g` | Top exhaust slots, `D16/D17` LED ports, `4.4 mm` terminal divider, `42°` side louvers & lacing slots print support-free. |
| `air_gap_foot_in.stl` | **`+Y` up (FLAT ON SIDE FACE!)** | `24.65 g` | **CRITICAL:** Laying the Z-foot on its `Y` side routes **continuous XY carbon fibers around every bend and gusset** (giving **`20.5×` SF @ `20 G`**!). Teardrop bores and the `42°` RF-lug window print with `0.00 mm²` overhang. |
| `air_gap_foot_out.stl` | **`+Y` up (FLAT ON SIDE FACE!)** | `26.29 g` | Same continuous-fiber side-print as `air_gap_foot_in` (`0.00 mm²` overhang). |

### Mandatory Annealing & Post-Print Hole Prep
1. **MANDATORY Annealing (`100 °C` / `16 hours`):** Because `SK 49 100 SA` can reach `91.7 °C` at `40 A` continuous in a `+70 °C` still-air bay, **always anneal all 4 `PA612-CF15` parts at `100 °C` for `16 hours`** (cool slowly in the oven). This crystallizes the polyamide matrix to its full **`175 °C` (`0.45 MPa`)** HDT so the feet and collar remain rock-solid indefinitely.
2. **Chase `lower_collar` 6 spacer sleeves (Nihil Guide Step 2):** Chase all 6 integral `3/16"` spacer sleeve holes with a **`#31` (`3.05 mm`)** drill bit so `#4-40 × 1/2"` SHCS slide cleanly through without binding.
3. **Chase `vented_lid` 4 lid corners (Nihil Guide Step 29):** Chase all 4 corner lid holes with a **`#23` (`3.91 mm`)** drill bit. Do NOT drill the 4 `#6-32` pilot bores (`2.98 mm`) in `lower_collar` — pre-thread them gently once by hand with a waxed `#6-32` screw on the bench!

---

## 3. Zero-CNC Metalwork — `SK 49 100 SA` Drill/Tap Map & Plain Bar Stock Prep

### A. Fischer Elektronik `SK 49 100 SA` (`250.0 × 100.0 × 28.0 mm`) — 15-Hole Coordinate Template

Datum `(X = 0, Y = 0)` is the **exact geometric center of the flat top baseplate** (`X ∈ [-125, +125]`, `Y ∈ [-50, +50]`; `28` fins run parallel to the `Y` axis):

| Group | Qty | `(X, Y)` Coordinates (mm) | Tap & Drill | Depth / Fin Channel | Bare Aluminum Spot-Face? |
|---|---:|---|---|---|---|
| **PCB `CHASSIS_RF` Clamps (`H1..H6`)** | 6 | `(-100.5, ±37.5)`, `(-1.0, ±37.5)`, `(+100.5, ±37.5)` | **`#4-40 UNC`** (`#43` / `2.26 mm` drill) | **Blind `5.5 mm`** (use drill stop + bottoming tap; stays inside `6.0 mm` baseplate!) | **YES — `Ø8 mm`** bright bare aluminum ring around each hole + Alodine/Noalox! |
| **Spreader Bar Clamps** | 4 | `(-63.6, ±21.0)`, `(+63.2, ±21.0)` | **`#4-40 UNC`** (`#43` / `2.26 mm` drill) | **Thru-hole `6.0 mm`** (breaks cleanly into open Fin Channels `6` & `20`!) | No (thin film thermal grease under bar) |
| **Air-Gap Feet (`IN` & `OUT`)** | 4 | `(-118.73, ±28.0)`, `(+118.73, ±28.0)` | **`#8-32 UNC`** (`#29` / `3.45 mm` drill) | **Thru-hole `6.0 mm`** (breaks cleanly into open Fin Channels `0` & `26`!) | No |
| **Bare-`SK 49` RF Ground Lug** | 1 | **`(-118.73, 0.0)`** (`-X` 28V IN end) | **`#8-32 UNC`** (`#29` / `3.45 mm` drill) | **Thru-hole `6.0 mm`** (open Fin Channel `0`) | **YES — `Ø11 mm`** bright bare aluminum pad + Alodine/Noalox! |

*Tip:* Clean ALL aluminum swarf out of every tapped hole and fin valley with compressed air and isopropyl alcohol before electrical assembly!

### B. Off-the-Shelf `1/8" × 2-1/2"` `6061-T6` Thermal Spreader Bar (Zero CNC!)
1. Cut a piece of standard **`1/8" × 2-1/2"` (`3.18 × 63.50 mm`) `6061-T6` aluminum flat bar stock** to **`5.25"` (`133.4 mm`)** long. File and deburr all cut edges dead flat so nothing can scratch the PCB soldermask or gap pad.
2. Mark and drill **`4× #31` (`3.05 mm` or `1/8"`)** clearance holes `3.3 mm` (`0.130"`) inboard from each short end and `±21.0 mm` (`±0.827"`) off the bar's longitudinal centerline (matches `SK 49`'s `(-63.6/+63.2, ±21.0)` tapped holes with `bar center X = -0.25 mm`).
3. Countersink all 4 holes on the **top face** with an **`82°` countersink** deep enough that `#4-40 × 3/8"` flathead screw heads sit **`0.1–0.2 mm` sub-flush**.

### C. Dielectric Thermal Pad & `Formex GK-17` THT Insulators
- Cut **`Henkel/Bergquist GP5000S35-0.080-02-0816`** (`2.032 mm` thick, `5.0 W/m·K`, `>5,000 VAC`, UL 94 V-0) to **`120.0 × 62.0 mm`**. *(Qty-1 budget option: **`T-Global TG-A6200` `2.0 mm`**, `6.2 W/m·K`, `>6 kV/mm`, DigiKey ~$12 for a `100×100 mm` piece — splice two `60×62 mm` halves cleanly side-by-side with zero gap.)*
- Cut **2× `0.50 mm` UL 94 V-0 `Formex GK-17`** (`>15 kV`) rectangular sheets to **`37.0 × 62.0 mm`** (protects all `L1/L11/L12/J1..J4` outer THT solder tails with `1.06 mm` air gap + `0.50 mm` solid dielectric).

---

## 4. Complete Mechanical BOM & Cost Rollup (Qty 1 vs. Qty 5)

| Item | Qty | Specification / Supplier Reference | Qty 1 Est. | Qty 5 (per unit) |
|---|---:|---|---:|---:|
| **3D-Printed `PA612-CF15` (4 STLs)** | `119.0 g` | Polymaker Fiberon `PA612-CF15` (`$34.99 / 500 g` -> `$0.070/g`) | `$8.33` | `$8.33` |
| **Extruded Finned Heatsink** | 1 | **Fischer Elektronik `SK 49 100 SA`** (`250×100×28 mm`, DigiKey / Mouser / TME) | `$46.00` | `$41.00` |
| **Plain `6061-T6` Spreader Bar** | 1 | `1/8" × 2-1/2"` 6061-T6 bar stock cut to `5.25"` (McMaster `8975K614` 1 ft = `$12`) | `$6.00` | `$3.00` |
| **High-k Insulating Gap Pad** | 1 | Bergquist `GP5000S35-0.080` (`120×62 mm` from `8×16"` sheet) / *Qty 1: `TG-A6200` 2 mm* | `$14.00` *(budget)* / `$24` | `$18.00` |
| **THT Dielectric Barriers** | 2 | `0.50 mm` UL 94 V-0 `Formex GK-17` (`37×62 mm` each) | `$2.00` | `$0.80` |
| **PCB & Bar `#4-40` Hardware** | 16 pcs | `6× #4-40×1/2"` SHCS + `6× #4` star/narrow washers + `4× #4-40×3/8"` `82°` flathead (18-8 SS) | `$2.20` | `$1.30` |
| **Lid `#6-32` Self-Tap Screws** | 4 | `#6-32 × 1"` pan-head Phillips #2 Type F / Plastite, 18-8 SS *(same SKU as 10 A!)* | `$0.90` | `$0.55` |
| **Air-Gap Feet & RF Lug `#8-32`** | 11 pcs | `4× #8-32×1/2"` SHCS + `1× #8-32×3/8"` SHCS + `5× #8` washers + `1×` copper `#8` ring lug | `$2.40` | `$1.50` |
| **Composite Bulkhead `#10-32`** | 12 pcs | `4× #10-32×1"` SHCS + `4× 5/8"` `AN970-3` fender washers + `4× #10-32` Nylocs (18-8 SS) | `$3.60` | `$2.20` |
| **Total Enclosure + Thermal + HW** | **Zero CNC!** | **Saves `~$60+` and `-50 g` vs. CNC bracket/spreader baseline** | **`~$85.43`** | **`~$76.68 / unit`** |

---

## 5. Step-by-Step Bench Assembly (Verified Nihil 39-Step Build Order)

1. **Mount the Spreader Bar & Dielectric Barriers onto `SK 49 100 SA` (Steps 1–6):**
   - Degrease `SK 49`'s top plate with IPA and verify the 7 bare-aluminum RF spot-faces (`H1..H6` + `(-118.73, 0.0)`) are bright and treated with Alodine/Noalox.
   - Apply a paper-thin, even smear of silicone-free thermal grease across the center `133 × 63.5 mm` footprint of `SK 49` (keep grease well clear of the 6 `H1..H6` spot-faces!).
   - Place `spreader_bar` centered at `X = -0.25, Y = 0` and fasten its 4 outer tabs with **`4× #4-40 × 3/8"` `82°` flathead screws** (`0.65 N·m` / `5.8 in-lbf`, Phillips #2). Run a straightedge over the bar to confirm all 4 flathead screws sit flush/sub-flush!
   - Place both **`Formex GK-17`** (`37 × 62 mm`) sheets in the outer IN/OUT troughs (`|X| = 67.5..104.5 mm`), held flat with a tiny dot of high-temp Kapton tape or acrylic transfer tape on the edges.
   - Lower the prepped **`lower_collar`** (`#31` drilled sleeves) straight onto `SK 49`'s top rim so all 6 integral `3/16"` spacer sleeves align dead-center over `H1..H6`.
2. **Apply `GP5000S35-0.080` & Clamp the 40 A PCBA (Step 7):**
   - Peel one protective liner off the `120 × 62 mm` `GP5000S35-0.080` gap pad and press it smoothly onto the flat top of `spreader_bar` (strictly inside `X = -60.25..+59.75 mm`, completely clear of the 4 outer countersunk screws!), then peel the top liner.
   - Lower the populated `bus_40a_pcba` (`-X` `28V IN` toward the `(-118.73, 0)` RF-lug end!) straight down onto `lower_collar`'s 6 integral `3/16"` spacer sleeves.
   - Drop **`6× #4` narrow / internal-tooth stainless washers** and **`6× #4-40 × 1/2"` SHCS** into `H1..H6`. Tighten gradually in a 3-stage criss-cross sequence (`H5/H6` center first, then `H1/H4`, then `H2/H3`) with a `3/32"` hex key up to **`0.70 N·m` (`6.2 in-lbf`)** — this evenly compresses `GP5000S35` to `1.59 mm` and locks all 6 `CHASSIS_RF` pads to `SK 49` (`< 1.5 mΩ`)!
3. **Install `vented_lid` (Steps 29–30):**
   - Confirm the 4 lid corner holes are drilled `#23` (`3.91 mm`).
   - Align `vented_lid` so its two **`Ø4.2 mm` LED ports** sit directly over `D16` (`14V_OK` green) and `D17` (`FAULT` red) on the `+Y` side, and lower it cleanly over `lower_collar`.
   - Drive **`4× #6-32 × 1"` pan-head self-tapping screws** (`0.60 N·m` / `5.3 in-lbf`, Phillips #2) into `lower_collar`'s corner pilasters (`10.3 mm = 2.93× D` thread bite).
4. **Bolt on Both Side-Printed `PA612-CF15` `8 mm` Air-Gap Feet (Steps 31–32):**
   - Seat `air_gap_foot_in` (the foot with the **`42°` center RF-lug access window**) on the **`-X` (`28V IN`)** end of `SK 49`, and `air_gap_foot_out` on the **`+X` (`14V OUT`)** end.
   - Fasten each foot with **`2× #8-32 × 1/2"` SHCS + `#8` narrow washers** + a drop of **blue Loctite 242**, torquing to **`1.8 N·m` (`16 in-lbf`)** with a `9/64"` hex key (`6.0 mm` full thread engagement in `SK 49`).
5. **Install the Bare-`SK 49` Single-Point RF Ground-Strap Lug (Step 33):**
   - Pre-crimp your `1/4"`–`3/8"` flat tinned-copper RF ground braid (`<= 150 mm` / `6"` long) into the **tinned copper `#8` ring lug**.
   - Place the lug directly onto the bare spot-faced `SK 49` land at **`(-118.73, 0.0)`** inside `air_gap_foot_in`'s center window, pointing the crimp barrel toward **`-Y`** (cleanly out the open window slot!).
   - Install **`1× #8` narrow washer + `#8-32 × 3/8"` SHCS** and torque metal-to-metal to **`2.0 N·m` (`18 in-lbf`)** with a `9/64"` hex key.

---

## 6. Composite Bulkhead Installation, High-Current Wiring & Bench Checkout

### Composite Bulkhead Mounting (`8.0 mm` Open Fin Plenum)
- Drill **4× `13/64"` (`5.2 mm`)** mounting holes on an exact **`279.0 mm (X) × 52.0 mm (Y)`** (`10.984" × 2.047"`) pattern in your composite bulkhead or avionics shelf.
- **Airflow orientation (important!):** `SK 49`'s 28 fins run along the **`Y` (`100 mm`) axis**. Wherever feasible, mount the unit on a **vertical bulkhead with the `Y` axis vertical** (natural chimney draft!) OR ensure unobstructed bay air can sweep freely across the `±Y` faces and through the **`8.0 mm` plenum** beneath all 28 fin tips. Never block the `±Y` fin openings with foam or wire bundles!
- Insert **`4× #10-32 × 1"` SHCS** straight down through the lower foot flanges (`5/32"` hex key). On the backside of the composite bulkhead, place **`4× 5/8"` (`15.88 mm` OD) `AN970-3` stainless fender washers** (prevents crushing fiberglass/carbon honeycomb skins!) and **`4× #10-32` Nylocs**, torquing to **`3.5 N·m` (`31 in-lbf`)** with a `3/8"` socket (`>= 2` full threads past nylon insert; apply torque-seal!).

### Composite Airframe RF Ground Strap & High-Current `6 / 8 AWG` Power Wiring
- Bolt the free end of the bare-`SK 49` `#8` RF ground braid directly to your aircraft's **single-point avionics ground bus / RF reference plate** (`<= 150 mm` / `6"` run).
- All 4 power terminals sit inside shrouded open-top bays accessible with a straight-down **`8 mm` (Rev A M5)** or **`3/8"` (Rev B Keystone `8196` `#10-32`)** deep socket **WITH `vented_lid` INSTALLED**:

| End | Terminal | Net | Recommended Aircraft Wire (`MIL-W-22759/16`) | Ring Lug & Torque |
|---|---|---|---|---|
| **`-X` (RF Lug End)** | `J1` (`+Y`) | **`+28V_IN`** (`20 A` cont / `25 A` CB) | `8 AWG` Red, twisted tightly with `J2` | Heavy-duty insulated `M5` / `#10` lug (`2.5 N·m` / `22 in-lbf`) |
| **`-X` (RF Lug End)** | `J2` (`-Y`) | **`RTN_28V`** | `8 AWG` Black, twisted tightly with `J1` | Heavy-duty insulated `M5` / `#10` lug (`2.5 N·m` / `22 in-lbf`) |
| **`+X` (Output End)** | `J3` (`+Y`) | **`+14V_OUT`** (`40 A` cont / `50 A` CB) | `6 AWG` Red, twisted tightly with `J4` | Heavy-duty insulated `M5` / `#10` lug (`2.5 N·m` / `22 in-lbf`) |
| **`+X` (Output End)** | `J4` (`-Y`) | **`RTN_14V`** | `6 AWG` Black, twisted tightly with `J3` | Heavy-duty insulated `M5` / `#10` lug (`2.5 N·m` / `22 in-lbf`) |

- Cover every ring-lug barrel completely with dual-wall adhesive heat-shrink and lash the exiting `6 AWG` / `8 AWG` twisted pairs firmly onto `vented_lid`'s integral `42°` cable-lacing slots so zero harness load acts on the PCB terminals.

### Pre-Flight Electrical & Thermal Verification Checklist
- [ ] **Dielectric isolation (MANDATORY BEFORE POWER-UP!):** Using a DMM / megohmmeter (`>= 100 VDC`), verify **`> 10 MΩ`** from EVERY power terminal (`J1, J2, J3, J4`) to `SK 49 100 SA`! (Confirms zero stray swarf, zero pinched `GP5000S35` pad, and intact `Formex GK-17` THT barriers.)
- [ ] **RF counterpoise continuity:** Verify **`< 0.02 Ω`** from the bare-`SK 49` copper RF ground braid directly to `SK 49` fins and to the PCB `H1..H6` `#4-40` screw heads / `BMI-S-207` RF shield can.
- [ ] **No-load bring-up:** Power up via current-limited `28.0 VDC` bench supply (`2 A` limit) -> confirm **Green `D16` (`14V_OK`)** visible through left roof port, **Red `D17` (`FAULT`)** off, `V_out ≈ 13.8–14.0 VDC`.
- [ ] **Full-load 40 A thermal soak & VHF COM sweep:** Run `40 A` continuous (`560 W`) for `45 min` in still room air -> verify `SK 49` baseplate rise `<= 22 °C` above ambient (`<= 92 °C` projected at `+70 °C` bay), zero fastener creep, and clean VHF COM (`118–137 MHz`) squelch-open quieting!
