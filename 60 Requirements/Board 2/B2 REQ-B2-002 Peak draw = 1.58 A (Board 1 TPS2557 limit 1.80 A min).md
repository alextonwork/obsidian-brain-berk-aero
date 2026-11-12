---
aliases:
  - "B2 REQ-B2-002"
tags:
  - requirement
  - b2
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 perception board]]"
---

# B2 REQ-B2-002 Peak draw = 1.58 A (Board 1 TPS2557 limit 1.80 A min)

**Board:** [[Board 2 perception board]]  
**Record:** `REQ-B2-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Peak draw <= 1.58 A ([[Board 1]] [[TPS2557]] limit 1.80 A min) |
| Source | [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]]; [[B2 SRC-202 Raspberry Pi Zero 2 W product brief and mechanical drawing\|SRC-202]]; [[B2 SRC-201 Benewake TF-Luna Product Manual\|SRC-201]] |
| Verification method | analysis + bench current measurement |
| Status | BASELINED 2026-11-12 (review thread |
