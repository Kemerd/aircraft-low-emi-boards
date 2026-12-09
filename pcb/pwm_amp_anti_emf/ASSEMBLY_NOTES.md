# `pwm_amp_anti_emf` Rev B.1 — Manufacturing, Turnkey PCBA & Bench Assembly Notes

**Board:** `pwm_amp_anti_emf` Rev B.1 (`150.0 × 70.0 × 1.6 mm`, 4-layer `[2.0, 1.0, 1.0, 2.0]` oz FR-4 Tg170 `JLC04161H-7628`)
**Gate Status:** `14/14` Nihil PCB Gate **GREEN** (`pwm_amp_anti_emf-run-213`, KiCad `10.0.6`) | `4/4` IPC-2221B Copper Chains **PASS** (`<= 11.9 °C` @ `4.69 A`) | `44/44` Unique LCSC SKUs Live Verified (**`123/124` = `99.19%` JLCPCB Turnkey**, `~$21.19/bd` live 10-bd JLCPCB SMT BOM!)

---

## 1. JLCPCB Bare-Board & Turnkey PCBA Order Settings

1. **Upload Fab Files** from [`fab/`](fab/):
   - Gerbers + Drill Zip: [`pwm_amp_anti_emf_gerbers.zip`](fab/pwm_amp_anti_emf_gerbers.zip)
   - Turnkey BOM: [`BOM_pwm_amp_anti_emf.csv`](fab/BOM_pwm_amp_anti_emf.csv) (`51` rows, `124` placed parts, `44/44` unique LCSC SKUs in stock, all `>= 250` pcs local JLCPCB stock!)
   - Turnkey CPL: [`CPL_pwm_amp_anti_emf.csv`](fab/CPL_pwm_amp_anti_emf.csv) (`124` placements)
   - Fab Reference Note: [`FAB_ORDER_NOTE.txt`](fab/FAB_ORDER_NOTE.txt)
2. **PCB Specification:**
   - **Dimensions:** `150.0 × 70.0 mm`, **4 layers**, **FR-4 Tg170**, **`1.6 mm`** thickness, controlled stackup **`JLC04161H-7628`**
   - **Copper Weight:** **`2 oz` outer (`F.Cu` / `B.Cu`)**, **`1 oz` inner (`In1.Cu` / `In2.Cu`)** (verified `0` tracks `< 0.165 mm`; minimum routed track `0.200 mm`)
   - **Surface Finish:** **ENIG** (default in `FAB_ORDER_NOTE.txt` for flat RF shield frame & `TDSON-8-1` soldering), or **Lead-Free HASL** as a drop-in cost-down option (minimum pad pitch is `1.27 mm` `TDSON-8-1` and `0603` — zero fine-pitch QFNs).
   - **Solder Mask / Silkscreen:** Matte or standard Green mask, White silkscreen.
3. **PCBA Assembly Scope (`123 / 124 = 99.19%` Turnkey):**
   - **JLCPCB SMT + THT Turnkey:** All SMD passives/MOSFETs/BJTs/chokes/TVS/opto (`F.Cu` + `B.Cu`), plus all **`6×` Keystone `8191` `#6-32` bolted ring-terminal studs** (`J1`, `J2`, `J3`, `J4`, `J5`, `J6` — LCSC `C238175`) wave/selective soldered cleanly at `11.18 mm` seated height.
   - **Recommended Option for `F3` & `F4` (`Littelfuse RKEF500`, LCSC `C315962`):** Although `C315962` is verified in-stock at LCSC (`99.19%` turnkey BOM), mark **`F3` and `F4` as "Do Not Populate at Wave Solder" (or ship loose in bag)** if you are hand-fitting `SH1` on the bench, because `SH1` (`BMI-S-230-F`/`-C`) and its top Kapton insulation strip **must** be installed BEFORE `F3`/`F4` are folded horizontally over `SH1`! *(Alternatively, if JLCPCB wave-solders `F3`/`F4` upright, instruct JLCPCB to leave a `>= 7.6 mm` un-clinched lead stand-off so they can still be bent `90°` over `SH1` after `SH1` is soldered — hand-soldering `F3`/`F4` last is cleaner and guarantees zero stress on the epoxy wafer.)*
   - **Sole Non-LCSC Hand-Fit Mechanical Item (`1 / 124`):** **`SH1`** — **Laird `BMI-S-230-F`** (`50.8 × 38.1 × 5.08 mm` two-piece RF shield frame) + matching snap-on lid **`BMI-S-230-C`** (DigiKey / Mouser).

---

## 2. Step-by-Step Bench Hand-Fit Procedure (Half-Height `11.2 mm` Profile)

Follow this exact sequence so **Enclosure #4 Rev B** achieves its half-height `~26–28 mm` low-profile envelope (`11.2 mm` max PCB top component height vs `29.0 mm` upright in Rev A):

