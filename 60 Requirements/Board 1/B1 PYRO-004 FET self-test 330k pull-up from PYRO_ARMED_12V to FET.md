---
aliases:
  - "B1 PYRO-004"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 PYRO-004 FET self-test 330k pull-up from PYRO_ARMED_12V to FET

**Board:** [[Board 1]]  
**Record:** `PYRO-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | FET self-test: 330k [[Pull-up resistor\|pull-up]] from [[Pyro channel\|PYRO_ARMED_12V]] to FET midpoint plus 330k/100k divider; ADC reads ~1.6 V healthy, ~3.0 V Q_ARM short, 0 V Q_FIRE short |
| Source | SPEC: flag 14 |
| Acceptance | Measured midpoint readings in each state |
| Verification method | Test |
| Status | APPROVED (bro 2026-11-08) |
