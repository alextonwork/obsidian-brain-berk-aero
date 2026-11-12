---
aliases:
  - "B1 SYS-002"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 SYS-002 Pyro control stays on Board 1 and is never reachable over

**Board:** [[Board 1]]  
**Record:** `SYS-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Pyro control stays on Board 1 and is never reachable over CAN |
| Source | SPEC: System block diagram |
| Acceptance | No CAN message path can command a pyro output (firmware + schematic) |
| Verification method | Inspection + firmware review |
| Status | APPROVED (bro 2026-11-08) |
