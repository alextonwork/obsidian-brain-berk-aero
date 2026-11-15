---
aliases:
  - "B1 FND-033"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-033 No status LED on Board 1; only the Teensy pin 13 LED plus

**Board:** [[Board 1]]  
**Record:** `FND-033` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info |
| Audit item | - |
| Finding | No status LED on Board 1; only the [[Teensy 4.1\|Teensy]] pin 13 LED plus the buzzer |
| Source / rule | SRC-033 sec. C1 (state readout by beeps/LED); SRC-034 (pin 13 LED) |
| Requirements | - |
| Change made | no change: buzzer beep codes for arm/continuity state + pin 13 LED are enough on a bench/static board; firmware item |
| Evidence | schematic: no LED [[Reference designator\|refs]] |
| Evidence status | inspection-supported |
| Human acceptance | accepted (2026-11-14, review thread, delegated by bro); firmware item B1-FW-10 |
