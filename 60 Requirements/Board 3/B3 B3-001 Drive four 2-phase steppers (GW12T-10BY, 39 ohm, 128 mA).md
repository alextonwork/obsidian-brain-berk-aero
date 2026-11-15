---
aliases:
  - "B3 B3-001"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Drive four 2-phase steppers ([[GW12T-10BY stepper\|GW12T-10BY]], 39 ohm, 128 mA) with step/dir from the MCU and UART configuration only |
| Source | [[B3 SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]]; [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]] |
| Acceptance_criterion | 4x [[TMC2300]] in UART mode, STEP/DIR on independent timers |
| Verification_method | Inspection + bench test |
| Status | PROPOSED |
