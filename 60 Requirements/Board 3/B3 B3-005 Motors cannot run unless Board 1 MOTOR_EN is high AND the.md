---
aliases:
  - "B3 B3-005"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-005 Motors cannot run unless Board 1 MOTOR_EN is high AND the

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-005` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Motors cannot run unless [[Board 1]] MOTOR_EN is high AND the Board 3 MCU enables them; both default off |
| Source | [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | AND gate, 100k [[Pull-up resistor\|pull-downs]] on both inputs; EN low at reset |
| Verification_method | Inspection + test (pull MOTOR_EN low while stepping) |
| Status | PROPOSED |
