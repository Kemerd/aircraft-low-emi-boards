# Architecture References, Datasheets & Primary Citations

**Document ID:** `EMF-ARCH-CIT-001`  
**Date:** 2026-12-08  
**Maintainer:** `@researcher`

Every component rating, formula, pinout, compliance limit, and analytical model in `docs/architecture/` traces to a verified primary source listed below. Zero placeholder or unverified parameters are used.

---

## 1. User-Provided Analog Devices References (Verified)

| Ref ID | Title / Document | Source URL | Key Verified Data Extracted |
|---|---|---|---|
| **[R1]** | Analog Devices, *LTC7820: Fixed Ratio High Power Switched Capacitor/Charge Pump Controller* (Datasheet Rev. C, `7820fc.pdf`) | https://www.analog.com/media/en/technical-documentation/data-sheets/7820fc.pdf | 72 V max 2:1 divider (80 V abs max); 6–72 V `VCC`; 6.5–40 V `EXTVCC`; **5.6 V** typ (5.4–5.9 V) `INTVCC` (150 mA peak); 100 kHz–1 MHz ($f_S = 8 R_{\text{FREQ}}[\text{k}\Omega] - 317\text{ kHz}$); 50 ns typ dead time; 50 mV `ISENSE` OCP (45–55 mV) + `100 Ω / 100 nF` `ISENSE-` filter (pp. 9, 11); +93 mA / −50 mA `VLOW` pre-balance; `HYS_PRGM` ($10\ \mu\text{A}$ source); `TIMER` ($4/8/4\ \mu\text{A}$ to 3 V); 28-lead 4×5 mm QFN pinout (NC pins 2, 10, 13, 26); $\theta_{JA} = 43^\circ\text{C/W}$; no `SYNC` pin. |
| **[R2]** | Analog Devices, *Demonstration Circuit DC2543B: High Efficiency, High Density 48V-to-24V 20A Switched Capacitor Converter* (`DC2543B.pdf`) | https://www.analog.com/media/en/technical-documentation/user-guides/DC2543B.pdf | 36–60 V → 18–30 V; 10 A default / 20 A upgraded (+15× `GRM32ER71H106KA12L` 10 µF 50 V 1210 X7R); 98.7% @ 10 A, 98.4% @ 20 A; `BSC032N04LS` FETs; `EEHZA1K330P` 33 µF 80 V bulk cap; `/FAULT`-controlled output load disconnect requirement during startup pre-balance. |
| **[R3]** | Analog Devices Design Note, *High Efficiency, High Density, Switched Capacitor Converter for High Power Applications* | https://www.analog.com/en/resources/design-notes/high-efficiency-high-density-switched-capacitor-converter-for-high-power-applications.html | 48 V → 24 V @ 20 A (480 W) at 200 kHz; 99.3% peak / 98.4% full-load efficiency; $4000\text{ W/in}^3$, < 5 mm height; balanced thermal distribution without forced airflow. |
| **[R4]** | Analog Devices Design Note DN571, *170W Voltage Doubler in 23mm × 16.5mm Package* | https://www.analog.com/en/resources/design-notes/170w-voltage-doubler-in-23mm-16-5mm-package.html | 12 V → 24 V @ 7 A (170 W) at 500 kHz using 16× 10 µF X7R 1210 flying caps in 23 × 16.5 × 5 mm ($1500\text{ W/in}^3$, ~99% peak efficiency). |
| **[R5]** | Analog Devices, *LTC7825: High Efficiency Monolithic 2:1 Switched Capacitor DC/DC Converter* (`ltc7825.pdf`) | https://www.analog.com/media/en/technical-documentation/data-sheets/ltc7825.pdf | Monolithic 4×5 mm LGA; **$V_{\text{HIGH}}$ max 24 V** ($V_{\text{LOW}}$ 12 V); 12 A max; 97% @ 10 A; 40 V transient survival only with external OVP disconnect FET; 100 kHz–1.4 MHz. **Disqualified for 28 V aircraft bus.** |

---

## 2. Verified Component Datasheets (Priority #1 & Priority #2 BOMs)

