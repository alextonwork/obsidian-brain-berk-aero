---
aliases:
  - "B1 FND-005"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-005 Pyro limiter 7 mm from baro, 10.6 mm from mag

**Board:** [[Board 1]]  
**Record:** `FND-005` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | A5 |
| Finding | [[Pyro current limiting resistor\|Pyro limiter]] 7 mm from baro, 10.6 mm from mag |
| Source / rule | engineering judgement (heat, B-field) |
| Requirements | [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a\|PYRO-002]],[[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Change made | REV-B: >=28.6 mm; field at mag ~14.5 uT calc |
| Evidence | REWORK doc; rework/scripts/bfield.py |
| Evidence status | analysis-supported (model: straight-line In1 return) |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
