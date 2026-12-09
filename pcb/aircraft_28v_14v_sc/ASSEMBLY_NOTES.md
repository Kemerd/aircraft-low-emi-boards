# Assembly & Fabrication Guide — `aircraft_28v_14v_sc` Rev B.2 (4-Layer)

Ultra-low-EMI 28V→14V (24V→12V) 10 A switched-capacitor converter (`118.0 × 56.0 × 1.6 mm`, **4-layer `2 oz / 1 oz / 1 oz / 2 oz` ENIG**, Tier 1 Zero-Compromise Cost-Down + TDK `ACM12V` holiday in-stock CM chokes + `cjiang FEXU1050S1R0MBS`).

## 1. JLCPCB Fabrication Order Spec

Upload `fab/aircraft_28v_14v_sc_gerbers.zip`, `fab/BOM_aircraft_28v_14v_sc.csv`, and `fab/CPL_aircraft_28v_14v_sc.csv` together (all files in `fab/` match `aircraft_28v_14v_sc_results.json` SHA-256 bit-for-bit).

| Parameter | Setting |
|---|---|
| Board outline | `118.0 × 56.0 mm`, `1.6 mm` FR-4 TG155 |
| Layer stackup | **4-layer** `JLC04161H-7628` (`F.Cu / In1.Cu Unbroken GND / In2.Cu Power / B.Cu Control + GND + 2 oz Assists`) |
| Finished copper weight | **2 oz** outer (`F.Cu`, `B.Cu`), **1 oz** inner (`In1.Cu`, `In2.Cu`) |
| Surface finish | **ENIG** (required for flat QFN-28/RGE-24 assembly + low-resistance EMI shield perimeter) |
| Min trace / clearance | `0.180 mm` across all layers (`0` tracks `< 0.165 mm` JLCPCB 2 oz outer limit); `>= 0.17 mm` outer clearance |
| Assembly side | Double-sided SMT (top + bottom); `J1..J4` and `SH1` excluded from SMT pick-and-place |

## 2. BOM Sourcing & Turnkey Split (59 BOM Lines — 98.15% Live Turnkey!)

- **53 / 54 LCSC SMT lines (98.15%)**: Live local in-stock JLCPCB PCBA turnkey (`0` mismatch / `0` unverified in Step 13 live distributor check):
  - **Input CM Chokes (`L1, L2`)**: TDK **`ACM12V-701-2PL-TL00`** (`C136497`, `8 A / 6.0 mΩ / 700 Ω @ 100 MHz / 7.6 µH / 80 V / 6.0 mm H`, custom `TDK_ACM12V_CMChoke` matching EasyEDA Pro `filter-smd_4p-l12.0-w11.0-tl` at `rot = 0°`).
  - **Output CM Chokes (`L5, L6`)**: TDK **`ACM12V-351-2PL-TL00`** (`C24009256`, `16 A / 2.9 mΩ / 350 Ω @ 100 MHz / 2.7 µH / 80 V / 6.0 mm H`, custom `TDK_ACM12V_CMChoke` at `rot = 0°`).
  - **Input/Output DM Inductors (`L3, L4`)**: YJYCOIN **`YSPIT0770A-6R8M`** (`C19188698`, `6.8 µH / 12.8 A Irms`) & cjiang **`FEXU1050S1R0MBS`** (`C49232951`, `1.0 µH / 1.5 mΩ / 28 A Irms / 34 A Isat / 5.0 mm H`, native JLCPCB 3D).
  - **Surge Stopper & Power FETs (`U1, Q1..Q4, Q5, Q6`)**: ADI **`LT4363IMS-2#TRPBF`** (`C118131`), CRMICRO **`CRSM034N06L2`** (`C467174`, `60 V / 2.8 mΩ`), Infineon **`IPB020N10N5LF`** (`C536484`, retained for Linear-SOA surge safety!), XIN FEI HONG **`FH3210GS`** (`C5453915`, `100 V / 4.5 mΩ`).
  - **Passives, Feedthroughs & Protection**: `23×` Samsung **`CL32B106KBJNNNE`** (`C138687`, `10 µF 50 V X7R 1210`), `3×` TDK **`YFF31AH2A104MT0Y0N`** (`C433069`, `100 nF 100 V 10 A` AEC-Q200 feedthrough), `4×` YAGEO **`CC0603JRNPO0BN101`** (`C107033`, `100 pF 100 V C0G 0603`), Lelon **`HBW330M1JTR-0810`** (`C3031615`, `33 µF 63 V 125 °C`) & **`HBW101M1HTR-1010`** (`C2902973`, `100 µF 50 V 125 °C`), Brightking **`5.0SMDJ33CA/TR13`** (`C112941`), RALEC **`LR2512-22R006F4`** (`C323799`) & **`LR2512-23R003F4`** (`C154686`), unified `7×` **`1N5819WS`** (`C191023`, `D5..D11`), and `C43 = 10 nF 50 V X7R` (`CL10B103KB8NNNC` / `C1589`, sized per TI `SLVSEI3D` p.24 Eq. 6–7 with `3.94×` crank margin).
