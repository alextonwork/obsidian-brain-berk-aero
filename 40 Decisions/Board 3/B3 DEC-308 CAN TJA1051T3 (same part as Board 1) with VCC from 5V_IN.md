---
aliases:
  - "B3 DEC-308"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-308 CAN TJA1051T3 (same part as Board 1) with VCC from 5V_IN

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-308` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | CAN: [[CAN bus\|TJA1051T/3]] (same part as [[Board 1]]) with VCC from 5V_IN and VIO from 3V3. Board 3 is a bus end, so it carries the [[CAN bus termination\|120 Ω termination]], split as 2 x 60.4 Ω with 4.7 nF to GND, plus an NUP2105L bus ESD diode |
| Why | Board 1 decision: termination only on [[Board 2 perception board\|Boards 2 and 3]]. Split termination keeps the DC value at 120 Ω and adds a [[Common-mode voltage\|common-mode]] filter |
| Sources | [[B3 SRC-304 TJA1051 high-speed CAN transceiver; KiCad symbol\|SRC-304]]; [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]]; [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.5 ([[Differential signal\|differential]] pairs) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
