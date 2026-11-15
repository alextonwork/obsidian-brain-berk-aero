---
aliases:
  - "B3B DEC-319"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-319 Servo signal SN74AHCT125 (U7, VCC 5V_IN) buffers PWM1..4

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-319` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Servo signal: SN74AHCT125 (U7, VCC 5V_IN) buffers PWM1..4 from 3.3 V to 5 V. All four OE pins share SERVO_OE_N (10k [[Pull-up resistor\|pull-up]] to 5V_IN; Q5 2N7002 pulls it low when DRV_EN is high). 100k pull-down on each PWM input and on each servo signal pin, 220 Ω series resistor at each output. Headers J5–J8: 2.54 mm 1×3 vertical, pin 1 GND (board-end side), pin 2 V+ (VSA for J5/J6, VSB for J7/J8), pin 3 signal |
| Why | AHCT inputs are TTL level (VIH 2.0 V), so 3.3 V drives them, and 5 V output meets every servo's input. 3-state outputs + pull-downs keep the servo lines low when disabled or while the MCU boots. 220 Ω limits current into an unpowered servo and damps the cable. Standard servo plug order (−, +, S) |
| Sources | [[B3B SRC-317 SN74AHCT125 quadruple bus buffer, 3-state, TTL-compatible\|SRC-317]] (4.5–5.5 V supply, 8 mA, 3-state, OE active low); [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.3 (series resistor) |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
