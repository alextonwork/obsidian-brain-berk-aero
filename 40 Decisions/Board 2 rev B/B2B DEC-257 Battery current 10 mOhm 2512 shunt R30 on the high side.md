---
aliases:
  - "B2B DEC-257"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-257 Battery current 10 mOhm 2512 shunt R30 on the high side

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-257` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Battery current: 10 mOhm [[Package types\|2512]] shunt R30 on the high side, Kelvin taps, 10 Ohm series resistors, INA180A2 (gain 50) into the [[STM32G071RB\|STM32]] ADC: 0.5 V/A, 6.6 A full scale. Battery and computer-rail voltage by 470k / 82k dividers |
| Why | High side keeps the computer's ground solid. The 10 Ohm resistors are the datasheet limit for input filtering and add about 0.9 % gain error. INA180 [[Common-mode voltage\|common mode]] is rated to 26 V. D7 can reach 29.2 V only at its full 13.7 A pulse; with 100 nF upstream the transient current is small and the clamp stays near 20-22 V ([[B2B FND-252 INA180 common-mode absolute maximum is 26 V; the SMAJ18A\|FND-252]] asks the reviewer to confirm this margin on the bench) |
| Sources | [[B2B SRC-256 INA180 low- and high-side voltage output current-sense\|SRC-256]], [[B2B SRC-257 SMAJ series 400 W TVS diodes\|SRC-257]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
