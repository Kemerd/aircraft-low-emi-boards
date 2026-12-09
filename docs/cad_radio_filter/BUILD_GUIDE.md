# 6-Channel Avionics RF Firewall Enclosure Rev B — Hangar Print, Assembly & Installation Guide

This is the complete builder's handbook for printing, assembling, wiring, and flight-installing the **Ultra-Slim `110 mm` (`-29.4 mm` narrower!), Zero-CNC, Zero-Allen-Key `PA612-CF15` + US SAE** barrier-strip housing for the narrowed `aircraft_radio_filter` Rev B (`96.0 × 168.0 mm`, `11–33 VDC`, `+40.8 dB` VHF COM retune) 6-channel avionics RF firewall.

- **Zero CNC machining, zero brass heat-set inserts, zero loose PCB standoffs, zero Allen/hex keys!**
- **Total flight-ready weight:** **`~505 g` (`1.11 lb`) sliced** (`~110.4 g` / `~5.0 h` `PA612-CF15` at `4–5` walls + `25–35%` Gyroid infill; **`525.2 g` / `1.16 lb`** 100%-solid CAD upper bound including populated 4L Rev B PCBA + `25×` Keystone `8191` studs + SAE hardware).
- **Mechanical & printability engineering spec:** [`MATERIAL_AND_MECHANICAL_SPEC.md`](MATERIAL_AND_MECHANICAL_SPEC.md)
- **Exported STLs / STEPs:** [`cad/aircraft_radio_filter_enclosure/out/stl/`](../../cad/aircraft_radio_filter_enclosure/out/stl/) (`base_tray.stl`, `vented_lid.stl`)

---

## 1. Required Hangar Tools (2 Common Hand Tools + 1 Drill Bit!)

- **Drill bit (1 size):** `#23` (`3.91 mm`, or `5/32"` `3.97 mm`) to chase the 4 corner lid screw bores in `vented_lid` (plus `#10` / `3/16"` for aircraft shelf mounting holes).
- **Hand tools (ZERO Allen keys!):**
  - **`Phillips #2`** screwdriver — drives ALL `25×` Keystone `8191` terminal screws (WITH lid ON!), `6×` `#6-32 × 3/8"` PCB screws, AND `4×` `#6-32 × 1"` lid screws!
  - **`11/32"`** socket or nut driver — torques the `4×` `#8-32` airframe Nylocs on the `±Y` mounting ears!
- **Avionics consumables:**
  - Insulated `#6` PIDG ring-lug crimper + heat gun + dual-wall adhesive heat-shrink
  - `14 AWG` (`CH1/CH2` `10 A` COM1/COM2) & `16 AWG` (`CH3–CH6` `8 A` GPS/VLOC/ADS-B/AUX) `MIL-W-22759/16` Tefzel twisted pairs + `1/4"`–`3/8"` flat tinned-copper RF ground braid (`<= 4"` to avionics rack!)
  - Waxed lacing cord (`AA-52080`) or heat-stabilized Nylon 6/6 zip ties (`<= 2.2 mm` wide), paste wax / beeswax, torque-seal paste, optional white/yellow paint marker (for high-contrast engraved roof text!)

---

## 2. 3D Printing & Bench Post-Processing (`PA612-CF15` — Support-Free!)

Both STLs verify **`0.00 mm²` structural overhang** and **`>= 1.96 mm` measured minimum wall** (`0` thin samples).

