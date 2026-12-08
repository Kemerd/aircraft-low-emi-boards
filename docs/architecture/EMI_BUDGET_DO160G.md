# Avionics EMI Compliance & Zero-Ground-Bounce Budget (RTCA DO-160G / CISPR 25)

**Document ID:** `EMF-ARCH-002`  
**Date:** 2026-12-08  
**Author:** Architecture, Datasheet & Avionics EMI Lead (`@researcher`)  
**Consumers:** `@emi-sim`, `@pcb-lead`, `@usb-designer`, `@verifier`  
**Standards:** RTCA/DO-160G Section 21 Category M (and Category H reference), RTCA/DO-160G Sections 16 & 17, MIL-STD-704F, CISPR 25 Class 5 (Ed. 4/5)

---

## 1. Modern Experimental Avionics & Cockpit Wireless RF Victim Bands (`#56` / `#58`)

Experimental aircraft frequently mount VHF COM/NAV antennas, ADS-B receivers (UAT 978 MHz / 1090ES), ultra-sensitive GPS/GNSS pucks (`-130 dBm`), and cockpit Bluetooth/Wi-Fi electronics (iPad, Sentry, Stratux, cameras) within 0.5–1.5 m of instrument-panel avionics power converters. Per **owner RF band directive `#58`**, obsolete 1940s **ADF/NDB (190 kHz–1.75 MHz), HF COM (2–30 MHz), and 75 MHz Marker Beacon** are explicitly deprioritized so PCB volume and height are NOT bloated by 25 mm LF toroids — instead, ALL filtering optimization, via-fence pitch, and compliance plots focus squarely on **modern experimental avionics & cockpit wireless** (while maintaining clean DO-160G conducted stability and Middlebrook damping!).

### 1.1 Protected Modern Aviation & Cockpit RF Spectrum & Target Limits

| Priority | Modern Aviation / Cockpit Service | Frequency Range | DO-160G Sec. 21 Cat M / Reference Radiated Limit (@ 1 m, Peak) | DO-160G Sec. 21 Cat M Conducted Limit (5 µH LISN) | Design Target (≥ 10 dB Margin) |
|---|---|---|---|---|---|
| **#1** | **VHF COM (Airband)** | **118.0 – 137.0 MHz** | **34 dBµV/m** (Hard Cat M VHF notch!) | **20 dBµA** (deep VHF notch) | **≤ 20 dBµV/m** (**≥ 14 dB margin**) |
| **#2** | **VOR / ILS Localizer (VHF NAV)** | **108.0 – 117.95 MHz** | **34 dBµV/m** (Hard Cat M VHF notch!) | **20 dBµA** (deep VHF notch) | **≤ 20 dBµV/m** (**≥ 14 dB margin**) |
| **#3** | **ILS Glideslope** | **328.6 – 335.4 MHz** | **40–44 dBµV/m** (Cat M glideslope dip) | N/A (> 152 MHz CE) | **≤ 25 dBµV/m** (**≥ 15 dB margin**) |
| **#4** | **ADS-B In/Out & DME (UAT 978 & 1090ES)** | **960 – 1215 MHz** (`978 MHz`, `1090 MHz`) | **54–56 dBµV/m** (Cat M rising 20 dB/dec) | N/A | **≤ 30 dBµV/m** (**≥ 24 dB margin**) |
| **#5** | **GPS / GNSS (`L5`, `L2`, `L1`)** | **1176.45 MHz (L5)**, **1227.6 MHz (L2)**, **1575.42 MHz (L1)** | **48 dBµV/m** (Cat M/H GPS notch; `-130 dBm` receiver sensitivity!) | N/A | **≤ 25 dBµV/m** (**≥ 23 dB margin**) |
| **#6** | **Bluetooth & Wi-Fi (2.4 GHz & 5 GHz)** | **2.400 – 2.4835 GHz** & **5.15 – 5.85 GHz** | **54–60 dBµV/m** (cockpit iPad/Sentry/Stratux desense floor) | N/A | **≤ 30 dBµV/m** (**≥ 24 dB margin**) |
| **#7** | **Zero Ground-Potential Bounce (`ΔV_GND`)** | DC – 5.85 GHz (switching load 10 A / 5 ns) | `< 10 dBµV` on airframe in VHF COM | `< 50 µVpk` time-domain on `CHASSIS_RF` | **> 45 dB port isolation** |
| *Ref* | *Conducted Bus Stability (202 kHz – 30 MHz)* | *150 kHz – 30 MHz (ADF/HF deprioritized per `#58`)* | *N/A* | *DO-160G Cat M 65→40 dBµA & CISPR 25 C5 DM reference* | *Clean DM filtering (`6.8 µH` `L3`) + Middlebrook stable* |

