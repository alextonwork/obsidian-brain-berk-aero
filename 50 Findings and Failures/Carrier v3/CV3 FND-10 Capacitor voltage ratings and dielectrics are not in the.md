---
aliases:
  - "CV3 FND-10"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-10 Capacitor voltage ratings and dielectrics are not in the

**Board:** [[Carrier v3]]  
**Record:** `FND-10` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | note |
| Finding | Capacitor voltage ratings and dielectrics are not in the values (e.g. "10nF", "1uF") |
| Source / rule | [[CV3 LR-40 Derating shall be specified for each part type and analysed\|LR-40]] |
| Requirements | [[CV3 PWR-002 +5VA from VBAT (2S, 8.4 V max) through LP2985-5.0 (optional\|PWR-002]] |
| v3 change | Ratings added to every capacitor value |
| Evidence | 03_analysis/derating.md |
| Evidence status | analysis |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
