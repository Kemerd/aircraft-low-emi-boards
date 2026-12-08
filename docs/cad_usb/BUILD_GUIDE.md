# Aircraft Ultra-Low-EMI USB-C Charger Enclosure — Hangar Build, Assembly & Installation Guide

This is the step-by-step builder's guide for printing, assembling, wiring, and installing the **thumb-drive `PA612-CF15` + US SAE Phillips-only** housing for the `aircraft_usb_charger` Rev B (`58.0 × 26.0 mm`) QC 3.0 / USB-PD 3.0 aircraft charger.

- **Zero CNC machining, zero brass heat-set inserts, zero Allen/hex keys!**
- **Total flight-ready weight:** **`41.3 g` (`1.46 oz`)** including populated 4-layer PCBA (`16.8 g` printed `PA612-CF15` + `14.9 g` US SAE stainless hardware).
- **Mechanical & thermal engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/aircraft_usb_charger_enclosure/out/stl/`](../../cad/aircraft_usb_charger_enclosure/out/stl/) (`base_tray.stl`, `vented_lid.stl`)

---

## 1. Required Tools & Consumables (Zero Allen Keys!)

- **Drill bit (1 size):** `#23` (`3.91 mm`, or `5/32"` `3.97 mm`) to chase the 4 lid screw clearance holes in `vented_lid`.
- **Hand tools (3 common tools only):**
  - `Phillips #1` screwdriver (`4× #2-56 × 1/4"` PCB corner screws)
  - `Phillips #2` screwdriver (`6× #6-32 × 5/8"` — covers BOTH the 4 lid screws AND both airframe mounting ears!)
  - `5/16"` nut driver or wrench (`2× #6-32` airframe Nyloc locknuts)
- **Wiring & consumables:**
  - `18 AWG` `MIL-W-22759/16` (Tefzel) red/black twisted pair (`J1` flying leads, pre-soldered before housing install)
  - Waxed lacing cord (`AA-52080`) or miniature heat-stabilized Nylon 6/6 zip ties (`<= 2.2 mm` wide)
  - Paste wax / beeswax (lubricates first self-tap thread cut in `PA612-CF15`) & torque-seal witness paste

---

## 2. 3D Printing & Bench Post-Processing (`PA612-CF15`)

Both STLs verify **`0.00 mm²` unsupported overhang** and print in `< 45 minutes` combined on any modern enclosed or open-frame FDM printer with a hardened nozzle!

### Filament Prep & Slicer Settings
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C / 175 °C`, `138 MPa` flex — **`16.8 g` = `$1.18`/unit**!). *(UL 94 V-0 alternates: `Bambu Lab PC FR` or `Polymaker Fiberon PPS-GF20`.)*
- **Drying (mandatory):** Dry spool at **`100 °C` for `10 hours`** before printing and print from a dry box (`< 20% RH`).
- **Printer settings:** `0.4 mm` **hardened steel** nozzle at `270–290 °C`, `45–50 °C` textured PEI bed w/ glue stick or Magigoo PA, room-temp chamber, **cooling fan `OFF` (`0%`)**, `0.20 mm` layers, `0.45 mm` line width, **`5` perimeters**, `5` top/bottom layers, `35%` gyroid infill, **Supports: `OFF`**.

### Build-Plate Orientations

| STL File | Build-Plate Orientation | Printed Mass | Notes |
|---|---|---:|---|
| `base_tray.stl` | **`+Z` up** (flat bottom on bed) | `10.22 g` | Integral wall-fused `#2-56` corner bosses, `#6-32` pilasters, `-X` tie lip, `+X` lower USB-C bay & `#6-32` ears print support-free. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat roof on bed) | `6.57 g` | Top exhaust slots, `D3`/`D4` LED ports, `J3`/`J4` vertical plug bays, upper USB-C bay & `40°` diamond side louvers print support-free. |

### Annealing & Post-Print Bench Prep
1. **Anneal (`100 °C` / `16 hours` recommended):** Unlocks the full **`175 °C` (`0.45 MPa`)** HDT for hot sunlit wing bays and overhead glareshields.
2. **Chase `vented_lid` 4 corner holes (Nihil Guide Step 10):** Chase the 4 corner holes in `vented_lid` with a **`#23` (`3.91 mm`)** drill bit by hand at low speed so the `#6-32 × 5/8"` pan screws slip cleanly and pull the lid tight.
3. **Pre-thread `base_tray` on the bench:** Do NOT drill out the `base_tray` pilot bores (`1.86 mm` for `#2-56`, `2.98 mm` for `#6-32`). Wax a spare screw and pre-cut threads straight down once before installing the PCB, then blow out any polymer dust.

---

## 3. Production Unit Cost Rollup (Batch COGS: Qty 5 / Qty 25 / Qty 100)

Per-unit enclosure & hardware COGS for small-to-medium production batches (excluding the populated PCBA):

| Item | Qty / Unit | Specification / Supplier | Qty 5 (ea) | Qty 25 (ea) | Qty 100 (ea) |
|---|---:|---|---:|---:|---:|
| **3D-Printed `PA612-CF15` (2 STLs)** | `16.8 g` | Polymaker Fiberon `PA612-CF15` (`$34.99 / 500 g` retail -> bulk spool) | `$1.18` | `$1.05` | `$0.92` |
| **`#6-32 × 5/8"` Pan Screws (Lid + Ears)** | 6 | ASME B18.6.3 `#6-32 × 5/8"` Phillips #2 pan, 18-8 SS (McMaster `91772A151`) | `$0.54` | `$0.42` | `$0.30` |
| **`#6` Washers & `#6-32` Nylocs** | 2 + 2 | ANSI B18.22.1 `#6` narrow + ASME B18.16.6 `#6-32` Nyloc, 18-8 SS | `$0.28` | `$0.20` | `$0.14` |
| **`#2-56 × 1/4"` Pan PCB Screws** | 4 | ASME B18.6.3 `#2-56 × 1/4"` Phillips #1 pan, 18-8 SS (McMaster `91772A077`) | `$0.32` | `$0.24` | `$0.16` |
| **Total Mechanical + Hardware COGS** | **14 pcs + 2 STL** | **Zero CNC, zero inserts, zero Allen keys, 3 fastener SKUs total!** | **`$2.32`** | **`$1.91`** | **`$1.52`** |