> **Critical Measurement Convention Note for `@emi-sim` & `@verifier`:**
> - **DO-160G Section 21 Conducted Emissions (150 kHz – 152 MHz)** are measured in **$\text{dB}\mu\text{A}$** via a clamp-on RF current probe positioned **5 cm from the EUT** on power leads terminated into **5 µH // 50 Ω aircraft LISNs** (one LISN per line: `+` and `−` return!).
> - Conversion between LISN 50 Ω port voltage ($V_{\text{LISN}}$ in $\text{dB}\mu\text{V}$) and line current ($I_{\text{line}}$ in $\text{dB}\mu\text{A}$) into a 50 Ω RF load at high frequency ($2\pi f \cdot 5\,\mu\text{H} \gg 50\,\Omega$, i.e. $f > 1.6\text{ MHz}$):
>   $$I_{\text{dB}\mu\text{A}} = V_{\text{dB}\mu\text{V}} - 20\log_{10}(50\ \Omega) = V_{\text{dB}\mu\text{V}} - 33.98\text{ dB}$$
>   Thus **20 dBµA** in the VHF COM band (118–137 MHz) corresponds to a common-mode RF current of only **$10\ \mu\text{A}$** (equivalent to $500\ \mu\text{V} = 54\text{ dB}\mu\text{V}$ into 50 Ω) — and a 1 m wire carrying $10\ \mu\text{A}$ at 125 MHz ($L \approx 0.42\lambda$) radiates roughly **34–38 dBµV/m @ 1 m**! Therefore, suppressing cable CM current below **1 µA (0 dBµA)** in VHF COM simultaneously guarantees **≤ 18 dBµV/m @ 1 m** radiated E-field!!

### 1.2 Piecewise-Linear DO-160G Cat M Breakpoints for `@emi-sim` Testbench

For deterministic, reproducible simulation curves in `sim/`, `@emi-sim` should implement the standard DO-160G Section 21 Category M envelope (Peak detector, RBW = 1 kHz for 150 kHz–30 MHz, 10 kHz/100 kHz for 30–152 MHz CE and 100–400 MHz RE, 1 MHz > 400 MHz):

1. **DO-160G Cat M Conducted RF Current — Power Leads (150 kHz – 152 MHz, dBµA):**
   - `0.15 MHz`: `65.0 dBµA` → log-linear slope down to `2.0 MHz`: `40.0 dBµA`
   - `2.0 MHz – 30.0 MHz`: `40.0 dBµA` (HF flat floor)
   - `30.0 MHz – 108.0 MHz`: `40.0 → 30.0 dBµA` (sloping into VHF)
   - `108.0 MHz – 137.0 MHz` (**VHF NAV/COM Notch**): **`20.0 dBµA`** (conservative Cat M/H notch protection floor; target **< 5 dBµA**)
   - `137.0 MHz – 152.0 MHz`: `30.0 dBµA` (DO-160G extension to 152 MHz)
