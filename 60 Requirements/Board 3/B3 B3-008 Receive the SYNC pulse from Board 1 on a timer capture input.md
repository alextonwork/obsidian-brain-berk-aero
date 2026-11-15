---
aliases:
  - "B3 B3-008"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-008 Receive the SYNC pulse from Board 1 on a timer capture input

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-008` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Receive the [[SYNC link Board 1 to box\|SYNC pulse]] from [[Board 1]] on a timer capture input |
| Source | [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | PB14 TIM15_CH1 through 10k |
| Verification_method | Test |
| Status | PROPOSED |
