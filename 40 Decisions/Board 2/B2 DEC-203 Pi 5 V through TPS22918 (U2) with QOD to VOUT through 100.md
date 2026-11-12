---
aliases:
  - "B2 DEC-203"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-203 Pi 5 V through TPS22918 (U2) with QOD to VOUT through 100

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-203` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Pi 5 V through [[TPS22918]] (U2) with QOD to VOUT through 100 Ohm (see [[B2 DEC-217 U2 QOD connected to VOUT through R 100 Ohm (0603) instead\|DEC-217]]) and CT 2.2 nF (~1.2 ms rise); ON pulled up 100k to 3V3 so the Pi is ON when the [[STM32G071RB\|STM32]] is blank or in reset; STM32 PA4 drives low to power-cycle |
| Why | Supervisor must be able to really drop the Pi rail; fail-on so a bad supervisor firmware never blocks the Pi; [[Soft start\|soft start]] limits inrush ~0.2 A into ~50 uF. GPIO 5 V [[Partial power-down Ioff\|back-powering]] has no Pi-side protection, so the switch + [[TVS diode\|TVS]] D1 are the only protection |
| Sources | [[B2 SRC-205 TPS22918 5.5 V 2 A 52 mOhm load switch datasheet\|SRC-205]], [[B2 SRC-203 Raspberry Pi power supply article (GPIO 5 V has no\|SRC-203]], [[B2 SRC-202 Raspberry Pi Zero 2 W product brief and mechanical drawing\|SRC-202]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