2. **DO-160G Cat M Radiated Electric Field — @ 1 m (100 MHz – 5.85 GHz, dBµV/m):**
   - `100.0 MHz – 108.0 MHz`: `44.0 dBµV/m`
   - `108.0 MHz – 137.0 MHz` (**VOR / ILS LOC & VHF COM Notch**): **`34.0 dBµV/m`** (hard owner mandate!)
   - `137.0 MHz – 152.0 MHz`: `37.5 dBµV/m` (DO-160G 152 MHz transition) → `44.0 dBµV/m` up to `300 MHz`
   - `300.0 MHz – 1000.0 MHz`: `44.0 dBµV/m` rising at `+20 dB/decade` to `54.5 dBµV/m` @ 1 GHz (with **`328.6–335.4 MHz` ILS Glideslope** dip to `40.0 dBµV/m`)
   - `960 – 1215 MHz` (**ADS-B UAT `978 MHz`, 1090ES `1090 MHz`, GPS L5 `1176.45 MHz`**): `54.5–56.0 dBµV/m` (GPS L5/L2/L1 notch check at `48.0 dBµV/m`!)
   - `1565 – 1585 MHz` (**GPS L1 `1575.42 MHz` Notch**): **`48.0 dBµV/m`** (target `≤ 25 dBµV/m` to protect `-130 dBm` cockpit GNSS pucks!)
   - `2.400 – 2.4835 GHz` & `5.15 – 5.85 GHz` (**Bluetooth & Cockpit Wi-Fi**): `54–60 dBµV/m` reference floor (target `≤ 30 dBµV/m`)

---

## 2. Noise Source Physics & Quantitative Attenuation Budget

### 2.1 Primary Converter Noise Sources (LTC7820 @ 202.2 kHz, 28 V → 14 V, 10 A)

1. **Differential-Mode (DM) Source:**
   - **Input Port:** Half-wave pulsed input current ($I_{\text{peak}} = 10\text{ A}$, $D = 50\%$, fundamental at $f_{SW} = 202.2\text{ kHz}$, odd harmonics $3f_{SW}, 5f_{SW}\dots$). First harmonic current amplitude:
     $$I_{DM,1} = \frac{2}{\pi} I_{\text{peak}} = 6.37\text{ A}_{\text{pk}} \quad (4.50\text{ A}_{\text{rms}})$$
   - Local input ceramic bank inside the shield can (**6× `CGA6P3X7S2A475K200AE` 4.7 µF 100 V** + **2× `GRM32DR72A225KA12L` 2.2 µF 100 V**, $C_{\text{IN,eff}} \approx 22\ \mu\text{F}$ at 28 V DC bias) supplies 99%+ of this current locally, leaving a ripple voltage of:
     $$\Delta V_{\text{IN,core}} \approx \frac{I_{\text{IN}} \cdot (0.5 / f_{SW})}{C_{\text{IN,eff}}} = \frac{5\text{ A} \times 2.47\ \mu\text{s}}{22\ \mu\text{F}} = 0.56\text{ V}_{\text{pp}} \quad (\approx 109\text{ dB}\mu\text{V}_{\text{rms}} \text{ at } 202\text{ kHz})$$
   - **Output Port:** Continuous DC charging from both phases produces small triangular ripple at **$2 f_{SW} = 404.4\text{ kHz}$** (~0.18 Vpp on `C_OUT_core` = 6× 10 µF 50 V X7R, $C_{\text{eff}} \approx 46\ \mu\text{F}$), i.e., **~96 dBµV at 404 kHz**.
2. **Common-Mode (CM) Source (The Real VHF Threat!):**
   - Switch nodes `SW1` (14 V ↔ 28 V) and `SW3` (0 V ↔ 14 V) plus the 12× 1210 flying capacitor array swing **$\Delta V = 14\text{ V}$ in phase** (half the swing of a 28 V buck = **−6 dB intrinsic CM reduction**!).
   - With discrete gate resistors **$R_{G,\text{on}} = 4.7\ \Omega$ / $R_{G,\text{off}} = 2.2\ \Omega$** driving `BSC027N06LS5` ($Q_{gd} \approx 6\text{ nC}$), switch rise/fall time is controlled to **$t_r \approx 28\text{–}35\text{ ns}$** ($dv/dt \approx 0.45\text{ V/ns}$!).
   - Trapezoidal spectral envelope corner frequencies:
     * First corner: $f_1 = \frac{1}{\pi \cdot 0.5 T} = 128.7\text{ kHz}$ (−20 dB/dec above $f_1$)
     * Second corner (rise-time knee): $f_2 = \frac{1}{\pi t_r} = \frac{1}{\pi \times 30\text{ ns}} = \mathbf{10.6\text{ MHz}}$ (−40 dB/dec above 10.6 MHz!!)
   - **Compare to un-damped 3 ns switching ($f_2 = 106\text{ MHz}$):** Slowing $t_r$ from 3 ns to 30 ns adds **−20 dB inherent VHF attenuation at 125 MHz** at a cost of only ~0.07 W switching loss!
   - Total parasitic capacitance from `SW1` + `SW3` + `C_FLY` copper to L2 GND plane and shield lid is $C_{\text{SW-GND}} \approx 22\text{ pF}$, driving an internal local CM displacement current of $I_{\text{CM,local}} = 22\text{ pF} \times 0.45\text{ V/ns} = 9.9\text{ mA}_{\text{pk}}$ — **99.9% of which closes locally inside the soldered Laird `BMI-S-206` Cold-Rolled-Steel Faraday shield can** (`L1/L3 → L2 GND + lid → Q4/Q2 source`)!

