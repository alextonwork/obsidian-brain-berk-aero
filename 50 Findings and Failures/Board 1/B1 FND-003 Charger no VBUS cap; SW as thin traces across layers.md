---
aliases:
  - "B1 FND-003"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-003 Charger no VBUS cap; SW as thin traces across layers

**Board:** [[Board 1]]  
**Record:** `FND-003` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | A3 |
| Finding | Charger: no VBUS cap; SW as thin traces across layers |
| Source / rule | [[TI BQ25622 datasheet\|SRC-002]] 11.1 |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| Change made | REV-B: C_VBUS1 2.1 mm from VBUS; SW [[Copper pour\|pour]] |
| Evidence | same |
| Evidence status | analysis-supported |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
