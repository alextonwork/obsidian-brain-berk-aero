---
aliases:
  - "B1 FND-019"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7

**Board:** [[Board 1]]  
**Record:** `FND-019` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | - |
| Finding | [[KiCad 7 versus KiCad 10\|KiCad 10]] [[DRC]] (bro, 2026-11-08) found 5 errors KiCad 7 missed: R8/TP7 [[Courtyard\|courtyards]] touch; 4 [[Starved thermal relief\|starved thermal]] reliefs on [[TPS2557\|U12]]/U13 exposed-pad [[Via\|vias]] |
| Source / rule | KiCad 10 DRC report (bro upload) |
| Requirements | [[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch\|PWR-004]] |
| Change made | [[B1 CHG-005 KiCad 10 DRC fixes\|CHG-005]] (done, r34) |
| Evidence | vtvl_board1/drc_report_kicad10_r35.rpt (bro, KiCad 10) |
| Evidence status | executed: KiCad 10 DRC on r35 by bro 2026-11-08: 0 errors, 0 unconnected, 0 footprint errors; 163 warnings (150 lib_footprint_mismatch, 12 [[Silkscreen\|silk]] at edge, 1 silk overlap inside [[Teensy 4.1\|Teensy]] footprint) |
| Human acceptance | CLOSED (executed by bro) |
