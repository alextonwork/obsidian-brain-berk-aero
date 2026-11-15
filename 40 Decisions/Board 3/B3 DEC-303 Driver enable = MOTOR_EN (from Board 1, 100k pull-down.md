---
aliases:
  - "B3 DEC-303"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-303 Driver enable = MOTOR_EN (from Board 1, 100k pull-down

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-303` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Driver enable = MOTOR_EN (from [[Board 1]], 100k [[Pull-up resistor\|pull-down]] here) AND DRV_EN_MCU (100k pull-down), in one [[74LVC1G08]]. The AND output drives all four [[TMC2300]] EN pins and a MOTORS amber LED. The MCU also reads MOTOR_EN back on PB7 |
| Why | Board 1 keeps a hardware veto over the motors (Board 1 handoff: "MOTOR_EN to Board 3, 100 k pull-down there"); a Board 3 reset or crash also disables the drivers. The 74LVC1G08 inputs are [[Partial power-down Ioff\|Ioff]]-rated, so MOTOR_EN driven while Board 3 is unpowered does not back-power it. EN low floats the outputs; the worm gear self-locks, so the vanes hold position |
| Sources | [[B3 SRC-301 TMC2300 datasheet (low-voltage stepper driver)\|SRC-301]] sec. 2.2 (EN pin: outputs floating when low); [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]] (self-locking worm gear); [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