*Single-prototype note:* Buying first-time retail 100-packs of stainless screws plus a 500 g spool of `PA612-CF15` (~`$55` upfront) yields enough filament and hardware for **~25–30 enclosures**!

---

## 4. Step-by-Step Bench Assembly (Verified Nihil 15-Step Order)

1. **Prep the `aircraft_usb_charger` Rev B PCBA:**
   - Ensure **`SH1` (`Laird BMI-S-202-F`/`-C`)** RF shield frame & snap-on lid are soldered and **`J1` `18 AWG` Tefzel red (`+14V_IN`, Pin 1 `+Y`) and black (`GND_IN`, Pin 2 `-Y`) twisted-pair flying leads** are cleanly soldered, cleaned of flux, and insulated with a short sleeve of heat-shrink right up to the board edge.
   - *(Optional):* Populate `J3` (`PHD-2*4A` panel QC/PD breakout) and/or `J4` (remote ON/OFF header) ONLY if your install uses an external panel USB-C jack or cockpit ON/OFF toggle (`USE J2 OR J3` — never both simultaneously!).
2. **Seat & Fasten the PCBA inside `base_tray` (Steps 1–2):**
   - Route the `18 AWG` `J1` twisted pair straight out the **`-X` U-slot** (`base_tray` end with the integrated lacing lip) and lower the PCBA onto the 4 integral wall-fused `PA612-CF15` corner bosses (`+X` USB-C `J2` sits dead-flush at the `13.4 mm` right-edge bay!).
   - Drive **`4× #2-56 × 1/4"` Phillips #1 pan-head screws** straight down into the 4 corners (`0.25 N·m` / `2.2 in-lbf` — stop gently when seated; the plastic thread is the limit).
   - **Lash the `J1` flying leads:** Immediately tie the `18 AWG` twisted pair firmly onto the `-X` strain-relief lip through the twin `2.2 × 3.2 mm` vertical lacing slots using waxed lacing cord or two miniature zip ties so pulling the wire transmits zero force to `J1`'s solder joints!
3. **Close `vented_lid` (Steps 10–11):**
   - Confirm the 4 corner lid holes are chased `#23` (`3.91 mm`).
   - Align `vented_lid` so its **`13.4 mm` USB-C upper notch sits over `J2` (`+X`)** and its **`J3`/`J4` roof bays & `D3`/`D4` LED ports sit on the `-Y` side**. Lower cleanly until the internal alignment rails slip home with zero bind.
   - Drive **`4× #6-32 × 5/8"` Phillips #2 pan-head screws** in a criss-cross pattern (`0.55 N·m` / `4.9 in-lbf`, `9.3 mm = 2.64× D` bite into `base_tray`).

---

## 5. Aircraft Installation, Wiring & Pre-Flight Checkout

### Mounting Pattern (`2×` Holes Only!)
- Drill **2× `Ø4.0–4.3 mm` (`#18` or `11/64"`)** holes **`42.8 mm` (`1.685"`) apart** on any flat shelf, overhead cockpit console, wingtip rib flange, or instrument panel sub-bracket (panel thickness `1.0–5.0 mm`).
- Fasten using the remaining **`2× #6-32 × 5/8"` Phillips #2 pan-head screws** (same SKU as the lid!) from above, with **`2× #6` stainless washers** and **`2× #6-32` Nyloc locknuts** underneath (`1.1 N·m` / `10 in-lbf` with `Phillips #2` + `5/16"` nut driver; apply torque-seal witness stripe).

### Power & USB-C Connections
- Connect the `-X` `18 AWG` twisted pair (`J1` red `+14V_IN` / black `GND_IN`) to the `14 V` regulated output of your primary `aircraft_28v_14v_sc` / `aircraft_40a_bus` converter (protected by a `5 A` circuit breaker or inline fuse).
- Plug any standard or heavy braided aviation USB-C cable straight into the `+X` **`13.4 × 7.8 mm` relief bay** until it clicks flush into `J2` — OR plug your panel-mount `PHD-2*4A` breakout cable straight down into the top `J3` bay (and optional 2-wire cockpit ON/OFF switch into the top `J4` bay; leave `J4` open for default always-ON).

### Pre-Flight Bench Checkout
- [ ] **Cold-socket check:** Apply `14.0 VDC` to `J1` with no USB device attached — confirm **Green `D4` (`PG`)** shines through the right roof LED port, **Red `D3` (`/FLT`)** stays off, and `VBUS` at `J2` reads **`0.0 V`** (cold-socket safety!).
- [ ] **USB-PD / QC 3.0 negotiation:** Plug in a phone/tablet/GoPro (or USB-C PD trigger) — confirm full `5 V / 3 A`, `9 V / 3 A`, and `12 V / 2.25 A` charging with zero cable push-out at `J2`.
- [ ] **VHF COM & GPS quieting check:** With a `1 m` USB-C cable charging an iPad or action camera at `27 W`, sweep VHF COM (`118–137 MHz`, squelch broken) and verify zero audio hash and solid GPS / ADS-B signal-to-noise!
