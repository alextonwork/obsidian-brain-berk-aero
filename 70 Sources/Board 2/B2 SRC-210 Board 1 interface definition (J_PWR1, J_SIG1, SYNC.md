---
aliases:
  - "B2 SRC-210"
tags:
  - source
  - b2
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 2 perception board]]"
---

# B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC

**Board:** [[Board 2 perception board]]  
**Record:** `SRC-210` in [01_references/source_register.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/01_references/source_register.csv)

| Field | Value |
|---|---|
| Identifier | board1/generator/board1.py + board1/README.md |
| Title | [[Board 1]] interface definition (J_PWR1, J_SIG1, [[SYNC link Board 1 to box\|SYNC]], FAULT_N, termination) |
| Organization | project (avionics-board repo) |
| Revision / date | main @ aa64336 |
| Location | board1/generator/board1.py sheets B1-1, B1-5; board1/README.md SYNC section |
| Kind | project record |
| Applicability | Primary interface source for J1/J2 ([[B2 DEC-201 J1 = Molex Micro-Fit 3.0 43045-0400 2x2, pins 12 = 5V_IN\|DEC-201]], [[B2 DEC-202 J2 = JST-GH SM08B-GHS-TB 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5\|DEC-202]], [[B2 DEC-207 TJA1051T3 (VCC 5 V, VIO 3.3 V, S = GND), split termination\|DEC-207]], [[B2 DEC-208 SYNC input 10k series to STM32 PA8 and 10k series to Pi\|DEC-208]]) |
