---
aliases:
  - "B1 FND-008"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-008 Load switch IN had no 100 nF

**Board:** [[Board 1]]  
**Record:** `FND-008` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | B2 |
| Finding | [[Load switch]] IN had no 100 nF |
| Source / rule | [[TPS2557]] datasheet |
| Requirements | [[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch\|PWR-004]] |
| Change made | REV-B: C_LSW1/2 |
| Evidence | REWORK doc |
| Evidence status | inspection-supported |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
