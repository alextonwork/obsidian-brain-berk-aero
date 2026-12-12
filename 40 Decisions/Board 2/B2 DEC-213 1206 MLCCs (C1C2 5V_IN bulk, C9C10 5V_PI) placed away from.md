---
aliases:
  - "B2 DEC-213"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-213 1206 MLCCs (C1C2 5V_IN bulk, C9C10 5V_PI) placed away from

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-213` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Package types\|1206]] [[MLCC\|MLCCs]] (C1/C2 5V_IN bulk, C9/C10 5V_PI) placed away from the Micro-Fit J1 latch area and the M3/M2.5 standoffs |
| Why | [[Flex crack\|Flex cracking]] originates from connector mating and standoff attachment |
| Sources | [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] (sec. 3) |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
