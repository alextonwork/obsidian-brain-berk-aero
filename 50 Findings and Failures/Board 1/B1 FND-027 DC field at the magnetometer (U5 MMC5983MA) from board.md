---
aliases:
  - "B1 FND-027"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-027 DC field at the magnetometer (U5 MMC5983MA) from board

**Board:** [[Board 1]]  
**Record:** `FND-027` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | limitation |
| Audit item | - |
| Finding | DC field at the magnetometer (U5 [[Magnetometer\|MMC5983MA]]) from board currents: the 18 mm wide 5V_SYS band on B.Cu and its plane return pass nearby. Simple strip model: about 1-14 uT per amp, so roughly 20 uT at 1.58 A and up to 40 uT at 3.13 A, comparable to the Earth field (25-65 uT). No layout fix on this board size |
| Source / rule | [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] sec. 4 p. 22 (DC ground currents create static fields that upset magnetometers); [[MEMSIC MMC5983MA datasheet\|SRC-032]] |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Change made | none in layout. Proposed: treat mag heading as low-trust, calibrate in the vehicle at known load currents, or compensate from measured current |
| Evidence | rework analysis (magdc.py), not measured |
| Evidence status | analysis only |
| Human acceptance | limitation accepted (2026-11-12, review thread under bro's delegation); firmware item: mag heading low-trust until calibrated in the vehicle under load |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#DC ground currents upset magnetometers]]

## Related
- [[NASA-HDBK-4001A Electrical grounding architecture]]
