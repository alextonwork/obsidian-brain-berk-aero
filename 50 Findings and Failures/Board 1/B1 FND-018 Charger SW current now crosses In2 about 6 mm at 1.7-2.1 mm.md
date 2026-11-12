---
aliases:
  - "B1 FND-018"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm

**Board:** [[Board 1]]  
**Record:** `FND-018` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | Charger SW current now crosses In2: ~6 mm at 1.7-2.1 mm wide; at 0.5 oz inner about 3.5 mOhm (~30 mW at 3 A); long-trace [[Trace current capacity\|IPC-2221]] charts would predict a large rise at 3 A, a short stub with [[Via\|vias]] at each end will run much cooler |
| Source / rule | engineering calc; IPC-2221 (not in library) |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]],[[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | none yet |
| Evidence | CHANGES.md [[B1 CHG-004 Charger PMID loop\|CHG-004]] |
| Evidence status | analysis estimate only; [[B1 UNK-011 Inner copper weight at the fab\|UNK-011]] |
| Human acceptance | resolved by decision: 1 oz inner at order (bro 2026-11-08); bench thermal check at [[Bring-up procedure\|bring-up]] |
