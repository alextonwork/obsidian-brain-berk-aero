---
aliases:
  - "B3B FND-B05"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B05 STM32G431 ADC and timer pin functions for the new rev B

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B05` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[STM32G431]] ADC and timer pin functions for the new rev B pins taken from the [[KiCad 7 versus KiCad 10\|KiCad]] symbol (as rev A FND-302); ST DS12589 not read |
| Source | [[B3B SRC-302 KiCad 7 symbol MCU_ST_STM32G4STM32G431CBTx with pin\|SRC-302]] |
| Req_ids | [[B3B B3B-001 Drive four hobby servos (standard 3-wire, 50-333 Hz PWM)\|B3B-001]]; [[B3B B3B-006 Measure the servo battery voltage, the servo supply current\|B3B-006]] |
| Current implementation | [[B3B DEC-318 MCU STM32G431CBT6 pin map (rev B) PWM1..4 on TIM1_CH1 PA8\|DEC-318]] |
| Action to close | Cross-check PA1/PB11/PB12/PB15 ADC channels against DS12589 or CubeMX; firmware [[Bring-up procedure\|bring-up]] proves it |
| Status | OPEN; does not block a gate (2026-11-14, review thread, delegated by bro) |
