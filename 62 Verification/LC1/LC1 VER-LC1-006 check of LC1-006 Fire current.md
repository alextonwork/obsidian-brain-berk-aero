---
aliases:
  - "LC1 VER-LC1-006"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-006 check of LC1-006 Fire current

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A|LC1-006]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| check | Fire current |
| acceptance | >= 2.0 A into 2.6 ohm at 6.8 V; limit 4.5-5.2 A into short |
| implementation | U5, Q4/Q5 |
| method | Dummy-load test |
| evidence | - |
| status | PROPOSED |
