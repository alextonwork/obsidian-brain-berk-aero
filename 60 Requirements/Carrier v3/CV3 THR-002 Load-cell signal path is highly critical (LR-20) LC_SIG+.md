---
aliases:
  - "CV3 THR-002"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+

**Board:** [[Carrier v3]]  
**Record:** `THR-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Load cell\|Load-cell]] signal path is highly critical ([[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]]): LC_SIG+/- each <= 25 mm, same layer, no [[Via\|vias]], run as a pair over unbroken GND |
| Source | [[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]], [[CV3 LR-21 Critical tracks should be on one layer, with vias minimised\|LR-21]], [[CV3 LR-23 Use ground planes; route clock signals over unbroken\|LR-23]] |
| Acceptance | [[Geometry checks script\|checks.py]] M1: length <= 25 mm, 1 layer, 0 vias; M2: 0 mm not over plane |
| Verification method | Analysis (geometry) |
| Status | BASELINE (2026-11-12, review thread, delegated by bro); limit is the designer proposal, adopted |
