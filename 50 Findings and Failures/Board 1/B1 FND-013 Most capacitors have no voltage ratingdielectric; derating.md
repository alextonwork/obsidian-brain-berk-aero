---
aliases:
  - "B1 FND-013"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-013 Most capacitors have no voltage ratingdielectric; derating

**Board:** [[Board 1]]  
**Record:** `FND-013` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | Most capacitors have no voltage rating/dielectric; derating impossible; DC-bias risk on 22u at 5 V |
| Source / rule | [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] 5.3.1 |
| Requirements | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | [[B1 CHG-003 Capacitor voltage ratings\|CHG-003]] (done, r34): ratings on all 58 caps |
| Evidence | DOCS_REVIEW |
| Evidence status | executed: values in schematic + PCB, parity 0 |
| Human acceptance | accepted by bro 2026-11-08 |
