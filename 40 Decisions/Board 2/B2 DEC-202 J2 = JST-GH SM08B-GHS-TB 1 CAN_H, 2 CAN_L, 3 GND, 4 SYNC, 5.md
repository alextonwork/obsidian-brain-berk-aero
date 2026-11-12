---
aliases:
  - "B2 DEC-202"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-202 J2 = JST-GH SM08B-GHS-TB 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-202` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | J2 = JST-GH SM08B-GHS-TB: 1 [[CAN bus\|CAN_H]], 2 CAN_L, 3 GND, 4 [[SYNC link Board 1 to box\|SYNC]], 5 FAULT_N, 6-8 NC; mounting [[Pad size\|pads]] to GND |
| Why | Mirrors [[Board 1]] J_SIG1 pinout |
| Sources | [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
