---
aliases:
  - "LC1 VER-LC1-022"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-022 check of LC1-022 Fire current at low pack (FND-042)

**Board:** [[LC1]]  
**Record:** `VER-LC1-022` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | LC1-022 |
| check | Fire current at low pack ([[LC1 FND-042 MSFC asks for = 1.5 x all-fire at the initiator. With the\|FND-042]]) |
| acceptance | Measure fire current on a 2.0 ohm + lead-length dummy at 6.0, 7.4, 8.4 V; record vs 1.5 x [[All-fire and no-fire current\|all-fire]] of the chosen [[igniter]] |
| implementation | U5, J7, SHUNT_ADC |
| method | Bench test on [[Dummy load\|dummy load]] |
| evidence | - |
| status | PROPOSED |