### Filament Prep & Recommended Slicer Profile (`PA612-CF15`)
- **Filament:** **Polymaker Fiberon `PA612-CF15`** (`1.03 g/cm³`, HDT `114 °C @ 1.8 MPa / 175 °C @ 0.45 MPa`, `138 MPa` flex). *(Drop-in UL 94 V-0 alternates: `Bambu Lab PC FR` or `Polymaker Fiberon PPS-GF20`.)*
- **Drying (mandatory for nylon-CF):** Dry spool at **`70–80 °C`** (`8–12 h`, or up to `100 °C` per Polymaker Fiberon TDS) before printing and print from a sealed dry box (`< 20% RH`).
- **Printer & slicer profile:**
  - **Nozzle & layer:** `0.4 mm` **hardened steel** (`270–290 °C`, brass wears rapidly on 15% CF!), **`0.20 mm` layer height**, `0.45 mm` line width
  - **Build plate & fan:** Textured PEI w/ glue stick or Magigoo PA at **`45–50 °C`**, room-temp chamber (`<= 50 °C`), **part cooling fan `OFF` (`0%`)** for max Z-layer fusion
  - **Walls / Perimeters:** **`4–5` walls** (`1.6–2.0 mm` solid perimeter with `0.4 mm` nozzle) — guarantees **the `2.0–2.4 mm` vented lid, all `24` barrier fins, and every `#6-32` self-tap boss print 100% solid!**
  - **Infill (thick base floor, ears & rails only):** **`25–35%` Gyroid infill** (`5` top / `5` bottom layers) inside `base_tray`'s floor, `±Y` mounting ears, and `±X` lacing rails — saves **`~16%` (`~20 g`) filament & print time** with zero loss in clamping or thread-pullout strength!
  - **Supports:** **`OFF`** (`0.00 mm²` structural overhang; `0.40 mm` recessed roof legend is `0.68 mm` wide = `1.5` nozzle widths, bridging cleanly on layer 3!)

### Build-Plate Orientations, Print Time & Mass (Solid B-Rep vs. Realistic Sliced)

| STL File | Build-Plate Orientation | Solid CAD Mass (100%) | Realistic Sliced Mass (`4–5` walls + `25–35%` Gyroid) | Est. Print Time (`~22 g/hr`) | Notes |
|---|---|---:|---:|---:|---|
| `base_tray.stl` | **`+Z` up** (flat bottom on bed) | `78.56 g` | **`~61.3 g`** | `~2.8 h` | `6` integral `#6-32` PCB bosses, `4` flush `±Y` `#6-32` pilasters, `4` top-open `#8-32` airframe hex pockets & `4.0 mm` `±X` lacing rails print `0.00 mm²` overhang. |
| `vented_lid.stl` | **`-Z` up** (inverted — flat engraved roof on bed) | `52.30 g` | **`~49.2 g`** | `~2.2 h` | `24` barrier-strip cells, `J100` `-Y` RF bay, `84` IP2X slots, `36°` alignment rails & crisp `0.40 mm` engraved `CH1..CH6` legends print support-free! |
| **Combined** | **2 STLs (support-free)** | **`130.86 g`** | **`~110.4 g`** | **`~5.0 h`** | Slim **`110.0 × 216.0 mm`** footprint fits easily on standard `220 × 220 mm` beds! |

### Optional Post-Print Annealing, Paint-Fill & Hole Prep
1. **Optional `100 °C` post-print anneal (`16 hours`):** Place both parts flat on a tray at **`100 °C` for `16 h`** and cool inside the oven to unlock the full **`175 °C` (`0.45 MPa`)** HDT ceiling (as-printed HDT already exceeds `114 °C` @ `1.8 MPa`).
2. **Optional 30-second Mil-Spec white paint-fill:** Dab white or yellow acrylic paint pen over the recessed `CH1 COM1 10A .. CH6 AUX 8A`, `BUS IN`, `RADIO OUT`, `+ / -`, and `<- J100 RF GND` text on `vented_lid`, wait `15 seconds`, and wipe the flat top surface clean with an IPA cloth — instant cockpit-grade contrast!
3. **Chase `vented_lid` 4 corner holes (Nihil Guide Step 29):** Chase the 4 corner holes in `vented_lid` with a **`#23` (`3.91 mm`)** drill bit at low RPM so `#6-32 × 1"` pan screws slip cleanly and pull the lid down flush.
4. **Pre-thread `base_tray` pilot bores on the bench:** Do NOT drill out the `6` PCB boss bores (`2.98 mm`) or `4` lid pilaster bores (`2.98 mm`). Wax a spare `#6-32` screw and cut threads straight down once before seating the PCB, then blow out all polymer shavings!

---

## 3. DIY Home Self-Print & Batch Mechanical Cost Rollup

Per-unit enclosure & mechanical hardware cost *(excludes populated PCBA & its `25×` Keystone `8191` studs/screws which ship on the board)*:

