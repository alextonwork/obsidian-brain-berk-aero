---
aliases:
  - "B1 SENS-001"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581

**Board:** [[Board 1]]  
**Record:** `SENS-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Sensors: [[IMU\|BMI088]] IMU, ADXL375 high-g accel ([[SPI]]), [[Barometer\|BMP581]] baro, [[Magnetometer\|MMC5983MA]] mag at [[I2C]] 0x30 |
| Source | SPEC: [[BOM]] U2-U5, conflict 4 |
| Acceptance | Schematic inspection; parts answer on their buses |
| Verification method | Inspection + test |
| Status | APPROVED (bro 2026-11-08) |
