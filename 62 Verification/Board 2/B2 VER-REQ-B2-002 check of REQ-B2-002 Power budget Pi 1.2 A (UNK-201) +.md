---
aliases:
  - "B2 VER-REQ-B2-002"
tags:
  - verification
  - b2
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 perception board]]"
---

# B2 VER-REQ-B2-002 check of REQ-B2-002 Power budget Pi 1.2 A (UNK-201) +

**Board:** [[Board 2 perception board]]  
**Record:** `VER-[[B2 REQ-B2-002 Peak draw = 1.58 A (Board 1 TPS2557 limit 1.80 A min)|REQ-B2-002]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2 REQ-B2-002 Peak draw = 1.58 A (Board 1 TPS2557 limit 1.80 A min)\|REQ-B2-002]] |
| Check | [[Power budget]]: Pi 1.2 A ([[B2 UNK-201 Pi Zero 2 W peak current with camera + 4 cores loaded\|UNK-201]]) + [[TF-Luna]] 0.15 A + [[CAN bus\|TJA1051]] 0.07 A + [[STM32G071RB\|STM32]]/LDO 0.05 A + LEDs 0.01 A = 1.48 A |
| Kind | executed (analysis) |
| Result | PASS (margin 0.1 A to 1.58 A design peak; 0.32 A to 1.80 A min limit) |
| Evidence | this row; [[B2 SRC-201 Benewake TF-Luna Product Manual\|SRC-201]]; [[B2 SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]] |
