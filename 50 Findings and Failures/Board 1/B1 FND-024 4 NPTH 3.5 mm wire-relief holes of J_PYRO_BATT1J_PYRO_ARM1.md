---
aliases:
  - "B1 FND-024"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1

**Board:** [[Board 1]]  
**Record:** `FND-024` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | - |
| Finding | 4 [[NPTH and PTH\|NPTH]] 3.5 mm wire-relief holes of J_PYRO_BATT1/J_PYRO_ARM1 sat at x = 87 mm, 13 mm outside the 74 mm [[Board outline\|board outline]], and were in the NPTH [[Drill file\|drill file]] (fab query or mis-drill risk) |
| Source / rule | geometry check (holes vs Edge.Cuts); [[GSFC-STD-8001 QA requirements for PCBs\|SRC-007]] (fab package content must match the board) |
| Requirements | [[B1 MECH-001 Four M3 mounting holes with 2 mm keepout\|MECH-001]] |
| Change made | [[B1 CHG-008 Off-board holes and sensor no-go areas\|CHG-008]] (r36): holes and their [[Silkscreen\|silk]]/courtyard removed from both [[Footprint\|footprints]]; wire [[Staking\|strain relief]] = RTV + strap as already agreed |
| Evidence | CI run 42859662525 ([[KiCad 7 versus KiCad 10\|KiCad 10.0.8]]): [[DRC]] 0 errors |
| Evidence status | executed: DRC (KiCad 7 + KiCad 10 CI) |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
