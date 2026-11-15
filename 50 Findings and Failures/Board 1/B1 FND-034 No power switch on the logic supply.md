---
aliases:
  - "B1 FND-034"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-034 No power switch on the logic supply

**Board:** [[Board 1]]  
**Record:** `FND-034` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info |
| Audit item | - |
| Finding | No power switch on the logic supply |
| Source / rule | SRC-033 sec. C1 (power switch); [[TI BQ25622 datasheet\|SRC-002]] (ship mode, QON) |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| Change made | no change: power off = unplug BT2.0 battery, or [[BQ25622]] ship mode over [[I2C]] with wake on TP CHG_QON_N; pyro side already has its own battery + [[Arming plug\|arm plug]] J_PYRO_ARM1 |
| Evidence | b1_1_power.kicad_sch (CHG_QON_N [[Test points\|test point]]) |
| Evidence status | inspection-supported |
| Human acceptance | accepted (2026-11-14, review thread, delegated by bro) |
