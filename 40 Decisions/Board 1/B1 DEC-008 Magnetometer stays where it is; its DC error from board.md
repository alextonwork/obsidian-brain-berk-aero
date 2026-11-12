---
aliases:
  - "B1 DEC-008"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-008 Magnetometer stays where it is; its DC error from board

**Board:** [[Board 1]]  
**Record:** `DEC-008` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Magnetometer]] stays where it is; its DC error from board currents is recorded as a limitation ([[B1 FND-027 DC field at the magnetometer (U5 MMC5983MA) from board\|FND-027]]), not fixed in layout. |
| Why | The board is 74 mm wide and the 5 V band cannot be moved far enough to matter; a re-layout would not remove the plane return field. |
| Sources | [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] sec. 4 p. 22, [[MEMSIC MMC5983MA datasheet\|SRC-032]] |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Status | AI-proposed. bro's call. |
