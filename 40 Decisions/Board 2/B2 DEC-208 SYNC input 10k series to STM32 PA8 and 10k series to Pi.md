---
aliases:
  - "B2 DEC-208"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-208 SYNC input 10k series to STM32 PA8 and 10k series to Pi

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-208` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[SYNC link Board 1 to box\|SYNC]] input: 10k series to [[STM32G071RB\|STM32]] PA8 and 10k series to Pi GPIO17, 100k [[Pull-up resistor\|pull-down]] on the STM32 side |
| Why | [[Board 1]] asks for high-Z input, no pull-down stronger than 10k; series 10k limits current into an unpowered chip's protection diodes to < 0.33 mA |
| Sources | [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]], [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] (5.2.3) |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
