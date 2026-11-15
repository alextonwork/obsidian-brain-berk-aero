---
aliases:
  - "B3 VER-B3-004"
tags:
  - verification
  - b3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 VER-B3-004 check of B3-004 5V_IN current

**Board:** [[Board 3 gimbal board]]  
**Record:** `VER-[[B3 B3-004 Run from Board 1 J_PWR2 (5V_B3, TPS2557 limit 1.39-1.82 A)|B3-004]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3 B3-004 Run from Board 1 J_PWR2 (5V_B3, TPS2557 limit 1.39-1.82 A)\|B3-004]] |
| Check | 5V_IN current |
| Acceptance | <= 1.19 A peak, all motors stalled |
| Implementation | bench supply with [[Current limiting\|current limit]] 1.5 A |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
