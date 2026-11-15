---
aliases:
  - "B3 B3-003"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-003 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (120 ohm

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-003` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Join the [[VTVL avionics system\|VTVL]] CAN-FD bus at 1 Mbit/s as a bus end (120 ohm termination on board) |
| Source | [[B3 SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]]; [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | [[CAN bus\|TJA1051T/3]], 120 ohm split termination, J2 pin-for-pin with [[Board 1]] J_SIG2 |
| Verification_method | Inspection + CAN bench test |
| Status | PROPOSED |
