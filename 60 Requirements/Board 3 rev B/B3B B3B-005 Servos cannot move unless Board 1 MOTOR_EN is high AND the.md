---
aliases:
  - "B3B B3B-005"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-005 Servos cannot move unless Board 1 MOTOR_EN is high AND the

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-005` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Servos cannot move unless [[Board 1]] MOTOR_EN is high AND the [[Board 3 gimbal board\|Board 3]] MCU enables them; both default off |
| Source | [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | AND gate drives the battery switch, both buck EN pins and the PWM buffer OE ([[B3B DEC-303 Servo enable = MOTOR_EN (Board 1, 100k pull-down) AND\|DEC-303]]) |
| Verification_method | Test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
