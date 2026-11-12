---
aliases:
  - "CV3 FND-06"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-06 All 2.54 mm socketheader pads are 1.7 mm on a 1.0 mm hole

**Board:** [[Carrier v3]]  
**Record:** `FND-06` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | minor |
| Finding | All 2.54 mm socket/header [[Pad size\|pads]] are 1.7 mm on a 1.0 mm hole (+0.7); [[CV3 LR-05 Component hole pad on solder side should be hole + ge 0.8 mm\|LR-05]] asks for +0.8 |
| Source / rule | [[CV3 LR-05 Component hole pad on solder side should be hole + ge 0.8 mm\|LR-05]] |
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]] |
| v3 change | Pads raised to 1.8 mm (gap to the next pad stays 0.74 mm) |
| Evidence | v2_checks.json R3 |
| Evidence status | analysis |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
