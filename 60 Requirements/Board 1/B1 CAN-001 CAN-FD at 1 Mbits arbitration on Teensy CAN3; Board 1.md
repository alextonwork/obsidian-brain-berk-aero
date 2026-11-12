---
aliases:
  - "B1 CAN-001"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 CAN-001 CAN-FD at 1 Mbits arbitration on Teensy CAN3; Board 1

**Board:** [[Board 1]]  
**Record:** `CAN-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | CAN-FD at 1 Mbit/s arbitration on [[Teensy 4.1\|Teensy]] CAN3; Board 1 mid-bus with no stub; no termination on Board 1 |
| Source | SPEC: CAN-FD rules, J_SIG |
| Acceptance | Bus works with [[Board 2 perception board\|Boards 2/3]] terminated; Board 1 has no 120 ohm |
| Verification method | Inspection + test |
| Status | APPROVED (bro 2026-11-08) |
