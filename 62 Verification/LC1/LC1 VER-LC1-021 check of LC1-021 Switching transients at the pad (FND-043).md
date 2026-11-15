---
aliases:
  - "LC1 VER-LC1-021"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-021 check of LC1-021 Switching transients at the pad (FND-043)

**Board:** [[LC1]]  
**Record:** `VER-LC1-021` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | LC1-021 |
| check | Switching transients at the pad ([[LC1 FND-043 MSFC no pulses = 1 V for = 50 us on the EED during\|FND-043]]) |
| acceptance | No pulse >= 1 V for >= 50 us across a 1 ohm dummy other than the documented continuity step |
| implementation | [[Dead bus fire path\|fire path]] |
| method | Bench scope test ([[FNIRSI 2C53T scope\|FNIRSI]] 2C53T), power on/off, key, abort, USB, charger |
| evidence | - |
| status | PROPOSED |
