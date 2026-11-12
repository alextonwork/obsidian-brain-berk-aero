---
aliases:
  - "B1 CHG-003"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-003 Capacitor voltage ratings

**Board:** [[Board 1]]  
**Record:** `CHG-003` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Affected:** [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated|PWR-003]], derating ([[B1 UNK-007 Derating limits to apply|UNK-007]]).
- **Source rule:** [[NASA EEE-INST-002 parts selection and derating|SRC-019]] (EEE-INST-002) Section C1, Table 4. For [[MLCC|ceramic capacitors]] the derating factor is **0.60**, applied to DC plus peak ripple, with a maximum ambient of **110 °C**. So the working voltage must be at most 60 % of the rating.
- **Proposed minimum ratings** (all [[X7R and X5R dielectrics|X5R]]/X7R; values and [[Footprint|footprints]] stay the same):

  | Rail | Max working V (assumed) | 0.60 rule needs | Proposed rating | Why above the rule |
  |---|---|---|---|---|
  | 3V3_D / [[Analog and digital supply split\|3V3_A]] | 3.5 | ≥ 5.8 V | 10 V | DC-bias margin |
  | VSYS / LIHV_BAT | 4.6 | ≥ 7.7 V | 10 V | — |
  | REGN, 5V_SYS, boost output | 5.3 | ≥ 8.8 V | 16 V | 22 µF at 5 V loses much of its capacitance on a 10 V part |
  | VBUS (USB-C) | 5.5, plus transients | ≥ 9.2 V | 25 V (C_VBUS1 already) | hot-plug ringing |
  | Pyro 13 V rail | 13.05 (3S HV full) | ≥ 21.8 V | 25 V (C47 already) | — |
- **Not proposed:** note 2/ of Table 4 asks for ≥ 100 V parts in < 10 V circuits, but only for the military styles CCR/CKR/CDR. I propose not applying it to commercial MLCCs. That is a deviation, and it's **bro's call**.
- **Assumptions:** the working voltages above are design values, not measurements. Ripple is assumed under 0.3 V.
- **Approved:** bro, 2026-11-08 ("go with recommendations"), including not applying note 2/.
- **Executed (r34):** every capacitor value now reads `<C> <V> <dielectric>` (for example `22u 16V X5R`). The rule is coded in `generator/cap_rating.py` and the generator applies it. The schematic Value fields were edited in place to keep symbol UUIDs, so the PCB links stay intact. Netlist vs PCB: 0 value differences, 0 net differences.
- **Extra rails beyond the table:** CHG_PMID 25 V (follows VBUS; TI's EVM uses 25 V); REGN, BTST, boost VCC/BOOT/SS/COMP and MAG_CAP 16 V; all pyro sense caps 25 V (they sit on nets that can see the 13 V rail if a part fails).
- **Invalidates:** [[BOM]] only. No re-route.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-STD-8739.10 EEE parts assurance#Derating must be specified and analysed (5.3.1)]]

## Related
- [[NASA-STD-8739.10 EEE parts assurance]]
