---
aliases:
  - "B2 DEC-205"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-205 FDCAN1 on PA11 (RX) PA12 (TX), not PB8PB9; PB8-BOOT0 held

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-205` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | FDCAN1 on PA11 (RX) / PA12 (TX), not PB8/PB9; PB8-BOOT0 held low by 10k |
| Why | PB8 is BOOT0: a recessive (high) RXD at reset would boot the ROM loader. The WeAct bench boards use PB8/PB9, so bench firmware pin config must change |
| Sources | [[B2 SRC-207 STM32G431xB datasheet\|SRC-207]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
