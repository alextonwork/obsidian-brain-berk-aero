---
aliases:
  - "B3 UNK-303"
tags:
  - unknown
  - b3
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 UNK-303 Gimbal load torque vs motor pull-out torque

**Board:** [[Board 3 gimbal board]]  
**Record:** `UNK-303` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/main/board3/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Gimbal load torque vs motor pull-out torque |
| Current value / assumption | 0.12 kgf.cm pull-out at the motor, 1:42 worm (0.5 kgf.cm holding) |
| Why it matters | Skipped steps; may need the 8 V boost |
| Owner | bro |
| Resolution plan | Bench test with the real vane linkage; fit boost only if needed |
| Status | OPEN |
