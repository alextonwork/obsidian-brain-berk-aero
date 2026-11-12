---
aliases:
  - "B1 FND-006"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-006 Pyro limiter had no real part; single 2.2R parts

**Board:** [[Board 1]]  
**Record:** `FND-006` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | A6 |
| Finding | [[Pyro current limiting resistor\|Pyro limiter]] had no real part; single 2.2R parts fail/marginal at 34 W 50 ms |
| Source / rule | [[Bourns CRM2512 datasheet\|SRC-018]] pulse curves |
| Requirements | [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a\|PYRO-002]],[[B1 PYRO-003 Pyro fire pulse 50 ms\|PYRO-003]] |
| Change made | [[B1 DEC-001 The pyro limiter is 2x Bourns CRM2512-JW-4R7ELF in parallel\|DEC-001]]: 2x CRM2512-JW-4R7ELF parallel |
| Evidence | audit A6 |
| Evidence status | analysis-supported (chart read by eye) |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