### Step 1 — Pre-Shield Inspection & Optional Bring-Up
- Inspect the `SHIELDED-HBRIDGE` zone (`X = 48.6..99.4 mm`, `Y = 15.95..54.05 mm`) for clean solder joints on `Q7..Q10` (`TDSON-8-1`), `Q3..Q6` (`SOT-23`), `FL1..FL3` (`NFM31KC`), and the 10-capacitor MLCC ladder (`C2`, `C17..C25`).
- Clean any residual flux around the `SH1` perimeter pads using isopropyl alcohol (IPA).

### Step 2 — Solder `SH1` RF Shield Frame & Snap Lid (`Z = 5.08 mm`)
- Align **Laird `BMI-S-230-F`** (`50.8 × 38.1 mm`) squarely on the silver perimeter `GND` pads centered at `(74.0, 35.0 mm)` (`X = [48.6..99.4]`, `Y = [15.95..54.05]`).
- Tack opposite corners first, then hand-solder all perimeter frame tabs with `Sn96.5/Ag3.0/Cu0.5` or `Sn63/Pb37` solder (`350 °C` chisel tip; `2 oz` copper + `2.4 mm` GND via fence requires steady heat). Verify zero bridges to internal components.
- Clean flux, confirm H-bridge functionality, and snap **Laird `BMI-S-230-C`** lid solidly onto the frame (`Z_top = 5.08 mm` above `F.Cu`).

### Step 3 — Apply Kapton Polyimide Dielectric Strip Over `SH1` Roof (`Z = 5.15 mm`)
- Apply a continuous strip of **`1–2 mil` (`0.05–0.07 mm`) amber Kapton (polyimide) electrical tape** (3M `5413` or equivalent, rated `> 6 kV` dielectric, `260 °C` continuous):
  - **Coverage:** Entire `+X` half of `SH1`'s roof (`X ≈ [73.0 .. 100.0 mm]`, `Y ≈ [16.0 .. 54.0 mm]`), wrapping `~2 mm` down the `+X` vertical wall edge of `SH1` facing `F3`/`F4`'s bent leads.
  - **Installed Stack Height:** `5.08 mm (SH1) + 0.07 mm (Kapton) = 5.15 mm` above `F.Cu`.

### Step 4 — Lead-Form & Solder 90°-Folded `F3` & `F4` (`Littelfuse RKEF500`) Over `SH1`
Both output PTC fuses (`F3` on `OUT1_FT -> OUT1_F`, `F4` on `OUT2_FT -> OUT2_F`) are placed immediately adjacent to `SH1`'s `+X` wall (`X = 103.5 mm`) specifically to fold **90° horizontally (`-X`) over Kapton-taped `SH1`**:

1. **Lead-Forming Geometry (Littelfuse `RKEF500`: `24.1 mm W × 29.0 mm H × 3.0 mm T`, `10.2 mm` lead pitch, `>= 7.60 mm` min bulk lead length below epoxy shoulder):**
   - Grip both leads squarely with smooth-jaw flat pliers (or a `1.5 mm` radius bend jig) **`>= 2.0 mm` below the dipped epoxy coating shoulder** — **never bend at the epoxy meniscus** (prevents cracking the moisture barrier).
   - Form a clean **`90°` horizontal bend** such that, when seated into `F3` / `F4` plated through-holes, the **bottom face of each `3.0 mm`-thick wafer hovers at `Z ≈ 6.8 mm` above `F.Cu`** (`~1.65–1.70 mm` open air gap above the `5.15 mm` Kapton-taped `SH1` roof!).
   - With `3.0 mm` wafer thickness, the top face sits at **`Z ≈ 9.8 mm` nominal (`10.9 mm` worst-case tolerance)** — cleanly **below** the `11.18 mm` height of the six Keystone `8191` `#6-32` studs!
2. **Exact Installed Folded 3-D Envelopes (KiCad coordinates, origin `(0, 0)` top-left):**
   - **`F3` (`OUT1` PTC, pads at `X = 103.5 mm`, `Y = 26.6 mm [Pin 1]` & `16.4 mm [Pin 2]`):** Folded `-X` over `SH1` -> wafer spans **`X ≈ [76.0 .. 101.8 mm]`**, **`Y = [9.45 .. 33.55 mm]`**, **`Z = [6.8 .. 9.8 mm]`** (`10.9 mm` max).
   - **`F4` (`OUT2` PTC, pads at `X = 103.5 mm`, `Y = 43.4 mm [Pin 1]` & `53.6 mm [Pin 2]`):** Folded `-X` over `SH1` -> wafer spans **`X ≈ [76.0 .. 101.8 mm]`**, **`Y = [36.45 .. 60.55 mm]`**, **`Z = [6.8 .. 9.8 mm]`** (`10.9 mm` max).
   - **Verified Clearances:** `~1.65–1.70 mm` vertical air gap above Kapton-taped `SH1`, **`2.90 mm` lateral air gap** between `F3` and `F4` wafers (`Y = [33.55 .. 36.45 mm]`), and **`9.45 mm` margin** inside top/bottom PCB edges (`Y = 0` & `70.0 mm`).
