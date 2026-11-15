---
aliases:
  - "B3 VER-B3-005"
tags:
  - verification
  - b3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 VER-B3-005 check of B3-005 Motor veto

**Board:** [[Board 3 gimbal board]]  
**Record:** `VER-[[B3 B3-005 Motors cannot run unless Board 1 MOTOR_EN is high AND the|B3-005]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3 B3-005 Motors cannot run unless Board 1 MOTOR_EN is high AND the\|B3-005]] |
| Check | Motor veto |
| Acceptance | Stepping stops within 1 ms of MOTOR_EN low; drivers off with MCU in reset |
| Implementation | scope on DRV_EN |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
