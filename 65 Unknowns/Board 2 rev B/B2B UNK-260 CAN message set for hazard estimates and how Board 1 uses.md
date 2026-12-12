---
aliases:
  - "B2B UNK-260"
tags:
  - unknown
  - b2b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B UNK-260 CAN message set for hazard estimates and how Board 1 uses

**Board:** [[Board 2 rev B perception board]]  
**Record:** `UNK-260` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | CAN message set for hazard estimates and how [[Board 1]] uses them |
| Assumption used | estimates with confidence and timestamp; Board 1 range-checks and may ignore |
| How to close | define ids and limits in the firmware thread; add to Board 1 firmware |
| Owner | firmware (review thread) |
| Status | OPEN |
