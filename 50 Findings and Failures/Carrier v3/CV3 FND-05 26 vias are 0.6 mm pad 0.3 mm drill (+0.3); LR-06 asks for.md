---
aliases:
  - "CV3 FND-05"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-05 26 vias are 0.6 mm pad 0.3 mm drill (+0.3); LR-06 asks for

**Board:** [[Carrier v3]]  
**Record:** `FND-05` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | 26 [[Via\|vias]] are 0.6 mm pad / 0.3 mm drill (+0.3); [[CV3 LR-06 Via pad should be hole + ge 0.6 mm\|LR-06]] asks for +0.6 |
| Source / rule | [[CV3 LR-06 Via pad should be hole + ge 0.6 mm\|LR-06]] |
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]] |
| v3 change | All v3 vias 0.9 / 0.3 |
| Evidence | v2_checks.json R2 |
| Evidence status | analysis |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
