# `aircraft_40a_bus` Rev A — JLCPCB Fabrication, Turnkey SMT & Bench Assembly Guide

**Board:** `aircraft_40a_bus` Rev A — 28 V → 14 V **40 A (560 W)** Pure Single-Rail Ultra-Low-EMI `LTC7820` Aircraft Bus Converter  
**Enclosure Pair:** Audited Rev B Zero-Custom-Metal `PA612-CF15` Enclosure (`cad/aircraft_40a_bus_enclosure/`, `docs/cad_40a/BUILD_GUIDE.md`)

---

## 1. JLCPCB Bare PCB Checkout Settings

Upload [`fab/aircraft_40a_bus_gerbers.zip`](fab/aircraft_40a_bus_gerbers.zip) (matches [`fab/FAB_ORDER_NOTE.txt`](fab/FAB_ORDER_NOTE.txt)):

| JLCPCB Parameter | Exact Selection | Verified Margin |
|---|---|---|
| **Layers** | **6 Layers** | `F.Cu / In1.Cu / In2.Cu / In3.Cu / In4.Cu / B.Cu` |
| **Dimensions** | **`212.0 × 86.0 mm`** | Exact 1:1 lock to Enclosure #2 Rev B |
| **PCB Thickness** | **`1.6 mm`** | Standard 6L FR-4 Tg170 |
| **Outer Copper Weight** | **`2 oz` (`70 µm`)** | `F.Cu` & `B.Cu` min trace **`0.18 mm` (`7.09 mil`)** > `6.5 mil` 2 oz limit; `0` tracks `< 0.165 mm`; `0` signal tracks on `B.Cu`! |
| **Inner Copper Weight** | **`2 oz` (`70 µm`)** | All 4 inner layers (`In1.Cu..In4.Cu`) `2 oz` (`[2, 2, 2, 2, 2, 2]` oz total) |
| **Surface Finish** | **ENIG (Immersion Gold)** | Mandatory for flat `U2` QFN-28 (`0.5 mm` pitch), `U3` VSSOP-10, and low-contact-resistance `J1..J4` `#10-32` brass stud rings |
| **Solder Mask / Silkscreen** | Green / White (or Black / White) | `0` silk-over-copper DRC warnings |
| **Via Covering** | **Tented** (or Epoxy Filled & Capped optional) | Standard tented vias; `B.Cu` thermal landing sits under a `1.5 mm` `6 W/m·K` dielectric silicone gap pad |
| **Confirm Production File** | Yes (recommended on first build) | Verify `J1..J4` `Ø5.10 mm` PTH + `Ø13.0 mm` exposed ENIG landing on both sides |

---

## 2. JLCPCB Turnkey SMT Assembly (`92.3%` Live In-Stock Coverage)

Upload [`fab/BOM_aircraft_40a_bus.csv`](fab/BOM_aircraft_40a_bus.csv) and [`fab/CPL_aircraft_40a_bus.csv`](fab/CPL_aircraft_40a_bus.csv) (**Top-side SMT ONLY — 100% single-sided assembly, zero bottom components!**).

- **Turnkey Coverage (Live Verified `2026-12-08`):** **`46 / 46` coded LCSC SKUs live verified IN STOCK at JLCPCB (`0` mismatch, `0` failed, `0` unverified) = `216 / 234` components (`92.31%`!)**.
- **Optional `-40..+125 °C` Cowling Upgrade:** `U1` (`LT4363IMS-2#PBF`, LCSC `C462667`, `-40..+85 °C`, in stock) is pin-for-pin identical to **`LT4363HMS-2#PBF`** (`-40..+125 °C` automotive/aerospace grade). Order `LT4363HMS-2#PBF` via JLCPCB Global Sourcing for Qty 5+ or high-temp engine-side installs.

### Consigned SMT / Hand-Fit Parts (Zero-Choke-Compromise Full Spec — `6` MPNs, `18` pcs/board)

Do **not** substitute lower-current chokes or alternate ferrite grades. Order these 6 items from DigiKey, Mouser, or JLCPCB Global Sourcing:

