---
aliases:
  - "B3 B3-006"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-006 Board 3 shall not load shared lines (FAULT_N

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-006` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Board 3 shall not load shared lines (FAULT_N |
| Source |  [[SYNC link Board 1 to box\|SYNC]] |
| Acceptance_criterion |  MOTOR_EN) when it is unpowered |
| Verification_method | [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Status | FAULT_N through a FET, SYNC and MOTOR_EN readback through 10k, [[Partial power-down Ioff\|Ioff]] logic input |
