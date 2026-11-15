---
aliases:
  - "B3B B3B-006"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-006 Measure the servo battery voltage, the servo supply current

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-006` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Measure the servo battery voltage, the servo supply current and each 6 V rail on the MCU ADC |
| Source | [[B3B SRC-318 INA180 current-sense amplifier, gain 50 VV\|SRC-318]] |
| Acceptance_criterion | VBAT_ADC (100k/39k), ISERVO_ADC (INA180A2 on 5 mOhm: 0.25 V/A), VSA_ADC and VSB_ADC (20k/10k) |
| Verification_method | Test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
