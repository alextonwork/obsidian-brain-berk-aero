---
aliases:
  - "B3B B3B-008"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-008 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (unchanged

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-008` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Join the [[VTVL avionics system\|VTVL]] CAN-FD bus at 1 Mbit/s as a bus end (unchanged from rev A B3-003) |
| Source | [[B3B SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]]; [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | [[CAN bus\|TJA1051T/3]], split 120 ohm termination, J2 pin-for-pin with [[Board 1]] J_SIG2 ([[B3B DEC-308 carried from rev A unchanged) CAN TJA1051T3, VCC 5V_IN\|DEC-308]], [[B3B DEC-309 carried from rev A) Board 1 link J2 = JST-GH SM08B-GHS-TB\|DEC-309]]) |
| Verification_method | Inspection + CAN bench test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
