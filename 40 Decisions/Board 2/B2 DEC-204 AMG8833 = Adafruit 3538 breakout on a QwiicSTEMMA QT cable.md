---
aliases:
  - "B2 DEC-204"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-204 AMG8833 = Adafruit 3538 breakout on a QwiicSTEMMA QT cable

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-204` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[AMG8833]] = Adafruit 3538 breakout on a Qwiic/STEMMA QT cable (J4 JST-SH 4p, GND/3V3/SDA/SCL), powered from the Pi's own 3V3 (header pin 1) on Pi I2C1 (GPIO2/3) |
| Why | Bare AMG8833 is a reflow-only module; powering from Pi 3V3 means it cycles with the Pi and its 10k [[Pull-up resistor\|pull-ups]] never back-feed an unpowered Pi |
| Sources | [[B2 SRC-204 AMG8833 IR Thermal Camera Breakout product page learn guide\|SRC-204]], [[B2 SRC-202 Raspberry Pi Zero 2 W product brief and mechanical drawing\|SRC-202]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
