---
aliases:
  - "CV3 FND-13"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-13 found by KiCad DRC on v3) 7 starved thermal reliefs on

**Board:** [[Carrier v3]]  
**Record:** `FND-13` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | (found by [[KiCad 7 versus KiCad 10\|KiCad]] [[DRC]] on v3) 7 [[Starved thermal relief\|starved thermal]] reliefs on F.Cu GND [[Pad size\|pads]] (J14.3, D3.1, J20.1, D4.1, J1.1, J7.8, C5.2), boxed in by tracks |
| Source / rule | [[CV3 LR-11 Thermal relief between component PTH and copper planes\|LR-11]] |
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]] |
| v3 change | Spoke angle set per pad (D3, D4, J20, J1 at 45 deg, J7 at 0 deg); two 0.5 mm GND stubs on J14.3 and J7.8; C5.2 solid connection. DRC starved_thermal = 0 |
| Evidence | 05_verification/drc_v3.rpt |
| Evidence status | DRC |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
