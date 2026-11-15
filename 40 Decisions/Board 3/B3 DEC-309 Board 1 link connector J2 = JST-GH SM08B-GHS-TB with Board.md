---
aliases:
  - "B3 DEC-309"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-309 Board 1 link connector J2 = JST-GH SM08B-GHS-TB with Board

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-309` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Board 1]] link connector J2 = JST-GH SM08B-GHS-TB with Board 1 J_SIG2's pin order (1 [[CAN bus\|CAN_H]], 2 CAN_L, 3 GND, 4 [[SYNC link Board 1 to box\|SYNC]], 5 FAULT_N, 6 MOTOR_EN, 7/8 NC). Power J1 = Molex Micro-Fit 43045-0400 with Board 1 J_PWR2's pin order (1,2 = 5V, 3,4 = GND). SYNC enters through 10k, MOTOR_EN readback through 10k, and FAULT_N is pulled low by a 2N7002 (gate 1k + 100k [[Pull-up resistor\|pull-down]]) |
| Why | Pin-for-pin with Board 1, so the harness is straight-through. Series 10k limits current into an unpowered MCU. A FET instead of an MCU open-drain pin means an unpowered Board 3 cannot clamp the shared FAULT_N line |
| Sources | [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] (J_SIG/J_PWR pin maps, FAULT_N 10k pull-up on Board 1, SYNC 100 Ω source); [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] sec. 4 (signal return in the same harness) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
