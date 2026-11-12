---
aliases:
  - "B1 VER-CAN-001"
tags:
  - verification
  - b1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 1]]"
---

# B1 VER-CAN-001 check of CAN-001 CAN mid-bus, no termination

**Board:** [[Board 1]]  
**Record:** `VER-[[B1 CAN-001 CAN-FD at 1 Mbits arbitration on Teensy CAN3; Board 1|CAN-001]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[B1 CAN-001 CAN-FD at 1 Mbits arbitration on Teensy CAN3; Board 1\|CAN-001]] |
| requirement (short) | CAN mid-bus, no termination |
| acceptance criterion | inspection + test |
| design implementation | U10 [[CAN bus\|TJA1051T/3]], J_SIG1/2 |
| verification method | Inspection + test |
| evidence reference | bench CAN on breadboard (2026-11-03, not this board) |
| configuration | - |
| result | partial |
| reviewer | bro |
| status | open |
