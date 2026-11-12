---
aliases:
  - "CV3 PRS-001"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 PRS-001 Pressure on Teensy ADC transducer - 7.5k15k - A0 with 10

**Board:** [[Carrier v3]]  
**Record:** `PRS-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Pressure on [[Teensy 4.1\|Teensy]] ADC: transducer -> 7.5k/15k -> A0 with 10 nF; 5 V rail check 15k/7.5k -> A1 with 10 nF |
| Source | [[Carrier KiCad handoff (kicad-carrier-handoff.md)\|SRC-001]] kicad-carrier-handoff.md (2026-10-30) s7, s13 |
| Acceptance | Divider ratios; A0 <= 3.3 V at 5.5 V in |
| Verification method | Analysis + inspection |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