| Item | Qty / Unit | Specification / Supplier Reference | DIY Self-Print (500 g Spool) | DIY Self-Print (1 kg Spool) | Batch Qty 100 |
|---|---:|---|---:|---:|---:|
| **3D-Printed `PA612-CF15` (2 STLs)** | `~110.4 g` sliced (`130.9 g` solid) | Polymaker Fiberon `PA612-CF15` (`$0.12/g` 500 g / `$0.11/g` 1 kg spool; `4–5` walls + `25–35%` Gyroid) | `$13.25` | `$12.14` | `$7.73` |
| **Printer Electricity (`~5.0 h`)** | `0.70 kWh` | `140 W` enclosed FDM avg × `5.0 h` × `$0.16/kWh` | `$0.11` | `$0.11` | `$0.11` |
| **PCB `#6-32 × 3/8"` Pan + Washers** | 6 + 6 | ASME B18.6.3 `#6-32 × 3/8"` Phillips #2 pan + `#6` narrow washer, 18-8 SS | `$0.66` | `$0.66` | `$0.34` |
| **Lid `#6-32 × 1"` Self-Tap Screws** | 4 | ASME B18.6.3 `#6-32 × 1"` Phillips #2 pan Type F / Plastite, 18-8 SS *(same SKU as 10 A, 40 A & PWM!)* | `$0.55` | `$0.55` | `$0.28` |
| **Airframe `#8-32 × 3/4"` Stud Stacks** | 4 + 4 + 4 | `#8-32 × 3/4"` SS hex studs + `#8` washers + `#8-32` Nylocs *(same SKU as 10 A & PWM!)* | `$0.95` | `$0.95` | `$0.49` |
| **`J100` `CHASSIS_RF` Ground Lug** | 1 | Tinned copper `#6` uninsulated ring terminal (for `1/4"`–`3/8"` flat copper RF braid) | `$0.25` | `$0.25` | `$0.12` |
| **Total Mechanical + Hardware Cost** | **29 HW + 2 STL** | **Zero CNC, zero inserts, zero Allen keys (`4–5` walls + `25–35%` Gyroid)** | **`$15.77`** | **`$14.66`** | **`$9.07`** |

*Note:* 100%-solid CAD filament upper bound (`130.9 g`) adds `+$2.46` (500 g spool) / `+$2.26` (1 kg spool). Print-service quotes (SLS/MJF PA12-CF) run `~$45–$75`, so printing at home saves `~$35–$60` per enclosure!

---

## 4. Step-by-Step Bench Assembly (Verified Nihil 55-Step Order)

1. **Load `4×` Captive `#8-32 × 3/4"` Airframe Mounting Studs (`base_tray`, Step 1):**
   - Drop all `4× #8-32 × 3/4"` SS hex screws straight down into the `4` top-open `11/32"` hex pockets on `base_tray`'s `±Y` mounting ears (`88.0 × 202.0 mm` pattern). Tape lightly across the pocket tops during bench assembly so the studs stay captive until airframe install.
2. **Seat & Fasten the `aircraft_radio_filter` Rev B PCBA (Step 2):**
   - Confirm the `4×` hand-fit `PLT10HH101150PNL` COM chokes (`L101/L102/L201/L202`) are cleanly soldered and flux-cleaned.
   - Orient the narrowed `96.0 × 168.0 mm` PCBA with **`J100` (`CHASSIS_RF` stud) toward `-Y` (bottom)** and **`CH1 COM1` toward `+Y` (top)**, and lower it straight onto `base_tray`'s `6` integral `#6-32` bosses (`4.88 mm` clear air beneath Keystone THT legs!).
   - Install **`6× #6` narrow stainless washers + `6× #6-32 × 3/8"` Phillips #2 pan screws** into `H1..H6`. Torque gently in a criss-cross pattern to **`0.55 N·m` (`4.9 in-lbf`)**.
3. **Close `vented_lid` (Steps 29–30):**
   - Confirm the `4` corner lid holes are chased `#23` (`3.91 mm`).
   - Align `vented_lid` so **`BUS IN`** sits over the `-X` (`J101..J602`) column, **`RADIO OUT`** sits over the `+X` (`J103..J604`) column, and the **`<- J100 RF GND`** open bay frames **`J100`** on `-Y`. Lower straight down until the `3` internal alignment rails engage smoothly.
   - Drive **`4× #6-32 × 1"` Phillips #2 pan self-tap screws** straight down in a criss-cross pattern (`0.60 N·m` / `5.3 in-lbf`, `13.18 mm = 3.76× D` bite).

