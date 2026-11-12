---
aliases:
  - "CV3 FND-16"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-16 found on v1 bring-up 2026-11-10) J4, J12, J13 are 3-pin

**Board:** [[Carrier v3]]  
**Record:** `FND-16` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | minor |
| Finding | (found on v1 [[Bring-up procedure\|bring-up]] 2026-11-10) J4, J12, J13 are 3-pin selectors; with no jumper fitted the [[ADS1220]] AVDD/excitation, transducer supply and pressure signal are all open (bro saw load n=0, pressure -10 psi). Not a circuit bug, but nothing on the board said so |
| Source / rule | v1 bench result (thread 2026-11-10) |
| Requirements | [[CV3 PWR-003 AVDD select J4 ADS1220 1 AVDD + REFP + load-cell excitation\|PWR-003]] |
| v3 change | F.SilkS note FIT JUMPERS J4 J12 J13 BEFORE USE added at (160, 142.7); v1 assembly guide warning added. Alternative (default-bridged solder jumpers) offered to bro, not done |
| Evidence | 05_verification/ci_runs.md |
| Evidence status | CI [[DRC]] + [[Continuous integration\|jlc_precheck]] |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro): [[Silkscreen\|silk]] note is enough for a bench board; solder-jumper alternative not taken |
