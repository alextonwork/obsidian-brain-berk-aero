---
aliases:
  - "CV3 TMP-002"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 TMP-002 Carrier heat sources do not bias the cold-junction sensors

**Board:** [[Carrier v3]]  
**Record:** `TMP-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Carrier heat sources do not bias the cold-junction sensors: each TC socket >= 30 mm from U1, D1 and the [[Teensy 4.1\|Teensy]] body |
| Source | [[CV3 LR-30 Place the sensor away from the main heat-generating parts\|LR-30]]; [[CV3 DEC-06 Thermocouple measurand is the hot junction. The carrier's\|DEC-06]] |
| Acceptance | Distance table ([[Placement by noise and function\|placement]]); bench: 4 CJ temps within 0.5 C of each other after 30 min powered |
| Verification method | Analysis + test |
| Status | BASELINE (2026-11-12, review thread, delegated by bro); limit is the designer proposal, adopted |
