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
**Record:** `UNK-303` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Gimbal load torque vs motor pull-out torque |
| Current value / assumption | 0.12 kgf.cm pull-out at the motor, 1:42 worm (0.5 kgf.cm holding) |
| Why it matters | Skipped steps; may need the 8 V boost |
| Owner | bro |
| Resolution plan | Bench test with the real vane linkage; fit boost only if needed. 2026-11-14: published jet-vane data ([[B3 SRC-313 Thrust Vectoring of Small-scale Solid Rocket Motors Using\|SRC-313]]) suggests hinge torque about 10x above this motor |
| Status |  see [[B3 FND-308 Actuator torque may be far too low for jet vanes\|FND-308]] |
