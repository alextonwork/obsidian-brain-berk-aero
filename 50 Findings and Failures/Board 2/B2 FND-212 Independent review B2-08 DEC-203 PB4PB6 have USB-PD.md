---
aliases:
  - "B2 FND-212"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-212 Independent review B2-08 DEC-203 PB4PB6 have USB-PD

**Board:** [[Board 2 perception board]]  
**Record:** `FND-212` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Finding | Independent review B2-08 / [[B2 DEC-203 Pi 5 V through TPS22918 (U2) with QOD to VOUT through 100\|DEC-203]]: PB4/PB6 have USB-PD dead-battery [[Pull-up resistor\|pull-downs]] after reset (unused); a supervisor stuck with PA4 low keeps the Pi off |
| Severity | firmware |
| Disposition | enable the [[STM32G071RB\|STM32]] [[Window watchdog\|IWDG]]; leave PB4/PB6 unused or disable UCPD dead-battery |
| Status | OPEN (tracked by review thread) |
