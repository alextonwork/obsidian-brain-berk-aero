---
aliases:
  - "LC1 VER-LC1-003"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-003 check of LC1-003 Count timer floor

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-003 Hardware count timer high side cannot enable earlier than|LC1-003]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-003 Hardware count timer high side cannot enable earlier than\|LC1-003]] |
| check | Count timer floor |
| acceptance | >= 8.3 s |
| implementation | U6 [[Ripple counter timer\|74HC4060]] Rt/Ct/Rs |
| method | Bench test x3 units, cold/hot |
| evidence | - |
| status | PROPOSED |
