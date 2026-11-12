---
aliases:
  - "B1 FND-021"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-021 Surface finish not chosen; JLC default is lead-free HASL

**Board:** [[Board 1]]  
**Record:** `FND-021` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should (decision) |
| Audit item | - |
| Finding | [[Surface finish]] not chosen; JLC default is [[HASL\|lead-free HASL]], which leaves uneven solder domes on fine-pitch [[Package types\|LGA]]/QFN [[Pad size\|pads]] ([[IMU\|BMI088]] LGA, [[Barometer\|BMP581]], MMC5983, [[BQ25622]], [[TPS61088]]) under a stencil; [[ENIG]] is flat but has a [[Black pad\|black-pad]] risk |
| Source / rule | [[Sood Building reliable PCBs lessons learned\|SRC-022]], [[Sood PCB quality metrics that drive reliability\|SRC-023]] |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]],[[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| Change made | proposed: ENIG at order |
| Evidence | - |
| Evidence status | not executed (order setting) |
| Human acceptance | decided by bro 2026-11-08: ENIG |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Sood Building reliable PCBs lessons learned#Black pad in ENIG]]

## Related
- [[Sood Building reliable PCBs lessons learned]]
