---
aliases:
  - "B2 DEC-206"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-206 8 MHz HSE crystal (X50328MSB2GI, CL 20 pF, 2x 30 pF C0G)

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-206` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | 8 MHz HSE crystal (X50328MSB2GI, CL 20 pF, 2x 30 pF [[C0G dielectric\|C0G]]) for the FDCAN clock |
| Why | HSI16 drifts +/-1 % (0-85 C), too loose for 1 Mbit/s CAN-FD with [[Board 1]]'s crystal-timed [[Teensy 4.1\|Teensy]] |
| Sources | [[B2 SRC-207 STM32G431xB datasheet\|SRC-207]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
