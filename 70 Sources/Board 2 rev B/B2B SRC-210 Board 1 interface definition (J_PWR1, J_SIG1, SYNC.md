---
aliases:
  - "B2B SRC-210"
tags:
  - source
  - b2b
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC

**Board:** [[Board 2 rev B perception board]]  
**Record:** `SRC-210` in [01_references/source_register.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/01_references/source_register.csv)

| Field | Value |
|---|---|
| Identifier | board1/generator/board1.py + board1/README.md |
| Title | [[Board 1]] interface definition (J_PWR1, J_SIG1, [[SYNC link Board 1 to box\|SYNC]], FAULT_N, termination) |
| Organization | project (avionics-board repo) |
| Revision / date | main @ aa64336 |
| Location | board1/generator/board1.py sheets B1-1, B1-5; board1/README.md SYNC section |
| Kind | project record |
| Applicability | Primary interface source for J1/J2, unchanged from rev A ([[B2B DEC-263 Bus to the flight computer the same CAN-FD link, connector\|DEC-263]], [[B2B DEC-268 Carried over from rev A without change J1 and J2 pinouts\|DEC-268]]); 5V_B2 port limit 1.80 A min |
