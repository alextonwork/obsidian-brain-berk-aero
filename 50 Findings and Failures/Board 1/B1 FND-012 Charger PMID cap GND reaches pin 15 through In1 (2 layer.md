---
aliases:
  - "B1 FND-012"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-012 Charger PMID cap GND reaches pin 15 through In1 (2 layer

**Board:** [[Board 1]]  
**Record:** `FND-012` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | - |
| Finding | Charger [[PMID capacitor loop\|PMID]] cap GND reaches pin 15 through In1 (2 layer changes) instead of on the IC layer; SW blocks the top-layer path |
| Source / rule | [[TI BQ25622 datasheet\|SRC-002]] 11.1 step 1 and 5, Fig 11-2/11-3; [[Bhargava 2011 Buck converter EMI reduction by layout\|SRC-005]] (supporting) |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]],[[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | [[B1 CHG-004 Charger PMID loop\|CHG-004]] (done, r33): PMID caps join pin 15 on F.Cu, SW on In2 |
| Evidence | 06_releases/CHANGES.md [[B1 CHG-004 Charger PMID loop\|CHG-004]]; rework/images/CHG004_charger_*.png |
| Evidence status | [[DRC]] + parity + geometry executed; no bench data |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
