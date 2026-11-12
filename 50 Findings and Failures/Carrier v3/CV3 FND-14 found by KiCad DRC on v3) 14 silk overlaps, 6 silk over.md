---
aliases:
  - "CV3 FND-14"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-14 found by KiCad DRC on v3) 14 silk overlaps, 6 silk over

**Board:** [[Carrier v3]]  
**Record:** `FND-14` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | minor |
| Finding | (found by [[KiCad 7 versus KiCad 10\|KiCad]] [[DRC]] on v3) 14 [[Silkscreen\|silk]] overlaps, 6 silk over copper, 1 silk past the edge: old v2 labels next to the moved J12/J13, plus new ref text |
| Source / rule | DRC silk rules |
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]] |
| v3 change | Labels and reference text moved; silk warnings = 0 |
| Evidence | 05_verification/drc_v3.rpt |
| Evidence status | DRC |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
