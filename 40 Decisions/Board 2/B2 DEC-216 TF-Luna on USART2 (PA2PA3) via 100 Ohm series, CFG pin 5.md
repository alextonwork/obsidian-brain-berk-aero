---
aliases:
  - "B2 DEC-216"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-216 TF-Luna on USART2 (PA2PA3) via 100 Ohm series, CFG pin 5

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-216` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[TF-Luna]] on USART2 (PA2/PA3) via 100 Ohm series, CFG pin 5 left open (UART mode), 5 V through ferrite FB2 + 10 uF |
| Why | Manual: pin 5 open = serial; 150 mA peak on 5 V |
| Sources | [[B2 SRC-201 Benewake TF-Luna Product Manual\|SRC-201]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
