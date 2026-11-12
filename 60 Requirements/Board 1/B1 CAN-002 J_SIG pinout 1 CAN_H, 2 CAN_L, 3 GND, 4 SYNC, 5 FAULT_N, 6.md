---
aliases:
  - "B1 CAN-002"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 CAN-002 J_SIG pinout 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5 FAULT_N, 6

**Board:** [[Board 1]]  
**Record:** `CAN-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | J_SIG pinout: 1 [[CAN bus\|CAN_H]], 2 CAN_L, 3 GND, 4 [[SYNC link Board 1 to box\|SYNC]], 5 FAULT_N, 6 MOTOR_EN, 7-8 spare; FAULT_N 10k [[Pull-up resistor\|pull-up]] on Board 1; MOTOR_EN only on [[Board 3 gimbal board\|Board 3]] port |
| Source | SPEC: J_SIG |
| Acceptance | [[Footprint]] pad-to-net check |
| Verification method | Inspection |
| Status | APPROVED (bro 2026-11-08) |
