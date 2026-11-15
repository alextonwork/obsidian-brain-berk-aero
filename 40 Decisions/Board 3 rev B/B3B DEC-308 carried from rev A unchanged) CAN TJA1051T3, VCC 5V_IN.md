---
aliases:
  - "B3B DEC-308"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-308 carried from rev A unchanged) CAN TJA1051T3, VCC 5V_IN

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-308` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | (carried from rev A unchanged) CAN: [[CAN bus\|TJA1051T/3]], VCC 5V_IN, VIO 3V3; bus end with split 2 × 60.4 Ω termination + 4.7 nF and NUP2105L |
| Why | [[Board 1]] decision: termination on [[Board 2 perception board\|Boards 2 and 3]] |
| Sources | [[B3B SRC-304 TJA1051 high-speed CAN transceiver; KiCad symbol\|SRC-304]]; [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]]; [[B3B SRC-311 NUP2105L dual-line CAN bus protector; KiCad symbol\|SRC-311]]; [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.5 |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
