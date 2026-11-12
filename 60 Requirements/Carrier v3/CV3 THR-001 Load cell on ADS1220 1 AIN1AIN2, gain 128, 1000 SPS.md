---
aliases:
  - "CV3 THR-001"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 THR-001 Load cell on ADS1220 1 AIN1AIN2, gain 128, 1000 SPS

**Board:** [[Carrier v3]]  
**Record:** `THR-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Load cell]] on [[ADS1220\|ADS1220 #1]] AIN1/AIN2, [[Programmable gain amplifier\|gain 128]], 1000 SPS, [[Ratiometric measurement\|ratiometric]]: REFP0 = excitation (AVDD_SEL), REFN0 = GND |
| Source | [[Carrier KiCad handoff (kicad-carrier-handoff.md)\|SRC-001]] kicad-carrier-handoff.md (2026-10-30) s5 |
| Acceptance | Pin map check; bench reading at zero load in the 1.65 V +/- 0.1 V [[Common-mode voltage\|common-mode]] window |
| Verification method | Inspection + test |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
