---
aliases:
  - "B1 DEC-007"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-007 No copper, vias or mask on F.Cu under the BMI088 and BMP581

**Board:** [[Board 1]]  
**Record:** `DEC-007` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | No copper, [[Via\|vias]] or [[Solder mask\|mask]] on F.Cu under the [[IMU\|BMI088]] and [[Barometer\|BMP581]] package centres; rule areas keep_U2_BMI088 and keep_U4_BMP581 enforce it. Inner and bottom layers stay in use. |
| Why | [[MEMS package stress\|Package stress]] from copper steps and solder under a MEMS sensor shifts offset. Bosch allows inner/bottom routing. |
| Sources | [[Bosch BMI088 datasheet\|SRC-030]] sec. 8.2, [[Bosch handling soldering and mounting instructions\|SRC-031]] sec. 7.4, [[Bosch BMP581 datasheet\|SRC-021]] sec. 8.2, [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] req 1200394 |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Status | AI-proposed, implemented in [[B1 CHG-008 Off-board holes and sensor no-go areas\|CHG-008]] (r36). Not reviewed. |
