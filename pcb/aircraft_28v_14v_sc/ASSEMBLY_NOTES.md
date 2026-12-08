# Assembly & Fabrication Guide — `aircraft_28v_14v_sc` Rev B

Ultra-low-EMI 28V→14V (24V→12V) 10 A switched-capacitor aircraft converter (`118.0 × 56.0 × 1.6 mm`, 6-layer 2 oz/1 oz ENIG).

## 1. JLCPCB Fabrication Order Spec

Upload `fab/aircraft_28v_14v_sc_gerbers.zip`, `fab/BOM_aircraft_28v_14v_sc.csv`, and `fab/CPL_aircraft_28v_14v_sc.csv` together (all 20 files in `fab/` match `aircraft_28v_14v_sc_results.json` SHA-256 bit-for-bit).

| Parameter | Setting |
|---|---|
| Board outline | `118.0 × 56.0 mm`, `1.6 mm` FR-4 TG155 |
| Layer stackup | 6-layer `JLC06161H-3313` (`F.Cu / In1 GND / In2 Sig-Pwr / In3 GND / In4 Pwr / B.Cu`) |
| Finished copper weight | **2 oz** outer (`F.Cu`, `B.Cu`), **1 oz** inner (`In1..In4`) |
| Surface finish | **ENIG** (required for flat QFN-28/RGE-24 assembly + low-resistance EMI shield perimeter) |
| Min trace / clearance | `0.180 mm` across all layers (`0` tracks `< 0.165 mm` JLCPCB 2 oz outer limit); `>= 0.17 mm` outer clearance |
| Assembly side | Double-sided SMT (top + bottom); `J1..J4` and `SH1` excluded from SMT pick-and-place |

## 2. BOM Sourcing & Turnkey Split (60 BOM Lines)

- **53 / 55 LCSC SMT lines (96.4%)**: Live in-stock JLCPCB PCBA turnkey (`0` mismatch / `0` unverified in Step 13 live distributor check, including `C43 = 10 nF 50 V X7R CL10B103KB8NNNC / C1589` sized per TI `SLVSEI3D` p.24 Eq. 6–7 with `3.94×` worst-case crank margin).
- **2 / 55 LCSC SMT lines — JLCPCB Global Sourcing or DigiKey/Mouser Consigned SMT** (`0` JLCPCB local stock at verification):
  1. `U2` (Qty 1): Analog Devices **`LTC7820IUFD#PBF`** (`QFN-28-1EP 4×5 mm`, LCSC `C690243`)
  2. `L5, L6` (Qty 2): Murata **`PLT10HH101150PNL`** (`100 Ω @ 10 MHz, 15 A` output CM choke, LCSC `C668492`)
- **2 Hand-Fit Mechanical / THT Parts (Qty 5 total — DigiKey / Mouser, install post-reflow)**:
  1. `J1, J2, J3, J4` (Qty 4): Keystone Electronics **`8199`** (`#6-32 × 1/4"` 30 A vertical PCB power terminal, `12.88 mm` height, 6× `Ø1.93 mm` THT pins). Hand-solder with high-thermal-capacity iron (`>= 80 W` / preheat at `120 °C`) into the 2 oz + `In4.Cu` solid power pours.
  2. `SH1` (Qty 1 frame + Qty 1 cover): Laird **`BMI-S-206-F`** (`36.83 × 33.68 mm` surface-mount shield frame) + **`BMI-S-206-C`** snap-on lid. Solder frame around the stitched via fence after initial power-on bench check of `U2`/`Q1..Q4`, then snap `BMI-S-206-C` cover in place before EMI verification.

## 3. Enclosure #1 Mechanical Interface

Locked 1:1 with `cad/aircraft_28v_14v_enclosure` (`PA612-CF15`, commit `8de86c0`):
- **Mounting holes `H1..H4`**: `(5.0, 5.0)`, `(5.0, 51.0)`, `(113.0, 5.0)`, `(113.0, 51.0)` mm — `Ø3.2 mm` plated `#4-40` chassis-RF mounts (bonded directly to `CHASSIS_RF` Y-cap islands).
- **Power studs `J1..J4`**: `(6.5, 16.0)` `28V_IN`, `(6.5, 40.0)` `28V_RTN`, `(111.5, 16.0)` `14V_OUT`, `(111.5, 40.0)` `14V_RTN` mm (`#6-32 × 1/4"` Keystone `8199`).
- **Status LEDs**: `D12` green `14V OK` at `(53.0, 6.8)` mm, `D13` red `FAULT` at `(65.0, 6.8)` mm (aligned to enclosure light-pipe bores).
