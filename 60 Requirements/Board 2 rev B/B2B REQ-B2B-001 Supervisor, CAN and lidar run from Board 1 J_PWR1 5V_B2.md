---
aliases:
  - "B2B REQ-B2B-001"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-001 Supervisor, CAN and lidar run from Board 1 J_PWR1 5V_B2

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Supervisor, CAN and [[TF-Luna\|lidar]] run from [[Board 1]] J_PWR1 5V_B2 (4.75-5.25 V) through a 1:1 Micro-Fit 2x2 cable; peak draw <= 0.5 A |
| Source | [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]]; [[B2B SRC-259 TF02-Pro LiDAR product manual\|SRC-259]]; [[B2B DEC-253 The computer runs from its own 4S LiPo (12.0-16.8 V, 17.4 V\|DEC-253]] |
| Verification method | analysis + bench current measurement |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
