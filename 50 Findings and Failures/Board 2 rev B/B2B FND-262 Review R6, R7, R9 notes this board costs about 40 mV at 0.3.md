---
aliases:
  - "B2B FND-262"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-262 Review R6, R7, R9 notes this board costs about 40 mV at 0.3

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-262` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Finding | Review R6, R7, R9 notes: this board costs about 40 mV at 0.3 A on the [[TF-Luna\|lidar]] supply; the current-sense taps read about 2 % high; PB6 resets with the USB-PD [[Pull-up resistor\|pull-down]] active |
| Severity | info |
| Disposition | R6: measure at J5 ([[B2B UNK-255 Voltage at the TF02-Pro (needs 5 V minimum)\|UNK-255]]), fallback TF-Luna at J11. R7 and R9: firmware items B2B-FW-07 and B2B-FW-01 |
| Status | OPEN: bench and firmware items |
