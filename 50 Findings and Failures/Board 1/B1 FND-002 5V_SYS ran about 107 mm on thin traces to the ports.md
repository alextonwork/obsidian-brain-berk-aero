---
aliases:
  - "B1 FND-002"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-002 5V_SYS ran about 107 mm on thin traces to the ports

**Board:** [[Board 1]]  
**Record:** `FND-002` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | A2 |
| Finding | 5V_SYS ran ~107 mm on thin traces to the ports |
| Source / rule | engineering judgement ([[IR drop]] calc) |
| Requirements | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | REV-B: 4 pours incl. 6 mm B.Cu band |
| Evidence | same |
| Evidence status | analysis-supported |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
