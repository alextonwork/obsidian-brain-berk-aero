---
aliases:
  - "B2 DEC-209"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-209 FAULT_N driven by a 2N7002 (gate 100 Ohm from PB0, 100k

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-209` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | FAULT_N driven by a 2N7002 (gate 100 Ohm from PB0, 100k [[Pull-up resistor\|pull-down]]); Pi<->[[STM32G071RB\|STM32]] lines get 1k series each |
| Why | An unpowered open-drain MCU pin would clamp [[Board 1]]'s FAULT_N pull-up through its ESD diode; NASA-HDBK-4001A 5.2.3 warns about unpowered driver paths |
| Sources | [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] (5.2.3), [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