---

## 5. Aircraft Installation, Grounding & 6-Channel Avionics Wiring (Lid Stays ON!)

### Bulkhead Mounting Pattern (`88.0 × 202.0 mm`)
- Mount as close as practical to your **metal Garmin avionics radio rack / Forest-of-Tabs** (`<= 4"` RF braid run to `J100`!).
- Drill **`4× Ø4.8–5.0 mm` (`#10` or `3/16"`)** holes on an **`88.0 mm (X) × 202.0 mm (Y)`** (`3.465" × 7.953"`) rectangle. Fasten from underneath with `4× #8` washers (or `1/2"` fenders on composite panels) + `4× #8-32` Nylocs (`1.8 N·m` / `16 in-lbf`, `11/32"` socket; apply torque-seal).

### Critical `J100` `CHASSIS_RF` Ground-Strap Connection (The 4-Inch Rule!)
- Pre-crimp a **`1/4"`–`3/8"` flat tinned-copper RF ground braid (`<= 100 mm` / `4"` long!)** into a `#6` copper ring lug and bolt it directly onto **`J100`** inside the `-Y` open bay (`0.90 N·m` / `8.0 in-lbf`, `Phillips #2`). Bolt the other end directly to the metal avionics stack tray or airframe single-point RF ground plate!

### 6-Channel Isolated Wiring Map (Zero Inter-Channel Ground Loops!)
Wire BOTH `+V` and `GND` for each avionics unit through its dedicated isolated channel using insulated **`#6` PIDG ring terminals** (`0.90 N·m` / `8.0 in-lbf` with `Phillips #2` **WITH LID ON!**), and lash every twisted pair cleanly into its dedicated **`base_tray` `±X` lacing slot** right underneath the cell:

| Engraved Lane | Bus IN (`-X`) | Avionics OUT (`+X`) | Rated Load | Recommended Tefzel Twisted Pair |
|---|---|---|---:|---|
| **`CH1 COM1 10A`** | `J101 (+)` / `J102 (-)` | `J103 (+)` / `J104 (-)` | `10 A` | `14 AWG` Red/Black -> GTN 650 / 650Xi COM1 |
| **`CH2 COM2 10A`** | `J201 (+)` / `J202 (-)` | `J203 (+)` / `J204 (-)` | `10 A` | `14 AWG` Red/Black -> GTR 205 / 205X COM2 |
| **`CH3 GPS 8A`** | `J301 (+)` / `J302 (-)` | `J303 (+)` / `J304 (-)` | `8 A` | `16 AWG` Red/Black -> GTN 650 Main / WAAS GPS |
| **`CH4 VLOC 8A`** | `J401 (+)` / `J402 (-)` | `J403 (+)` / `J404 (-)` | `8 A` | `16 AWG` Red/Black -> GTN 650 VLOC / NAV |
| **`CH5 ADSB 8A`** | `J501 (+)` / `J502 (-)` | `J503 (+)` / `J504 (-)` | `8 A` | `16 AWG` Red/Black -> GTX 345 / GNX 375 Transponder |
| **`CH6 AUX 8A`** | `J601 (+)` / `J602 (-)` | `J603 (+)` / `J604 (-)` | `8 A` | `16 AWG` Red/Black -> GPS 175 / GMA 245 / Aux |

### Pre-Flight Checkout Checklist
- [ ] **Zero-Ground-Loop Isolation Check (power off):** Verify **`> 10 MΩ`** between EVERY channel's return (`J*02` / `J*04`), every adjacent channel, and `J100` (`CHASSIS_RF`)!
- [ ] **Channel Throughput Check:** Verify **`< 0.05 Ω`** from `IN+ -> OUT+` and `IN- -> OUT-` on all populated channels.
- [ ] **RF Braid Bond Check:** Verify **`< 0.02 Ω`** from `J100` to the avionics radio rack chassis.
- [ ] **Full Avionics Stack TX Check:** Key COM1 (`16 W` TX) and Mode-S ADS-B transponder while monitoring VHF COM2 squelch-open and GPS L1 SNR — zero bleed-through or voltage droop!
