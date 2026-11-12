---
aliases:
  - "LC1 VER-LC1-020"
tags:
  - verification
  - lc1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[LC1]]"
---

# LC1 VER-LC1-020 check of LC1-020 Netlist parity

**Board:** [[LC1]]  
**Record:** `VER-[[LC1 LC1-020 Generated KiCad files reproduce the netlist in|LC1-020]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[LC1 LC1-020 Generated KiCad files reproduce the netlist in\|LC1-020]] |
| check | Netlist parity |
| acceptance | [[Board generator pipeline\|check_net.py]] 0 mismatches |
| implementation | lc1/gen/check_net.py |
| method | Script |
| evidence | run 2026-11-12: 0 mismatches |
| status | EXECUTED |
