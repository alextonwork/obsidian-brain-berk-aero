---
aliases:
  - "LC1 VER-LC1-005"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-005 check of LC1-005 Watchdog gating

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch|LC1-005]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch\|LC1-005]] |
| check | Watchdog gating |
| acceptance | stop kick -> both enables low < 100 ms |
| implementation | [[TLV62569\|U11]] |
| method | Bench test |
| evidence | - |
| status | PROPOSED |
