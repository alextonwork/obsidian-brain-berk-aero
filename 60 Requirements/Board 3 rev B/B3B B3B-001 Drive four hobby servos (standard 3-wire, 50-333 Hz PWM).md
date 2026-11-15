---
aliases:
  - "B3B B3B-001"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-001 Drive four hobby servos (standard 3-wire, 50-333 Hz PWM)

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Drive four hobby servos (standard 3-wire, 50-333 Hz PWM) with one hardware timer channel each |
| Source | [[B3B SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]] (bro decision 2026-11-14); [[B3B SRC-302 KiCad 7 symbol MCU_ST_STM32G4STM32G431CBTx with pin\|SRC-302]] |
| Acceptance_criterion | PWM1..4 on TIM1/2/3/4 CH1, buffered to 5 V ([[B3B DEC-318 MCU STM32G431CBT6 pin map (rev B) PWM1..4 on TIM1_CH1 PA8\|DEC-318]], [[B3B DEC-319 Servo signal SN74AHCT125 (U7, VCC 5V_IN) buffers PWM1..4\|DEC-319]]) |
| Verification_method | Inspection + bench test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
