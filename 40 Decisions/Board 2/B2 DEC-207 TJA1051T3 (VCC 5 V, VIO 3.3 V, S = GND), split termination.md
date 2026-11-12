---
aliases:
  - "B2 DEC-207"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-207 TJA1051T3 (VCC 5 V, VIO 3.3 V, S = GND), split termination

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-207` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[CAN bus\|TJA1051T/3]] (VCC 5 V, VIO 3.3 V, S = GND), split termination 2x 60.4 Ohm + 4.7 nF (DC 120.8 Ohm), NUP2105L ESD |
| Why | Same transceiver as [[Board 1]]; Board 2 is a bus end per the [[VTVL avionics system\|VTVL]] spec (120 Ohm only on Boards 2 and 3); split termination lowers [[Common-mode voltage\|common-mode]] emission |
| Sources | [[B2 SRC-208 TJA1051 high-speed CAN transceiver\|SRC-208]], [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]], [[B2 SRC-212 NUP2105L dual-line CAN bus protector datasheet\|SRC-212]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
