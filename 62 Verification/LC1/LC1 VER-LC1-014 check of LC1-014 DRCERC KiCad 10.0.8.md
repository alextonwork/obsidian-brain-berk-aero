---
aliases:
  - "LC1 VER-LC1-014"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-014 check of LC1-014 DRCERC KiCad 10.0.8

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC|LC1-014]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC\|LC1-014]] |
| check | [[DRC\|DRC/ERC]] [[KiCad 7 versus KiCad 10\|KiCad 10.0.8]] |
| acceptance | 0 errors |
| implementation | CI [[Continuous integration\|kicad-check.yml]] |
| method | CI |
| evidence | run #18 (f91bf0b, after review fixes): DRC 0 errors / 0 unconnected, ERC 0 errors, parity 0; gate PASS (ci_runs.md) |
| status | PASS (CI, executed) |
