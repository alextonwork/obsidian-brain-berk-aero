---
aliases:
  - "B2B UNK-255"
tags:
  - unknown
  - b2b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B UNK-255 Voltage at the TF02-Pro (needs 5 V minimum)

**Board:** [[Board 2 rev B perception board]]  
**Record:** `UNK-255` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Voltage at the TF02-Pro (needs 5 V minimum) |
| Assumption used | [[Board 1]] 5V_B2 is 4.75-5.25 V; this board drops about 50 mV at 300 mA (trace_check); cable not counted |
| How to close | measure at J5 pin 1 with the [[TF-Luna\|lidar]] running; if under 5.0 V use a shorter or thicker 5 V cable, or fit the TF-Luna (3.7-5.2 V) at J11 |
| Owner | bro |
| Status | OPEN |
