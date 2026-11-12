---
aliases:
  - "B1 FND-028"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-028 BQ25622 BAT pin leaves through a 0.2 mm x 1.3 mm neck that

**Board:** [[Board 1]]  
**Record:** `FND-028` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | low |
| Audit item | - |
| Finding | [[BQ25622]] BAT pin leaves through a 0.2 mm x 1.3 mm neck that can carry up to about 5 A in boost mode; estimated 3.5 mOhm and about 5 C local rise (short neck, heat-sunk both ends) |
| Source / rule | [[TI BQ25622 datasheet\|SRC-002]] (pin current, layout guidance); own estimate |
| Requirements | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | none: pin pitch 0.4 mm does not allow a wider exit. Bench: thermal check at 3 A |
| Evidence | analysis only |
| Evidence status | analysis only |
| Human acceptance | accepted (2026-11-12, review thread under bro's delegation); bench thermal check at 3 A stays on the [[Bring-up procedure\|bring-up]] list |
