---
aliases:
  - "B2B VER-REQ-B2B-007"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-007 check of REQ-B2B-007 Netlist check lidar, MCU and CAN are

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-007 Lidar altitude reaches Board 1 over CAN with the computer|REQ-B2B-007]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-007 Lidar altitude reaches Board 1 over CAN with the computer\|REQ-B2B-007]] |
| Check | Netlist check: [[TF-Luna\|lidar]], MCU and CAN are powered only from 5V_IN / 3V3; no part on those rails connects to a battery net except through dividers and U5 |
| Kind | executed (inspection) |
| Result | PASS |
| Evidence | [[Board generator pipeline\|design.py]] blocks power, mcu, can, lidar |
