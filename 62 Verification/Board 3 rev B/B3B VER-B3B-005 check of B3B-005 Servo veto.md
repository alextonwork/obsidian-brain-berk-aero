---
aliases:
  - "B3B VER-B3B-005"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-005 check of B3B-005 Servo veto

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-005 Servos cannot move unless Board 1 MOTOR_EN is high AND the|B3B-005]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-005 Servos cannot move unless Board 1 MOTOR_EN is high AND the\|B3B-005]] |
| Check | Servo veto |
| Acceptance | Rails off and PWM outputs low within 10 ms of MOTOR_EN low; off with MCU in reset |
| Implementation | scope on VSA and S1_SIG |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
