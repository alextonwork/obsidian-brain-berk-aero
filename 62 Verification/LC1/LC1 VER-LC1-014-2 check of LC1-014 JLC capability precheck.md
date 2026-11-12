---
aliases:
  - "LC1 VER-LC1-014-2"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-014-2 check of LC1-014 JLC capability precheck

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC|LC1-014]]-2` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC\|LC1-014]] |
| check | JLC capability precheck |
| acceptance | no hard-limit hits |
| implementation | tools/jlc_precheck |
| method | CI |
| evidence | run #18: silkscreen-only hits, explained in ci_runs.md; [[JLC DFM\|JLCDFM]] web upload still for bro |
| status | PASS (CI, executed) |
