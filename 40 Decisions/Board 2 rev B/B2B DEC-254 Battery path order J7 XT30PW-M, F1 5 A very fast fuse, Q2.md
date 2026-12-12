---
aliases:
  - "B2B DEC-254"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-254 Battery path order J7 XT30PW-M, F1 5 A very fast fuse, Q2

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-254` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Battery path order: J7 XT30PW-M, F1 5 A very fast fuse, Q2 AO4407A reverse-polarity P-FET, R30 10 mOhm shunt, Q3 AO4407A high-side switch, J8 XT30PW-F. [[Arming plug\|XT30]] pad 1 (square) is minus, pad 2 is plus, the same as [[Board 3 rev B servo board\|Board 3 rev B]] J4. Male shrouded pins on the battery side, female on the computer side |
| Why | [[Fuse]] first so every fault downstream is covered. A reversed pack turns Q2 off (gate at source), 16.8 V across a 30 V part. 25 W at 12.0 V is 2.1 A, 42 % of the fuse. Different genders stop the live output being mistaken for the battery input. The fuse interrupts 300 A at 32 VDC; see [[B2B FND-253 F1 interrupts 300 A at 32 VDC. The short-circuit current of\|FND-253]] for the pack short-circuit current |
| Sources | [[B2B SRC-255 AO4407A 30 V P-channel MOSFET\|SRC-255]], [[B2B SRC-258 NANO2 very fast-acting SMD fuse 451453 series data sheet\|SRC-258]], [[B2B SRC-260 XT30PW-M XT30PW-F right-angle PCB connector\|SRC-260]], [[B2B SRC-019 Instructions for EEE Parts Selection, Screening\|SRC-019]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
