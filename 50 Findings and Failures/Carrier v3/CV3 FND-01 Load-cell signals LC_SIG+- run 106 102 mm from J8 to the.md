---
aliases:
  - "CV3 FND-01"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the

**Board:** [[Carrier v3]]  
**Record:** `FND-01` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Finding | [[Load cell\|Load-cell]] signals LC_SIG+/- run 106 / 102 mm from J8 to the [[ADS1220\|ADS1220 #1]] socket, across both layers, with 1-2 [[Via\|vias]] each; 24 / 48 mm of that is not over an unbroken [[Solid ground plane\|GND plane]] |
| Source / rule | [[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]], [[CV3 LR-21 Critical tracks should be on one layer, with vias minimised\|LR-21]], [[CV3 LR-23 Use ground planes; route clock signals over unbroken\|LR-23]] |
| Requirements | [[CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+\|THR-002]] |
| v3 change | Move ADS1220 #1 next to J8 so the pair is <= 25 mm, one layer, no vias |
| Evidence | v2_checks.json ([[Geometry checks script\|checks.py]] on v2) |
| Evidence status | analysis (geometry measured) |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