| Refs | Qty | MPN | Manufacturer | Method | Purpose & Notes |
|---|---:|---|---|---|---|
| `U2` | 1 | **`LTC7820IUFD#PBF`** | Analog Devices | **JLCPCB Global Sourcing / Consigned SMT** | 2:1 40 A charge-pump controller (QFN-28 `4×5 mm`, `0.5 mm` pitch). Strongly recommend letting JLCPCB reflow `U2` via Global Sourcing! |
| `FL1..FL3` | 3 | **`NFM31HK103R2A3L`** | Murata | JLCPCB Global Sourcing or Hand Reflow | 10 nF `100 V` `10 A` 1206 3-terminal input bulkhead feedthroughs (`3×` parallel = `30 A`). |
| `L2, L3, L7..L10` | 6 | **`PLT10HH101150PNL`** | Murata | JLCPCB Global Sourcing or Hand Reflow | `100 Ω @ 10 MHz`, `15 A` SMD CM chokes (`2×` parallel `30 A` input + `4×` parallel `60 A` output; `-55..+125 °C`). |
| `L1, L11, L12` | 3 | **`ICMS2321ABEH700N10`** | Vishay | **Hand Solder (THT)** | `70 µH`, `20 A/30 A` low-frequency CM chokes (`1×` input + `2×` parallel output). Solder **before** mounting in enclosure; trim bottom leads flush to `<= 1.5 mm` protrusion (inside enclosure THT relief wells). |
| `SH1` | 1 | **`BMI-S-207-F`** + **`BMI-S-207-C`** | Laird | **Hand Solder Frame + Snap Cover** | `44.37 × 44.37 × 9.75 mm` 2-piece nickel-silver RF shield can. Inspect `U2` and `Q1..Q8` under magnification **before** soldering `BMI-S-207-F` frame; snap `BMI-S-207-C` lid on only after bench smoke test! |
| `J1..J4` | 4 | **`#10-32 × 3/4"` C36000 Solid Brass Hex Bolt** | McMaster-Carr `93465A246` | **Mechanical Clamp (Zero Solder!)** | Captive male power studs pointing UP through `Ø5.10 mm` PTH + `Ø13.0 mm` ENIG rings (`> 120 A`, `< 0.15 mΩ`). See Section 3 below! |

---

## 3. Bench & Hangar Final Assembly Sequence

1. **Inspect & Reflow Consigned SMD (`U2`, `FL1..FL3`, `L2/3/7..10`):** Verify zero solder bridges on `U2` (QFN-28) and `U3` (`LM5069MM-2` VSSOP-10).
2. **Solder THT CM Chokes (`L1`, `L11`, `L12`):** Use a high-wattage iron (`>= 80 W` chisel tip) or preheater (`120 °C`) because all 6 layers are **`2 oz` copper (`12 oz` total copper mass!)**. Trim leads to `<= 1.5 mm` below `B.Cu`.
3. **Solder RF Shield Frame (`SH1` `BMI-S-207-F`):** Tack corners first, then flow solder around the perimeter pads. Leave the snap-on cover (`BMI-S-207-C`) **OFF** during initial power-up test.
4. **Bench Smoke Test (Current-Limited Supply):**
   - Apply **`28.0 V` with `1.0 A` current limit** across `J1 (+28V)` / `J2 (28V RTN)` with **no load**.
   - Verify `D16` (Green 14V OK) illuminates, `D17` (Red `/FAULT`) stays OFF, and `J3–J4` reads **`~13.95–14.00 V`**.
   - Verify no-load quiescent current `< 25 mA`.
   - Snap **`BMI-S-207-C` RF cover** firmly onto `BMI-S-207-F` frame.
5. **Heatsink & Enclosure #2 Rev B Integration (`docs/cad_40a/BUILD_GUIDE.md`):**
   - Place the `$6–$9` generic **`120 × 69 × 36 mm`** extruded aluminum heatsink (0 drilled/tapped holes!) in the `PA612-CF15` base tray.
   - Apply a **`120 × 62 × 1.5 mm` `6 W/m·K` dielectric silicone thermal gap pad** across the flat component-free bottom landing (`X = [45.0..166.5]`, `Y = [12.0..74.0]`).
   - Drop the 4 captive **`#10-32 × 3/4"` C36000 solid brass hex bolts** into the enclosure hex pockets (bolt heads insulated beneath by `3.70 mm` solid `PA612-CF15` floor), seat the PCB over the 4 studs + 6 `#4-40` chassis-RF standoffs (`H1..H6`), bond `H5` to the avionics ground plane / Forest-of-Tabs via a `<= 4"` flat copper braid, and torque the brass jam nuts + Belleville spring washers onto the `Ø13.0 mm` ENIG `J1..J4` rings (`25–30 in-lb`) before installing your `#8 AWG` Tefzel ring terminals + outer locknuts!
   - **Thermal Operating Envelope:** Rated **`40 A` continuous @ `+70 °C` ambient** with `>= 1 m/s` cockpit/avionics airflow (`~30–32 A` continuous in dead-still `0.0 m/s` `+70 °C` stagnant air; drop onto a zero-CNC `250 × 100 × 25 mm` extrusion if `40 A` at `0.0 m/s` stagnant `+70 °C` is required).
