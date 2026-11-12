---
aliases:
  - "B1 FND-026"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the

**Board:** [[Board 1]]  
**Record:** `FND-026` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | [[Barometer\|BMP581]] (U4) had a GND track, [[Copper pour\|pour]] and [[Solder mask\|solder mask]] under the body; the datasheet recommends no [[Via\|vias]] or traces and no mask under the sensor |
| Source / rule | [[Bosch BMP581 datasheet\|SRC-021]] sec. 8.2 |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Change made | [[B1 CHG-008 Off-board holes and sensor no-go areas\|CHG-008]] (r36): GND link and pour removed, [[Analog and digital supply split\|3V3_A]] re-routed north, mask opening and F.Cu [[Keepout rule area\|keepout]] keep_U4_BMP581 added |
| Evidence | rework/scripts/chg008b_sensor_nogo.py; CI run 42859662525 |
| Evidence status | executed: [[DRC]] 0 errors, 0 unconnected |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No tracks under components on outer layers (req 1200394)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