- **1 / 54 LCSC SMT line — JLCPCB Global Sourcing or DigiKey/Mouser Consigned SMT** (`0` JLCPCB local stock at verification):
  1. `U2` (Qty 1): Analog Devices **`LTC7820IUFD#PBF`** (`QFN-28-1EP 4×5 mm`, LCSC `C690243`).
- **2 Hand-Fit Mechanical / THT Parts (Qty 5 total — DigiKey / Mouser, install post-reflow)**:
  1. `J1, J2, J3, J4` (Qty 4): Keystone Electronics **`8199`** (`#6-32 × 1/4"` 30 A vertical PCB power terminal, `12.88 mm` height, 6× `Ø1.93 mm` THT pins). Hand-solder with high-thermal-capacity iron (`>= 80 W` / preheat at `120 °C`) into the 2 oz + `In2.Cu` solid power pours.
  2. `SH1` (Qty 1 frame + Qty 1 cover): Laird **`BMI-S-206-F`** (`36.83 × 33.68 mm` surface-mount shield frame) + **`BMI-S-206-C`** snap-on lid. Solder frame around the stitched via fence after initial power-on bench check of `U2`/`Q1..Q4`, then snap `BMI-S-206-C` cover in place before EMI verification.

## 3. Enclosure #1 Mechanical Interface (Zero STL Drift!)

Locked 1:1 with `cad/aircraft_28v_14v_enclosure` (`PA612-CF15`, commit `8de86c0`):
- **Board outline & mounting holes `H1..H4`**: `118.0 × 56.0 × 1.6 mm`, `(5.0, 5.0)`, `(5.0, 51.0)`, `(113.0, 5.0)`, `(113.0, 51.0)` mm — `Ø3.2 mm` plated `#4-40` chassis-RF mounts (bonded directly to `CHASSIS_RF` Y-cap islands).
- **Power studs `J1..J4`**: `(6.5, 16.0)` `28V_IN`, `(6.5, 40.0)` `28V_RTN`, `(111.5, 16.0)` `14V_OUT`, `(111.5, 40.0)` `14V_RTN` mm (`#6-32 × 1/4"` Keystone `8199`).
- **CM chokes `L1/L2` & `L5/L6` + DM `L4`**: Staggered `TDK ACM12V` (`6.0 mm` H) & `FEXU1050S1R0MBS` (`5.0 mm` H) — all well below Rev B `10.0 mm` envelope with `>= 1.6 mm` clearance to Enclosure #1 dividers.
- **Status LEDs**: `D12` green `14V OK` at `(53.0, 6.8)` mm, `D13` red `FAULT` at `(65.0, 6.8)` mm (aligned to enclosure light-pipe bores).