| Ref ID | Manufacturer & MPN | Key Datasheet Citations |
|---|---|---|
| **[C1]** | Analog Devices `LT4363HMS-2#PBF` | *High Voltage Surge Stopper with Current Limit* (`4363fb.pdf` pp. 2, 4, 12, 15), MSOP-12 (`1:FB..6:SHDN, 7:OV, 8:UV, 9:GND, 10:FLT, 11:ENOUT, 12:TMR`), 4–80 V op (> 100 V surge, −60 V rev via Fig. 6 w/ `MMBT5551LT1G` + `BAS16HT1G`), −40 to +125 °C (H-grade), 1.275 V `FB`, 50 mV `SNS-OUT`, `-2` auto-retry (< 1% duty), `C_TMR` OV timer formula. |
| **[C2]** | Texas Instruments `TPS259827ONRGER` | *2.7-V to 24-V, 15-A, 2.7-mΩ Smart eFuse* (`SLVSEI3D` pp. 5, 7, 23, 55–56), 24-pin VQFN (`RGE0024M` split 2-EPAD: Pad 25 `IN` 2.70×1.45 mm, Pad 26 `GND` 2.70×0.85 mm, 0.40 mm gap), 30 V abs max, `EN/UVLO` 6.0 V rec / 7.0 V abs max, `LDSTRT` tie GND, `7O` = No-OVLO + Circuit Breaker + auto-retry, $R_{\text{ILIM}} = 1460/(I_{\text{ILIM}} - 0.11)$, < 400 ns trip. |
| **[C3]** | Infineon `BSC027N06LS5` | *OptiMOS 5 60V Logic-Level Power MOSFET*, PG-TDSON-8 (5×6 mm), $V_{DS} = 60\text{ V}$, $R_{DS(on)\max} = 3.9\text{ m}\Omega$ @ 4.5 V / $2.7\text{ m}\Omega$ @ 10 V, $Q_{G(0\text{–}4.5\text{V})} = 24\text{ nC}$ typ, $C_{oss} = 670\text{ pF}$ typ, $Q_{oss} = 43\text{ nC}$, $R_{\theta JC} = 0.9^\circ\text{C/W}$ typ / $1.5^\circ\text{C/W}$ max. |
| **[C4]** | Infineon `IPB020N10N5LF` | *OptiMOS 5 Linear FET 100V*, D²PAK (TO-263-3), $V_{DS} = 100\text{ V}$, $R_{DS(on)\max} = 2.0\text{ m}\Omega$ @ 10 V, enhanced wide linear FBSOA (10.2 A @ 56 V / 10 ms) for surge clamping without Spirito thermal instability. |
| **[C5]** | Infineon `BSC040N10NS5` | *OptiMOS 5 100V Power MOSFET*, PG-TDSON-8 (5×6 mm), $V_{DS} = 100\text{ V}$, $R_{DS(on)\max} = 4.0\text{ m}\Omega$ @ 10 V, 136 A @ 25 °C (reverse-polarity back-to-back blocking FET). |
| **[C6]** | Littelfuse `5.0SMDJ33CA` & `SMDJ17A` | *5.0SMDJ (5 kW Bidirectional) & SMDJ (3 kW) TVS Diode Datasheets*, DO-214AB (SMC): `5.0SMDJ33CA` (bidirectional, $V_{RWM}=\pm 33.0\text{ V}$, $V_{BR}=\pm 36.7\text{–}40.6\text{ V}$, $V_C=\pm 53.3\text{ V}$ @ 93.9 A); `SMDJ17A` ($V_{RWM}=17.0\text{ V}$, $V_{BR}=18.9\text{–}20.9\text{ V}$, $V_C=27.6\text{ V}$ @ 108.7 A). |
| **[C7]** | Würth Elektronik `7448031501` (10 A) & `7448052502` / `7448053201` (40 A) | *WE-CMBNC Nanocrystalline Common Mode Power Line Chokes*: `7448031501` (Size M, 1.0 mH, 15 A @ 70 °C, 3.2 mΩ max, 300 VAC, −55 to +125 °C, 23×17×25 mm, windings `1–4` & `2–3`, dots on `1, 2`, 1 kHz–300 MHz); `7448052502` (25 A, 2.5 mH, 2.2 mΩ); `7448053201` (32 A, 0.9 mH, 1.1 mΩ). |
| **[C8]** | Murata `PLT10HH401100PNL` & `PLT10HH101150PNL` | *PLT10HH High-Current SMD Common Mode Chokes* (Spec `JEFL243B-9101G-01` P2 & P9 Sec 13.5: Winding 1 = `1–2`, Winding 2 = `4–3`, dots on `1, 4`, 8.0 mm HV gap), 12.9×6.6×9.4 mm, 100 VDC, −55 to +125 °C: `401100` (10 A, 400 Ω @ 10 MHz, 3.6/4.1 mΩ DCR); `101150` (15 A, 100 Ω @ 10 MHz, 2.3 mΩ DCR). |
| **[C9]** | Murata `NFM31HK103R2A3L` | *EMIFIL 3-Terminal Low-ESL Feedthrough Capacitor*, 1206 (3216), 10 nF, 100 VDC, 10 A @ 105 °C, DCR ≤ 1.5 mΩ, sub-nH ESL. |
| **[C10]** | Coilcraft `XAL7070-472ME` & `XAL1010-102ME` | *XAL Shielded Composite Power Inductors*, AEC-Q200 Grade 1 (−40 to +125 °C / 165 °C max): `XAL7070-472ME` (4.7 µH, 13.0/14.26 mΩ, 15.2 A Isat, 10.5 A Irms @ 20 °C / 13.6 A @ 40 °C, 26 MHz SRF); `XAL1010-102ME` (1.0 µH, 1.00/1.10 mΩ, 55 A Isat, 32 A Irms @ 20 °C rise, 42 MHz SRF). |
| **[C11]** | Murata `GRM32ER71H106KA12L`, `GRM32DR72A225KA12L`; TDK `CGA6P3X7S2A475K200AE`, `CGA5L2C0G2A103J160AA` | High-ripple low-ESR 1210/1206 X7R/X7S/C0G MLCCs rated 50 V (14 V/C_FLY) and 100 V (28 V bus), −55 to +125 °C, AEC-Q200 (`CGA`). |
| **[C12]** | KEMET `C1206C222KCRACAUTO` & Murata `GCM31A7U2E102JX01D` | High-voltage Y-capacitors: 2.2 nF 500 V X7R 1206 AEC-Q200 & 1.0 nF 250 V U2J/C0G 1206 AEC-Q200 (−55 to +125 °C). |
| **[C13]** | Panasonic `EEH-ZA1K330P` & `EEH-ZA1H101P` | *ZA Series Conductive Polymer Hybrid Aluminum Capacitors*, AEC-Q200, 10,000 h @ 105 °C: 33 µF 80 V (36 mΩ ESR, 1.7 A rms) & 100 µF 50 V (28 mΩ ESR, 2.0 A rms). |
| **[C14]** | Vishay `WSL25123L000FEA` & `WSL25126L000FEA` | *Power Metal Strip Current Sense Resistors*, 2512, 1 W, ±1%, AEC-Q200, −65 to +170 °C, 3 mΩ and 6 mΩ. |
| **[C15]** | Laird Performance Materials `BMI-S-230-F` + `BMI-S-230-C` | *2-Piece Board-Level RF Shield Can* (Frame + Removable Cover), 50.80 × 38.10 × 5.23 mm, nickel-silver alloy, stock KiCad footprint `RF_Shielding:Laird_Technologies_BMI-S-230-F_50.8x38.1mm`. |
| **[C16]** | Würth Elektronik `74651174` / `74650174` & `74655095` | *REDCUBE THR High-Current Screw-Stud Terminals*: `74651174` (External M4 Stud, 50 A); `74650174` (Internal M4 Thread, 50 A); `74655095` (Internal M5 Thread, 8-pin THR, 85 A for 40 A bus). |
| **[C17]** | onsemi `NSR0340HT1G`, `BAS16HT1G`, `MMBT5551LT1G` | Auxiliary semiconductors: `NSR0340HT1G` Schottky (40 V, 250 mA, 320 mV @ 20 mA, 6 pF, SOD-323); `BAS16HT1G` (100 V switching diode, SOD-323); `MMBT5551LT1G` (160 V NPN, SOT-23, `4363fb` Fig. 6 reverse-polarity gate pull-down). |
| **[C18]** | Texas Instruments `LM5069MM-2/NOPB` | *9V–80V Positive Hot Swap Controller with Power Limiting*, `-2` Auto-Retry variant, 55 mV sense threshold (Priority #2 40 A output eFuse). |

---

## 3. Avionics Standards & Peer-Reviewed Academic Literature

| Ref ID | Citation | Role in Architecture |
|---|---|---|
| **[S1]** | RTCA/DO-160G (2010), *Environmental Conditions and Test Procedures for Airborne Equipment*, Section 16 (*Power Input*, 28 VDC Cat B/Z), Section 17 (*Voltage Spike*, Cat A 600 V / 10 µs / 50 Ω), Section 21 (*Emission of Radio Frequency Energy*, Cat M & Cat H, 5 µH LISN). | Primary avionics electrical survival and EMI compliance specification. |
| **[S2]** | U.S. DoD MIL-STD-704F (2004), *Aircraft Electric Power Characteristics*, 28 VDC Normal (22–29 V), Abnormal (20–31.5 V), Overvoltage Transients (up to 50 V / 12.5 ms). | Cross-check envelope for 28 V aircraft power quality. |
| **[S3]** | IEC / CISPR 25 (Ed. 4 / Ed. 5), *Vehicles, boats and internal combustion engines – Radio disturbance characteristics – Limits and methods of measurement for the protection of on-board receivers*, Class 5 (CE voltage 150 kHz–108 MHz, ALSE RE 1 m). | Secondary automotive/mobile ultra-low-EMI cross-check benchmark. |
| **[S4]** | IPC-2221B, *Generic Standard on Printed Board Design*, Section 6.2 (Conductor current capacity: $I = k \Delta T^{0.44} A^{0.725}$, $k=0.048$ outer, $k=0.024$ inner). | Trace/pour copper width and thermal rise sizing ($\Delta T \le 20^\circ\text{C}$ at $1.25\times$ current). |
| **[A1]** | M. D. Seeman and S. R. Sanders, *"Analysis and Optimization of Switched-Capacitor DC-DC Converters,"* *IEEE Transactions on Power Electronics*, vol. 23, no. 2, pp. 841–851, Mar. 2008. | Exact SSL/FSL equivalent output resistance theorem ($R_{eq} = \sqrt{R_{\text{SSL}}^2 + R_{\text{FSL}}^2}$) governing `C_FLY` and MOSFET loss optimization. |
| **[A2]** | R. D. Middlebrook, *"Input Filter Considerations in Design and Application of Switching Regulators,"* *IEEE Industry Applications Society Annual Meeting (IAS)*, pp. 366–382, Oct. 1976. | Input & output EMI LC filter damping criterion ($|Z_{\text{out,filter}}| \ll |Z_{\text{in,neg}}|$) and optimal parallel R-C damper sizing ($C_d \ge 3 C_f$, $R_d \approx Z_0$). |
| **[A3]** | D. Maksimovic, R. W. Erickson, *"Fundamentals of Power Electronics"*, 3rd Ed., Springer, 2020; and K. K. Sano / R. C. N. Pilawa-Podgurski et al., *"A General Method for Analyzing Resonant and Soft-Charging Operation of Switched-Capacitor Converters,"* IEEE Trans. Power Electron. & H. B. Sambo, Y. Zhu, R. C. N. Pilawa-Podgurski, *"Autotuning of Resonant Switched-Capacitor Converters for Zero Current Switching,"* IEEE APEC/TPEL, 2020. | First-principles proof of series resonant ZCS inductance ($L_r = [(2\pi f_{SW})^2 C_{\text{FLY}}]^{-1} = 6.75\text{ nH}$) vs. ceramic detuning risk without closed-loop ZCS tracking. |
| **[A4]** | H. W. Ott, *Electromagnetic Compatibility Engineering*, Wiley, 2009, Chapters 6, 11, 16, 17. | RF shield-can aperture cutoff SE, via fence $\lambda/20$ spacing, common-mode cable radiation model, and single-point RF chassis bonding without ground loops. |
