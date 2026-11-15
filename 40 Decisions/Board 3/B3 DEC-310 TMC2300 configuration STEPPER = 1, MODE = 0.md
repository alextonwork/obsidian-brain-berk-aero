---
aliases:
  - "B3 DEC-310"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-310 TMC2300 configuration STEPPER = 1, MODE = 0

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-310` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[TMC2300]] configuration: STEPPER = 1, MODE = 0 (UART-controlled step/dir); UART addresses 0..3 strapped on MS1_AD0/MS2_AD1 for motors 1..4; one shared PDN_UART line, MCU TX through 1k and RX direct; VIO = 3.3 V; VCP left open (internal charge pump); sense resistors 1.5 Ω (150 mA RMS full scale at CS = 31) |
| Why | Matches the datasheet mode table. 1.5 Ω is the datasheet's own value for a 150 mA motor and leaves IRUN headroom for the 8 V option, where the chopper must limit the 128 mA motor. Sense power at 0.12 A is 22 mW |
| Sources | [[B3 SRC-301 TMC2300 datasheet (low-voltage stepper driver)\|SRC-301]] sec. 2.2 (mode table, address pins, VCP optional), sec. 4.3 (UART), sense-resistor table (1.5 Ω for 150 mA); [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]] |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