3. **Soldering & Bottom Lead Trim:**
   - Verify level horizontal alignment (`~1.7 mm` air gap above Kapton, zero contact with `SH1` wall or each other), solder from `B.Cu` with full barrel fillet (`0.81 mm` lead in `1.15 mm` plated hole), and trim leads flush to **`<= 1.5 mm` protrusion** below `B.Cu` (clears Enclosure #4 Rev B's `>= 3.5 mm` standoff bosses by `>= 2.0 mm`!).

### Step 5 — CRITICAL: Soft Silicone Lid Bumper (ZERO Rigid Clamping of PTC Wafers!)
> [!CAUTION]
> **NEVER rigidly clamp, hard-screw, epoxy-bond, or solidly compress `F3` or `F4` against `SH1` or the enclosure ceiling!**
> Polymeric PTC fuses (`Littelfuse RKEF500`) expand slightly in thickness (`~+0.3–0.5 mm`) during a fault trip. Rigid mechanical restriction prevents full high-resistance lattice expansion and can cause thermal damage under a sustained short circuit.

- **Approved Aviation Vibration Retention:** Apply a **`~2–3 mm` thick ultra-soft open-cell silicone foam bumper** (`<= 20 Shore 00`, e.g., Rogers BISCO `HT-870` soft silicone sponge, `25 × 50 mm`) to the **inside roof of Enclosure #4 Rev B** directly over `X = [76..102 mm], Y = [10..60 mm]`. Under closed-lid assembly, the soft foam lightly kisses the tops of `F3`/`F4` (`<= 15%` compression) to damp aircraft vibration while allowing 100% unrestricted PTC thermal expansion and maintaining the `~1.7 mm` underside air gap above Kapton-taped `SH1`.

---

## 3. Terminal Wiring (`6 / 6` Bolted `#6-32` Studs) & Chassis RF Bonding

All **6 electrical terminals** use one unified US Imperial aircraft hardware SKU (**Keystone `8191` `#6-32` bolted ring-terminal stud**, LCSC `C238175`, `15 A` rated — zero rising-cage screw blocks!):

| RefDes | Silkscreen Legend | Edge & Pitch | Circuit Function | Recommended Ring Lug & Wire Gauge | Hardware & Torque |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **`J4`** | **`PWR+`** | `-X` (`12.4 mm` pitch) | Aircraft DC Bus `+12..30 V` (`24 V` nom) | `#6` insulated ring lug, `16–18 AWG` PTFE/ETFE | `#6-32 × 1/4"` SS pan + lock washer, `6–8 in·lb` |
| **`J5`** | **`PWR-`** | `-X` (`12.4 mm` pitch) | Aircraft DC Bus Return (`RTN_EXT`) | `#6` insulated ring lug, `16–18 AWG` PTFE/ETFE | `#6-32 × 1/4"` SS pan + lock washer, `6–8 in·lb` |
| **`J2`** | **`SIG1`** | `-X` (`12.4 mm` pitch) | Forward PWM Input (`9–28.8 V` GSA 28 / Avionics) | `#6` insulated ring lug, `20–22 AWG` PTFE/ETFE | `#6-32 × 1/4"` SS pan + lock washer, `6–8 in·lb` |
| **`J6`** | **`SIG2`** | `-X` (`12.4 mm` pitch) | Reverse PWM Input (`9–28.8 V` GSA 28 / Avionics) | `#6` insulated ring lug, `20–22 AWG` PTFE/ETFE | `#6-32 × 1/4"` SS pan + lock washer, `6–8 in·lb` |
| **`J1`** | **`OUT1`** | `+X` (`28.0 mm` pitch) | Filtered Motor Output 1 (`Pololu #4682` / actuator) | `#6` insulated ring lug, `18–20 AWG` twisted pair | `#6-32 × 1/4"` SS pan + lock washer, `6–8 in·lb` |
| **`J3`** | **`OUT2`** | `+X` (`28.0 mm` pitch) | Filtered Motor Output 2 (`Pololu #4682` / actuator) | `#6` insulated ring lug, `18–20 AWG` twisted pair | `#6-32 × 1/4"` SS pan + lock washer, `6–8 in·lb` |

- **Airframe RF Chassis Ground (`H1..H4`):** All 4 corner `#6-32` (`Ø3.7 mm`) plated pads (`H1..H4` at `(5.5/144.5, 5.5/64.5)`) share the isolated `CHASSIS_RF` perimeter ring (tied to internal `GND` strictly via `C30 100 nF // C32 10 nF // R26 1 MΩ` — zero DC ground loop!). Install a short (`<= 50 mm`) braided `#6` ring-lug RF bonding strap under `H1` (through Enclosure #4's RF lug notch) directly to the aircraft airframe ground plane.
