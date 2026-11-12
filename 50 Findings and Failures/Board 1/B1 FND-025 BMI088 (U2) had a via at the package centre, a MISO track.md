---
aliases:
  - "B1 FND-025"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track

**Board:** [[Board 1]]  
**Record:** `FND-025` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | [[IMU\|BMI088]] (U2) had a via at the package centre, a [[SPI\|MISO]] track and [[Copper pour\|GND pour]] on F.Cu under the body; the datasheet marks this as a wiring no-go area (stress on the MEMS shifts offset) |
| Source / rule | [[Bosch BMI088 datasheet\|SRC-030]] sec. 8.2; [[Bosch handling soldering and mounting instructions\|SRC-031]] sec. 7.4; [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] req 1200394 |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Change made | [[B1 CHG-008 Off-board holes and sensor no-go areas\|CHG-008]] (r36): GYR_CS via and MISO link moved out, GND [[Via\|vias]] moved to the pad row, F.Cu [[Keepout rule area\|keepout]] keep_U2_BMI088 added. Residual: SCK via (35.14,53.70) and MISO via (35.03,55.28) sit at the east body edge, outside the keepout |
| Evidence | rework/scripts/chg008b_sensor_nogo.py; CI run 42859662525 |
| Evidence status | executed: [[DRC]] 0 errors, 0 unconnected |
| Human acceptance | accepted incl. the 2 residual edge vias (2026-11-12, review thread under bro's delegation); check gyro/accel offset at [[Bring-up procedure\|bring-up]] |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No tracks under components on outer layers (req 1200394)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
