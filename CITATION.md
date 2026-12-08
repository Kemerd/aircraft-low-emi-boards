# emf_volt: Citations and Verified Sources

Every engineering constant, datasheet limit, regulatory curve, and solver formula used in `emf_volt` traces back to a verified row here (and detailed architectural citations in `docs/architecture/CITATION.md`).

| Id | Reference | DOI / URL | Used for | Verified | Licence |
|---|---|---|---|---|---|
| REF-001 | Analog Devices, "LTC7820 Fixed Ratio High Voltage High Power Switched Capacitor/Charge Pump Controller", Rev. C | https://www.analog.com/media/en/technical-documentation/data-sheets/7820fc.pdf | Primary converter architecture, gate drive, efficiency, and protection timing | unverified 2026-12-08 pending researcher verification pass | vendor datasheet |
| REF-002 | Analog Devices, "DC2543B Demo Manual — LTC7820 48V-to-24V 20A Switched Capacitor Converter" | https://www.analog.com/media/en/technical-documentation/user-guides/DC2543B.pdf | Reference layout, flying capacitor bank, resonant/precharge tuning | unverified 2026-12-08 pending researcher verification pass | vendor datasheet |
| REF-003 | RTCA, "DO-160G: Environmental Conditions and Test Procedures for Airborne Equipment — Section 16 (Power Input) and Section 21 (Emission of Radio Frequency Energy)" | doc: RTCA DO-160G | Aircraft 28V surge envelope and Category M/H conducted & radiated EMI limit curves | unverified 2026-12-08 pending researcher verification pass | industry standard |
| REF-004 | IPC, "IPC-2221B: Generic Standard on Printed Board Design" | doc: IPC IPC-2221B | Conductor width & via barrel current ampacity (CUR-01: k=0.048 outer, k=0.024 inner) | unverified 2026-12-08 standard reference | industry standard |
| REF-005 | CISPR, "CISPR 25 Edition 4/5: Vehicles, boats and internal combustion engines — Radio disturbance characteristics" | doc: IEC CISPR-25 | Class 5 conducted/radiated automotive/avionics 5 uH LISN benchmark | unverified 2026-12-08 pending researcher verification pass | industry standard |
