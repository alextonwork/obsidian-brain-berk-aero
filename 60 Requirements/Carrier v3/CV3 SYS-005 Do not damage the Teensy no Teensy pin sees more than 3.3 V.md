---
aliases:
  - "CV3 SYS-005"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 SYS-005 Do not damage the Teensy no Teensy pin sees more than 3.3 V

**Board:** [[Carrier v3]]  
**Record:** `SYS-005` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Do not damage the [[Teensy 4.1\|Teensy]]: no Teensy pin sees more than 3.3 V (inputs are not 5 V tolerant) |
| Source | [[Carrier KiCad handoff (kicad-carrier-handoff.md)\|SRC-001]] kicad-carrier-handoff.md (2026-10-30) s7 |
| Acceptance | Every net to a Teensy pin is 3.3 V logic or divided to < 3.3 V at 5.5 V in |
| Verification method | Analysis (divider calc) + inspection |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
