---
aliases:
  - "B1 PYRO-002"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a

**Board:** [[Board 1]]  
**Record:** `PYRO-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Each channel uses two [[MOSFET\|AO3400A]] in series (arm + fire) with a series current limiter; [[igniter\|e-match]] 1.0 ohm +/- 0.2 ohm |
| Source | SPEC: [[BOM]] Q1-Q4, J_PYRO |
| Acceptance | Fire current into 1 ohm [[Dummy load\|dummy load]] = TBD A (design value 3.78 A, [[B1 DEC-001 The pyro limiter is 2x Bourns CRM2512-JW-4R7ELF in parallel\|DEC-001]]) |
| Verification method | Analysis + test (dummy load only) |
| Status | APPROVED (bro 2026-11-08) |
