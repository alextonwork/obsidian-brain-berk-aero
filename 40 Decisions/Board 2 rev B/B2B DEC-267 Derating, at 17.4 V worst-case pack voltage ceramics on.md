---
aliases:
  - "B2B DEC-267"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-267 Derating, at 17.4 V worst-case pack voltage ceramics on

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-267` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Derating]], at 17.4 V worst-case pack voltage: ceramics on battery nets 50 V (35 %), gate capacitor 25 V at 12 V (48 %), AO4407A 58 % of VDS and 48 % of VGS, 2N7002 29 %, fuse 42 % at 25 W on 4S, shunt 12 % of 2 W at 5 A, bleeder 30 % of 0.1 W. 5 V and 3.3 V parts as rev A |
| Why | A derating rule has to be stated. All lines are inside the EEE-INST-002 factors (ceramic 0.60, transistor 0.75 voltage and 0.60 gate, resistor 0.60, fuse 0.50). On a 3S pack the fuse would run at 56 %, over the NASA figure and inside normal commercial practice |
| Sources | [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] (5.3.1), [[B2B SRC-019 Instructions for EEE Parts Selection, Screening\|SRC-019]], [[B2B SRC-255 AO4407A 30 V P-channel MOSFET\|SRC-255]], [[B2B SRC-258 NANO2 very fast-acting SMD fuse 451453 series data sheet\|SRC-258]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
