---
aliases:
  - "B2B VER-REQ-B2B-001"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-001 check of REQ-B2B-001 J1 pin map vs Board 1 J_PWR1; 5 V

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-001 Supervisor, CAN and lidar run from Board 1 J_PWR1 5V_B2|REQ-B2B-001]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-001 Supervisor, CAN and lidar run from Board 1 J_PWR1 5V_B2\|REQ-B2B-001]] |
| Check | J1 pin map vs [[Board 1]] J_PWR1; 5 V budget: TF02-Pro 0.30 A peak + [[CAN bus\|TJA1051]] 0.07 A + MCU/LDO 0.05 A + LEDs 0.01 A = 0.43 A |
| Kind | executed (analysis) |
| Result | PASS on paper (limit 0.5 A; Board 1 port limit 1.80 A min) |
| Evidence | [[Board generator pipeline\|design.py]] J1; [[B2B SRC-259 TF02-Pro LiDAR product manual\|SRC-259]]; [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]]; [[B2B SRC-250 Board 2 rev A design decisions DEC-201..223, findings, CI\|SRC-250]] |
