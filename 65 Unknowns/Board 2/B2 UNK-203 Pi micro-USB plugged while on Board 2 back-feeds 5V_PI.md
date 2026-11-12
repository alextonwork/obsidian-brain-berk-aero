---
aliases:
  - "B2 UNK-203"
tags:
  - unknown
  - b2
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 perception board]]"
---

# B2 UNK-203 Pi micro-USB plugged while on Board 2 back-feeds 5V_PI

**Board:** [[Board 2 perception board]]  
**Record:** `UNK-203` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Pi micro-USB plugged while on Board 2 back-feeds 5V_PI ([[TPS22918]] has no reverse blocking) |
| Assumption used | never power the Pi from its own USB while it sits on Board 2 |
| How to close | test-day rule |
| Owner | bro |
| Status | OPEN |
