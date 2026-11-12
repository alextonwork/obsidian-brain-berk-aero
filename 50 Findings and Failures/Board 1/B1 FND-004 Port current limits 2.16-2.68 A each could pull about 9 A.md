---
aliases:
  - "B1 FND-004"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A

**Board:** [[Board 1]]  
**Record:** `FND-004` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | A4 |
| Finding | Port current limits 2.16-2.68 A each could pull ~9 A from battery vs 6 A [[BATFET\|BATFET OCP]] |
| Source / rule | [[TI BQ25622 datasheet\|SRC-002]] elec. char.; [[TPS2557]] eq 1 |
| Requirements | [[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch\|PWR-004]] |
| Change made | REV-B: R21 53.6k, R23 68.1k; firmware [[Load shedding\|load-shed]] <3.5 V (open) |
| Evidence | audit/BOARD1_AUDIT_REPORT.md A4 |
| Evidence status | analysis-supported; firmware part OPEN |
| Human acceptance | hardware fix accepted (2026-11-12, review thread under bro's delegation); firmware load-shed stays OPEN as a firmware item |
