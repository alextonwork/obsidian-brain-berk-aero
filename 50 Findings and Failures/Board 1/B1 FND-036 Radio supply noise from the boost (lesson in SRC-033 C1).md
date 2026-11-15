---
aliases:
  - "B1 FND-036"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-036 Radio supply noise from the boost (lesson in SRC-033 C1)

**Board:** [[Board 1]]  
**Record:** `FND-036` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info |
| Audit item | - |
| Finding | Radio supply noise from the boost (lesson in SRC-033 C1) |
| Source / rule | SRC-033 sec. C1 (radio noise from switchers); [[TI SLVA773 Five steps to a good boost layout\|SRC-004]]; [[TI TPS61088 datasheet\|SRC-003]] |
| Requirements | [[B1 RF-001 Radio slot takes the Adafruit RFM96W breakout (3073) on 0.1\|RF-001]] |
| Change made | no change: [[RFM96W]] breakout is fed from 3V3_D (buck after boost) through its own on-module [[LDO]] ([[B1 FND-030 Three use notes that were not written down (1) do not plug\|FND-030]]), giving two stages of filtering; bench check: watch [[IMU]] noise while radio TX at +20 dBm |
| Evidence | [[B1 FND-030 Three use notes that were not written down (1) do not plug\|FND-030]]; schematic b1_3 |
| Evidence status | analysis-supported; not bench-tested |
| Human acceptance | accepted (2026-11-14, review thread, delegated by bro); TX-noise bench check stays OPEN |
