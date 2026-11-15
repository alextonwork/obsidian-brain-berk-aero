---
aliases:
  - "B3 DEC-304"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-304 Steppers run from 5 V (VMOT = 5V_IN through a fitted 0 ohm

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-304` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Steppers run from 5 V (VMOT = 5V_IN through a fitted 0 Ω [[Package types\|1206]] jumper R1). A DNP [[MT3608]] boost (U1, L1, D2, R5, R6/R7 124k/10k for 8.0 V, C4, C5) and a DNP 0 Ω jumper R2 (BST_OUT to VMOT) let VMOT move to 8 V if the motors skip steps at 5 V. Never fit R1 and R2 together. ([[Reference designator\|Refs]] corrected 2026-11-12, review finding B3-02; R3 is the 20k VMOT_ADC divider) |
| Why | At 5 V a 39 Ω coil is voltage-limited to about 121 mA (rated 128 mA), so torque is close to rated. The motor maker rates the motor at 5 V. Boost is an option, not the baseline |
| Sources | [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]] (39 Ω ±7 %, 128 mA, 14.3 mH, 5 V rated); [[B3 SRC-309 MT3608 boost; KiCad symbol Regulator_SwitchingMT3608\|SRC-309]] (MT3608 pins, FB 0.6 V); [[TI SLVA773 Five steps to a good boost layout\|SRC-004]] step 3 (boost input cap at IC ground) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
