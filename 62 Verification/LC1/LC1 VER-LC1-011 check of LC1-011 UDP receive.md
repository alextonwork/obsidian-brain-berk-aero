---
aliases:
  - "LC1 VER-LC1-011"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-011 check of LC1-011 UDP receive

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-011 Live thrust and pressure arrive from the static test box|LC1-011]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-011 Live thrust and pressure arrive from the static test box\|LC1-011]] |
| check | [[LC1 UDP link\|UDP]] receive |
| acceptance | [[CRC32\|CRC]]-checked, NO DATA after 0.5 s |
| implementation | J14 + firmware |
| method | Integration test with box |
| evidence | - |
| status | PROPOSED |
