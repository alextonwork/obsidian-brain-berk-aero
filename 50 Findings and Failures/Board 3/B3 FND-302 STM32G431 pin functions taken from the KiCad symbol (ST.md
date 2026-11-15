---
aliases:
  - "B3 FND-302"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-302 STM32G431 pin functions taken from the KiCad symbol (ST

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-302` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[STM32G431]] pin functions taken from the [[KiCad 7 versus KiCad 10\|KiCad]] symbol (ST CubeMX-derived); ST datasheet DS12589 not read |
| Source | [[B3 SRC-302 KiCad 7 symbol MCU_ST_STM32G4STM32G431CBTx with pin\|SRC-302]] |
| Req_ids | [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)\|B3-001]]; [[B3 B3-003 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (120 ohm\|B3-003]] |
| Current implementation | Pin map [[B3 DEC-302 MCU STM32G431CBT6 (LQFP-48, same die as the WeAct G431\|DEC-302]] |
| Action to close | Cross-check TIM1/2/3/4 CH1 pins and FDCAN1 PA11/PA12 against DS12589 Table 13 (or CubeMX) before ordering; firmware [[Bring-up procedure\|bring-up]] proves it |
| Status | OPEN |
