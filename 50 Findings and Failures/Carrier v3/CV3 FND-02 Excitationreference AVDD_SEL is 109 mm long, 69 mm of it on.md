---
aliases:
  - "CV3 FND-02"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-02 Excitationreference AVDD_SEL is 109 mm long, 69 mm of it on

**Board:** [[Carrier v3]]  
**Record:** `FND-02` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Finding | Excitation/reference AVDD_SEL is 109 mm long, 69 mm of it on B.Cu, and runs 0.47 mm from the board edge ([[CV3 LR-01 Track to PCB edge ge 0.7 mm\|LR-01]] needs 0.7) |
| Source / rule | [[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]], [[CV3 LR-01 Track to PCB edge ge 0.7 mm\|LR-01]] |
| Requirements | [[CV3 THR-001 Load cell on ADS1220 1 AIN1AIN2, gain 128, 1000 SPS\|THR-001]], [[CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+\|THR-002]] |
| v3 change | Shortened with the [[ADS1220\|ADS1220 #1]] move; [[Edge clearance\|edge clearance]] enforced |
| Evidence | v2_checks.json R1, M1 |
| Evidence status | analysis |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
