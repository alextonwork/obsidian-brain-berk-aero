---
aliases:
  - "B1 FND-030"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-030 Three use notes that were not written down (1) do not plug

**Board:** [[Board 1]]  
**Record:** `FND-030` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info ([[Bring-up procedure\|bring-up]]) |
| Audit item | - |
| Finding | Three use notes that were not written down: (1) do not plug [[Teensy 4.1\|Teensy]] USB while 5V_SYS is powered unless the [[Teensy VIN VUSB pad\|VUSB-VIN pad]] is cut; (2) [[Magnetometer\|MMC5983MA]] pin 1 is the black dot, place it on pad 1; (3) the [[RFM96W]] breakout VIN is fed from 3V3_D through its own [[LDO]] (works in [[Dropout voltage\|dropout]], check 3.3 V at the module) |
| Source / rule | PJRC Teensy 4.1 power notes; [[MEMSIC MMC5983MA datasheet\|SRC-032]]; Adafruit 3073 guide |
| Requirements | [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Change made | added to README bring-up notes (r36) |
| Evidence | README.md |
| Evidence status | not executed (process) |
| Human acceptance | accepted (2026-11-12, review thread under bro's delegation) |
