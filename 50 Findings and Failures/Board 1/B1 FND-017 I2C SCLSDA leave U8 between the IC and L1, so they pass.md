---
aliases:
  - "B1 FND-017"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-017 I2C SCLSDA leave U8 between the IC and L1, so they pass

**Board:** [[Board 1]]  
**Record:** `FND-017` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | low |
| Audit item | - |
| Finding | [[I2C]] SCL/SDA leave U8 between the IC and L1, so they pass near SW copper (min gaps after [[B1 CHG-004 Charger PMID loop\|CHG-004]]: F 0.18/0.37 mm, In2 0.33/0.57 mm, B 0.60 mm) |
| Source / rule | [[TI BQ25620 BQ25622 EVM user guide\|SRC-020]] sec. 3 item 8 |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]],[[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| Change made | routed as short as the pin order allows; no B.Cu under the In2 SW [[Copper pour\|pour]] |
| Evidence | CHANGES.md [[B1 CHG-004 Charger PMID loop\|CHG-004]]; rework/scripts/i2csw.py |
| Evidence status | analysis estimate only: ~0.1 pF total, a few mV of coupled spike; not measured |
| Human acceptance | accepted by bro 2026-11-08 (scope SDA during charging at [[Bring-up procedure\|bring-up]]) |
