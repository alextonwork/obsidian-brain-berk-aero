---
aliases:
  - "B1 VER-PWR-005"
tags:
  - verification
  - b1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 1]]"
---

# B1 VER-PWR-005 check of PWR-005 3V3 not on Teensy pin

**Board:** [[Board 1]]  
**Record:** `VER-[[B1 PWR-005 3V3 buck feeds sensors, GPS and radio only; Teensy 3.3 V|PWR-005]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[B1 PWR-005 3V3 buck feeds sensors, GPS and radio only; Teensy 3.3 V\|PWR-005]] |
| requirement (short) | 3V3 not on [[Teensy 4.1\|Teensy]] pin |
| acceptance criterion | netlist |
| design implementation | [[TLV62569\|U11]] net 3V3_D |
| verification method | Inspection |
| evidence reference | parity check 0 diffs (pad parity script, 2026-11-07) |
| configuration | Board 1 rev B r35 ([[B1 CHG-001 Teardrops\|CHG-001]]..006) |
| result | pass (netlist inspection by script) |
| reviewer | bro |
| status | analysis-supported |
