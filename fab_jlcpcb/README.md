# JLCPCB Turnkey Upload Kits (`ac_*`)

Ready-to-upload, sanitized, **first-click JLCPCB-aligned** manufacturing packages for all 5 boards. Every archive preserves 100% exact copper, mask, silkscreen, and drill geometry from `pcb/*/fab/` with neutral `ac_*` naming, while every `CPL_ac_*.csv` is pre-aligned to JLCPCB's native EasyEDA package origins and Top/Bottom rotation conventions (no manual rotation edits required in JLCPCB's SMT viewer).

| Kit | Description | Gerber ZIP | BOM | JLCPCB-Aligned CPL | Order Note |
|---|---|---|---|---|---|
| **`ac_28v_14v_sc`** | 10A 28V-to-14V Switched-Cap DC/DC Converter (6L 2oz ENIG) | [`ac_28v_14v_sc_gerbers.zip`](ac_28v_14v_sc/ac_28v_14v_sc_gerbers.zip) (`16` files) | [`BOM_ac_28v_14v_sc.csv`](ac_28v_14v_sc/BOM_ac_28v_14v_sc.csv) (`60` rows) | [`CPL_ac_28v_14v_sc.csv`](ac_28v_14v_sc/CPL_ac_28v_14v_sc.csv) (`150` parts, `21` active/pol aligned) | [`FAB_ORDER_NOTE_AC.txt`](ac_28v_14v_sc/FAB_ORDER_NOTE_AC.txt) |
| **`ac_40a_bus`** | 40A 560W 28V-to-14V Main Bus DC/DC Converter (6L All-2oz ENIG) | [`ac_40a_bus_gerbers.zip`](ac_40a_bus/ac_40a_bus_gerbers.zip) (`16` files) | [`BOM_ac_40a_bus.csv`](ac_40a_bus/BOM_ac_40a_bus.csv) (`55` rows) | [`CPL_ac_40a_bus.csv`](ac_40a_bus/CPL_ac_40a_bus.csv) (`234` parts, `25` active/pol aligned) | [`FAB_ORDER_NOTE_AC.txt`](ac_40a_bus/FAB_ORDER_NOTE_AC.txt) |
| **`ac_usb_charger`** | 6-33V Universal USB-C PD 3.0 / QC 3.0 Charger (4L 2oz ENIG) | [`ac_usb_charger_gerbers.zip`](ac_usb_charger/ac_usb_charger_gerbers.zip) (`14` files) | [`BOM_ac_usb_charger.csv`](ac_usb_charger/BOM_ac_usb_charger.csv) (`53` rows) | [`CPL_ac_usb_charger.csv`](ac_usb_charger/CPL_ac_usb_charger.csv) (`84` parts, `9` active/pol aligned) | [`FAB_ORDER_NOTE_AC.txt`](ac_usb_charger/FAB_ORDER_NOTE_AC.txt) |
| **`ac_radio_filter`** | 6-Channel 11-33V Passive RF Line Filter (4L 2oz Lead-Free HASL) | [`ac_radio_filter_gerbers.zip`](ac_radio_filter/ac_radio_filter_gerbers.zip) (`14` files) | [`BOM_ac_radio_filter.csv`](ac_radio_filter/BOM_ac_radio_filter.csv) (`40` rows) | [`CPL_ac_radio_filter.csv`](ac_radio_filter/CPL_ac_radio_filter.csv) (`235` parts, `12` active/pol aligned) | [`FAB_ORDER_NOTE_AC.txt`](ac_radio_filter/FAB_ORDER_NOTE_AC.txt) |
| **`ac_pwm_amp`** | 12-30V 5A Low-EMI Bidirectional PWM Motor Amp (4L 2oz ENIG) | [`ac_pwm_amp_gerbers.zip`](ac_pwm_amp/ac_pwm_amp_gerbers.zip) (`14` files) | [`BOM_ac_pwm_amp.csv`](ac_pwm_amp/BOM_ac_pwm_amp.csv) (`52` rows) | [`CPL_ac_pwm_amp.csv`](ac_pwm_amp/CPL_ac_pwm_amp.csv) (`124` parts, `10` active/pol aligned) | [`FAB_ORDER_NOTE_AC.txt`](ac_pwm_amp/FAB_ORDER_NOTE_AC.txt) |

Regenerate and verify all 5 kits cleanly from source `pcb/*/fab/` outputs with:

```bash
python tools/build_ac_fab_kits.py --strict-silk
```
