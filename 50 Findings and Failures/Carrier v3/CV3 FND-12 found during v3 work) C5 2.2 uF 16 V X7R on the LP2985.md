---
aliases:
  - "CV3 FND-12"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985

**Board:** [[Carrier v3]]  
**Record:** `FND-12` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | (found during v3 work) C5 2.2 uF 16 V [[X7R and X5R dielectrics\|X7R]] on the [[LP2985]] output. [[TI LP2985 datasheet\|DS-05]] now in hand: new chip needs >= 1 uF effective (table assumes 50 % derating), ESR 0-1 ohm; legacy chip needs 2.2 uF maintained over temperature. The part number does not say which chip bro has. 2.2 uF X7R at 5 V bias and warm is likely below 2.2 uF, so it only passes for the new chip |
| Source / rule | [[CV3 LR-40 Derating shall be specified for each part type and analysed\|LR-40]]; [[TI LP2985 datasheet\|DS-05]] (SLVS522S 6.3, 7.1.1.1) |
| Requirements | [[CV3 PWR-002 +5VA from VBAT (2S, 8.4 V max) through LP2985-5.0 (optional\|PWR-002]] |
| v3 change | C5 value changed to 4.7 uF 16 V X7R (5 mm disc, same footprint) in sch, pcb, [[BOM]] on 2026-11-10. No copper or Gerber change (value is on F.Fab only). Part number still open (DS-14) |
| Evidence | 03_analysis/derating.md s1 |
| Evidence status | analysis (datasheet) |
| Human acceptance | bro decided 2026-11-10 in chat: fit U1 + 4.7 uF for 5 V excitation |