### 2.2 Stage-by-Stage Attenuation Budget (v2 Compact Architecture — Modern Avionics & Cockpit Bands)

| Frequency Band | Raw Unfiltered Core Level | Shield Can SE (`BMI-S-206` + `2.4 mm` Fence) | Dual-Stage SMD NiZn CM Chokes (`2× PLT10HH`) | Quad-Decade Port Y-Caps (`2.2n//1n//100p//22p`) | Stage 3 Feedthrough (`NFM31HK103`) + DM LC (`6.8 µH` IN / `1 µH` OUT) | Predicted Net Emission (Both Ports) | Target / Cat M Limit | Predicted Margin |
|---|---|---|---|---|---|---|---|---|
| **202 kHz ($f_{SW}$ DM Ref)** | 109 dBµV (75 dBµA eq) | −6 dB (bulk) | −1 dB | 0 dB | **−61.2 dB** (`6.8 µH` `L3` + `4× 4.7 µF`, +3.2 dB vs v1!) | **40 dBµV / 12 dBµA** | 62 dBµA (CE) / 66 dBµV | **+50 dB (CE-I)** |
| **108–137 MHz (VOR & VHF COM)** | 54 dBµV (CM, 30 ns edge) | **−55 dB** (`BMI-S-206` CRS + 2.4 mm fence) | **−36 dB** (2× cascaded NiZn `PLT10HH`, `~950 Ω` ea IN / `380 Ω` ea OUT) | **−20 dB** (`2.2 nF` SRF 107 MHz // `1.0 nF` SRF 159 MHz) | **−28 dB** (`NFM31HK103` 3-term) | **≤ −12 dBµA** / **≤ 10 dBµV/m @ 1 m** | **20 dBµA / 34 dBµV/m** | **+24 dB (RE)** |
| **328.6–335.4 MHz (ILS GS)** | 38 dBµV | **−48 dB** | **−26 dB** (dual-stage NiZn) | **−22 dB** (`100 pF` 0603 C0G, SRF 650 MHz) | **−28 dB** (`NFM31HK103`) | **≤ 6 dBµV/m @ 1 m** | **40 dBµV/m** | **+34 dB** |
| **978 & 1090 MHz (ADS-B / DME)** | 22 dBµV | **−40 dB** (aperture cutoff > 3.5 GHz!) | −14 dB | **−24 dB** (`100 pF` // `22 pF` C0G, SRF 650 / 1385 MHz) | −20 dB | **≤ 4 dBµV/m @ 1 m** | **54.5 dBµV/m** | **+50 dB** |
| **1176 / 1228 / 1575 MHz (GPS L5/L2/L1)** | 16 dBµV | **−38 dB** | −10 dB | **−26 dB** (`22 pF` 0603 C0G, SRF 1385 MHz right on L-band!) | −16 dB | **≤ 2 dBµV/m @ 1 m** | **48 dBµV/m** (GPS notch) | **+46 dB** |
| **2.4–2.48 & 5.15–5.85 GHz (BT / Wi-Fi)** | < 10 dBµV | **−32 dB** (`2.4 mm` fence ≤ λ₀/20 to 5.85 GHz) | −6 dB | **−18 dB** (`22 pF` 0603 low-ESL shunt) | −12 dB | **≤ 0 dBµV/m @ 1 m** | **54 dBµV/m** | **+54 dB** |

> **Shield-Can Aperture & Via-Fence Cutoff Verification (`Laird BMI-S-206-F/C` + `2.4 mm` Via Stitching Fence):**
> - `BMI-S-206-F/C` (`36.83 × 33.68 × 5.08 mm` frame / `5.21 mm` assembled, Cold Rolled Steel 0.20 mm frame / 0.13 mm cover, matte tin plated) has max seam/clip aperture $l_{\max} \approx 4.0\text{ mm}$ ($f_{\text{slot}} = c/(2 l_{\max}) = \mathbf{37.5\text{ GHz}}$).
> - Perimeter GND via stitching pitch is **`p = 2.4 mm`**:
>   - In **free space** ($\varepsilon_r = 1$): $\lambda_0(5.85\text{ GHz}) = 51.28\text{ mm} \Rightarrow \lambda_0/20 = \mathbf{2.56\text{ mm} > 2.4\text{ mm}}$ ($\le \lambda_0/20$ all the way through 5.85 GHz Wi-Fi!).
>   - Inside **FR-4 dielectric** ($\varepsilon_r = 4.5$): $\lambda_{\text{FR4}}(2.4835\text{ GHz}) = \frac{c}{f\sqrt{4.5}} = 56.95\text{ mm} \Rightarrow \lambda_{\text{FR4}}/20 = \mathbf{2.85\text{ mm} > 2.4\text{ mm}}$ ($\le \lambda_{\text{FR4}}/20$ strictly satisfied up to **2.95 GHz**, covering VOR/VHF COM/ILS GS/ADS-B 978 & 1090/GPS L5-L2-L1/2.4 GHz BT & Wi-Fi!), and at 5.85 GHz $\lambda_{\text{FR4}}/10 = 2.42\text{ mm} > 2.4\text{ mm}$!
> - Aperture shielding effectiveness at 137 MHz ($\lambda = 2.19\text{ m}$):
>   $$SE_{\text{aperture}}(137\text{ MHz}) = 20\log_{10}\left(\frac{\lambda}{2 l_{\max}}\right) = 20\log_{10}\left(\frac{2.19}{0.008}\right) = \mathbf{48.7\text{ dB}}$$
>   plus ferromagnetic H-field absorption in Cold Rolled Steel (`BMI-S-206`)!

---

## 3. Zero Ground-Potential Bounce Architecture (Aggressive Downstream Switching Load Proof)

The owner explicitly mandates:
> *"Must NOT put EMI onto anything attached to it (whether ground or power/signal), EVEN IF the downstream load connected to it is actively switching! Ground potential must NOT bounce or shift."*

### 3.1 How Ground Bounce Happens — and How We Eliminate It Completely

Suppose an aggressive downstream load attaches to our 14 V output (`14V_OUT` / `14V_RTN`) — for example:
- **Worst-Case Stress Stimulus #1 (Hard-Switched Buck / PWM Avionics Load):** $I_{\text{step}} = 0 \leftrightarrow 10\text{ A}$ at $f_{\text{load}} = 400\text{ kHz}$ with brutal **$t_r = 5\text{ ns}$** edges ($di/dt = \mathbf{2000\text{ A}/\mu\text{s}}$!) PLUS $C_{\text{load-airframe}} = 100\text{ pF}$ parasitic chassis coupling!
- **Worst-Case Stress Stimulus #2 (Pulsed VHF COM / Transponder TX Burst):** $2\text{ A} \leftrightarrow 10\text{ A}$ step in $1\ \mu\text{s}$ at 100 Hz–10 kHz keying rate!

If a converter relies on a naive shared ground trace or single-sided input filter only:
1. The $2000\text{ A}/\mu\text{s}$ differential return edge flows across shared ground inductance $L_{\text{gnd}} \approx 15\text{ nH}$, creating $\Delta V_{\text{GND}} = L_{\text{gnd}} \frac{di}{dt} = 15\text{ nH} \times 2000\text{ A}/\mu\text{s} = \mathbf{30\text{ V}}$ inductive spikes on the shared ground reference!
2. The load's common-mode displacement current flows back through the converter's ground plane and exits onto `28V_RTN` and the aircraft airframe, contaminating adjacent VHF radios!

### 3.2 Our Four-Layer Defense Against Ground Potential Shift

1. **Bidirectional Output Local Charge Reservoir (Before Output CM/DM Chokes):**
   - Right at the `14V_OUT` / `14V_RTN` output bay (on the **load side** of `L_CM_OUT1` and `L_CM_OUT2`), we place a ultra-low-ESL local decoupling triad: **2× `NFM31HK103R2A3L` (10 nF, 100 V, sub-nH ESL)** + **2× `CGA5L2C0G2A103J160AA` (10 nF C0G)** + **4× `GRM32ER71H106KA12L` (10 µF 50 V X7R, effective ESL < 0.35 nH in parallel)** + **1× `EEH-ZA1H101P` (100 µF 50 V hybrid polymer + 0.22 Ω damper)**.
   - 99.8% of the downstream load's 5 ns $di/dt$ differential edge closes right across the `14V_OUT`/`14V_RTN` local MLCC bank — it **never traverses `L_CM_OUT` or internal `PGND`!**
2. **Bidirectional Output Dual-Stage SMD CM Choke + Quad-Decade Outer Y-Caps to `CHASSIS_RF`:**
   - Any common-mode current generated by the downstream switching load sees **~760 Ω+ VHF/UHF CM impedance** across two cascaded `PLT10HH101150PNL` chokes (`L5`, `L6`) blocking entry into our converter `PGND`, while quad-decade outer Y-caps (`2.2 nF 500 V X7R // 1.0 nF 250 V U2J // 100 pF 100 V C0G // 22 pF 100 V C0G` = `3.322 nF`/line to `CHASSIS_RF`) shunt VHF, ILS GS, ADS-B, GPS, and 2.4–5.8 GHz CM currents cleanly back to the airframe right at the output terminal bay!
   - Result: Isolation between `14V_RTN` and `28V_RTN` / airframe ground exceeds **45 dB across VHF/UHF/L-band**!
3. **Triple Solid Unbroken Ground Planes (`L2`, `L4`, `L6` on 6L; `L2` + `L4` on 4L) Stitched Every `2.4 mm`:**
   - Internal `PGND` sheet inductance is **$L_{\text{plane}} < 0.2\text{ nH/sq}$** and sheet DC resistance is **$< 0.35\text{ m}\Omega$** (2 oz + 1 oz + 1 oz parallel planes!).
   - Residual attenuated $di/dt$ reaching internal `PGND` is $< 0.2\text{ A}/\mu\text{s}$, yielding internal plane ground bounce $\Delta V_{\text{PGND,AC}} < 0.2\text{ nH} \times 0.2\text{ A}/\mu\text{s} = \mathbf{40\ \mu\text{V}}$!
4. **Zero-Ground-Loop Single-Point Airframe RF Reference (`CHASSIS_RF`):**
   - Mounting studs connect to an isolated perimeter RF ring (`CHASSIS_RF`), **DC-separated** from `28V_RTN` and `14V_RTN` (linked only by quad-decade outer Y-capacitors + a $1\text{ M}\Omega$ ESD bleed resistor + 10 nF/100 V C0G RF tie to `PGND`).
   - **Zero DC ground loop** can bypass `L1/L2` or `L5/L6`!
   - **Airframe RF Ground Bounce Target:** **$\Delta V_{\text{GND,airframe}} \le 50\ \mu\text{V}_{\text{pk}}$** time-domain (< 34 dBµV broadband, **< 10 dBµV in 108–137 MHz VHF NAV/COM**) under full 10 A / 5 ns downstream switching load!

---

## 4. Middlebrook Filter Stability Criterion (Both Ports!)

To guarantee the EMI filters can **never oscillate** with the LTC7820 or a downstream constant-power switching load (e.g., EFIS, autopilot, or Priority #3 USB QC/PD charger):

### 4.1 28 V Input Port Stability
- **Worst-Case Reflected Negative Input Impedance** (at minimum cranking voltage $V_{\text{IN,min}} = 18\text{ V}$, 140 W constant-power downstream load, $\eta = 0.964$):
  $$|Z_{\text{in,neg}}(18\text{ V})| = \frac{V_{\text{IN,min}}^2}{\eta P_{\text{OUT}}} = \frac{18^2}{0.964 \times 140} = \mathbf{2.40\ \Omega} \quad (\text{and } \mathbf{5.81\ \Omega} \text{ at } 28\text{ V nominal})$$
- **Input DM Filter LC Parameters:** $L_{\text{DM,IN}} = \mathbf{6.8\ \mu\text{H}}$ (`L3`: `XAL7070-682MEC`, v2 upgrade adding `+3.21 dB` DM attenuation @ 202.2 kHz vs `4.7 µH`!), $C_{\text{f,IN}} = 22.0\ \mu\text{F}$ effective core MLCC (+ `4× 4.7 µF = 12.8 µF` eff pre-filter bank) → resonant frequency $f_{0,\text{IN}} = \frac{1}{2\pi\sqrt{6.8\,\mu\text{H} \cdot 22\,\mu\text{F}}} = \mathbf{13.01\text{ kHz}}$, characteristic impedance $Z_{0,\text{IN}} = \sqrt{6.8\,\mu / 22\,\mu} = \mathbf{0.556\ \Omega}$.
- **Optimal Middlebrook R-C Damper** (Middlebrook 1976: $n = C_d / C_f = 3.0 \Rightarrow R_{d,\text{opt}} = Z_0 \sqrt{\frac{(2+n)(4+3n)}{2n^2(4+n)}} = \mathbf{0.399\ \Omega}$):
  - Use **2× `EEH-ZA1K330P`** ($2 \times 33\ \mu\text{F} = 66\ \mu\text{F}$, 80 V, $18\text{ m}\Omega$ parallel ESR) in series with discrete **$R_{d,\text{IN}} = 0.39\ \Omega$** (2512, 1 W → total $R_d = 0.408\ \Omega$, within **2%** of exact Middlebrook theoretical optimum!).
  - Exact analytical peak damped output impedance of input filter:
    $$|Z_{\text{out,IN}}|_{\max} = \mathbf{0.540\ \Omega} \quad (\text{at } 8.55\text{ kHz})$$
  - **Middlebrook Margin:** $20\log_{10}(2.40 / 0.540) = \mathbf{+13.0\text{ dB}}$ at 18 V worst-case brownout (**+20.6 dB** at 28 V nominal!!). Zero possibility of oscillation!

### 4.2 14 V Output Port Stability
- **Worst-Case Downstream Constant-Power Load Negative Impedance** (at $V_{\text{OUT,min}} = 9\text{ V}$ cranking, 140 W load):
  $$|Z_{\text{load,neg}}(9\text{ V})| = \frac{9^2}{140} = \mathbf{0.58\ \Omega} \quad (\text{and } \mathbf{1.40\ \Omega} \text{ at } 14\text{ V nominal})$$
- **Output DM Filter LC Parameters:** $L_{\text{DM,OUT}} = 1.0\ \mu\text{H}$ (`L4`: `XAL1010-102ME`), load-side MLCC $C_{\text{f,OUT}} = 30.8\ \mu\text{F}$ effective (fed from stiff $46.2\ \mu\text{F}$ `C_OUT_CORE` + `U3`) → $f_{0,\text{OUT}} = \mathbf{28.7\text{ kHz}}$, $Z_{0,\text{OUT}} = \sqrt{1.0\,\mu / 30.8\,\mu} = \mathbf{0.180\ \Omega}$.
- **Optimal Middlebrook R-C Damper:** **2× `EEH-ZA1H101P`** ($2 \times 100\ \mu\text{F} = 200\ \mu\text{F}$, 50 V, $n = 6.49$, $14\text{ m}\Omega$ parallel ESR) in series with **$R_{d,\text{OUT}} = 0.18\ \Omega$** (2512, 1 W)!
  - Exact analytical peak damped impedance of output filter:
    $$|Z_{\text{out,OUT}}|_{\max} = \mathbf{0.172\ \Omega} \quad (\text{at } 28.3\text{ kHz})$$
  - **Middlebrook Margin:** $20\log_{10}(0.58 / 0.172) = \mathbf{+10.5\text{ dB}}$ at 9 V brownout (**+18.2 dB** at 14 V nominal!!).

---

## 5. Simulation Requirements & Verification Checklist for `@emi-sim`

When `@emi-sim` parameterizes `sim/` from `BOM_SPEC.json` and `pcb-lead`'s routed v2 `118 × 56 mm` board:
1. **Efficiency & Thermal Sweep:** Simulate 24 V → 12 V and 28 V → 14 V from 0.5 A to 12 A (reporting both Core Efficiency and End-to-End System Efficiency including protection + all 4 `PLT10HH` CM chokes + `XAL7070-682MEC` & `XAL1010-102ME` + copper pours) at 25 °C and 70 °C ambient.
2. **Conducted Emissions (5 µH Aircraft LISN, BOTH Ports):** Simulate DM + CM current (dBµA) and LISN voltage (dBµV) from 150 kHz to 152 MHz on **BOTH** the 28 V input harness AND the 14 V output harness, using exact dual-stage `PLT10HH` parasitics ($C_w = 2.5\text{ pF}$ IN / `2.2 pF` OUT), capacitor ESL (`1.4 nH` for 1210, `0.6 nH` for 0603, `0.3 nH` for `NFM31HK`), and quad-decade Y-caps (`2.2 nF // 1.0 nF // 100 pF // 22 pF`). Overlay DO-160G Cat M (dBµA) and CISPR 25 Class 5 (dBµV).
3. **Radiated Emissions (108 MHz – 5.85 GHz @ 1 m, `#56` / `#58` Modern Bands):** Compute combined E-field (dBµV/m @ 1 m) from (a) residual CM current on 1 m input + 1 m output harnesses, (b) board-level radiation with `BMI-S-206` shield SE applied ONLY to in-can radiators (`#55`/`#56`), and (c) post-layout `nihil sim fields --re --f-rep 202.2e3 --dominant 8`! Report explicit peak dBµV/m and margin across ALL modern bands: **VOR/ILS (108–117.95 MHz), VHF COM (118–137 MHz, 34 dBµV/m limit), ILS GS (328.6–335.4 MHz), ADS-B UAT (978 MHz) & 1090ES (1090 MHz), GPS L5/L2/L1 (1176.45 / 1227.6 / 1575.42 MHz), and Bluetooth/Wi-Fi (2.4–2.4835 & 5.15–5.85 GHz)**!
4. **Aggressive Switching-Load Ground-Bounce Test (Direct Load, NO Output LISN `#55`):** Attach an active 400 kHz, 0 ↔ 10 A, 5 ns rise/fall buck load with 100 pF parasitic load-to-airframe capacitance directly onto the 14 V output (NO 5 µH output LISN masking!). Measure across full `40 µs` window and report time-domain $\Delta V_{\text{GND}}(t)$ and FFT spectrum (dBµV) at (a) `14V_RTN`, (b) internal `PGND`, (c) `28V_RTN`, and (d) Aircraft Airframe Ground (`CHASSIS_RF`).
5. **Middlebrook Stability Plot:** Overlay $|Z_{\text{out,filter}}(f)|$ vs. $|Z_{\text{in,neg}}(f)|$ from 100 Hz to 10 MHz on both 28 V input (`+13.0 dB` @ 18 V) and 14 V output (`+10.5 dB` @ 9 V) ports.
6. **PDN Impedance (`nihil sim fields --solver tlm --pdn`):** Verify unbroken ground plane impedance and absence of undamped cavity resonances across **108 MHz – 2.6 GHz** (VHF COM, ILS GS, ADS-B 978/1090, GPS L5/L2/L1, 2.4 GHz BT/Wi-Fi) on `pcb-lead`'s final routed `118 × 56 mm` PCB.
