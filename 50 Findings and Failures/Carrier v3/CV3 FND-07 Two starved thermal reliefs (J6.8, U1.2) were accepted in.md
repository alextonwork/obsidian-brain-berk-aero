---
aliases:
  - "CV3 FND-07"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-07 Two starved thermal reliefs (J6.8, U1.2) were accepted in

**Board:** [[Carrier v3]]  
**Record:** `FND-07` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | Two [[Starved thermal relief\|starved thermal]] reliefs (J6.8, U1.2) were accepted in v2 [[DRC]] |
| Source / rule | [[CV3 LR-11 Thermal relief between component PTH and copper planes\|LR-11]] |
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]] |
| v3 change | Re-placed; DRC starved_thermal = 0 |
| Evidence | drc.rpt (v2) |
| Evidence status | DRC |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
