---
aliases:
  - "B2 DEC-201"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-201 J1 = Molex Micro-Fit 3.0 43045-0400 2x2, pins 12 = 5V_IN

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-201` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | J1 = Molex Micro-Fit 3.0 43045-0400 2x2, pins 1/2 = 5V_IN, 3/4 = GND, same footprint/numbering as [[Board 1]] J_PWR1 |
| Why | 1:1 cable from Board 1 J_PWR1 (net 5V_B2, [[TPS2557]] limit 1.80-2.28 A) |
| Sources | [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
