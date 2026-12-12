---
aliases:
  - "B2B REQ-B2B-007"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-007 Lidar altitude reaches Board 1 over CAN with the computer

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-007` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[TF-Luna\|Lidar]] altitude reaches [[Board 1]] over CAN with the computer off or hung and the perception battery unplugged |
| Source | [[B2B DEC-253 The computer runs from its own 4S LiPo (12.0-16.8 V, 17.4 V\|DEC-253]]; [[B2B DEC-260 Lidar Benewake TF02-Pro (40 m) on the supervisor's USART2\|DEC-260]] |
| Verification method | bench test, pack unplugged |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
