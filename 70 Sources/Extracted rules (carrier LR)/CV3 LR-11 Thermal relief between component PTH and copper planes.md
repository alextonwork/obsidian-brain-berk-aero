---
aliases:
  - "CV3 LR-11"
tags:
  - rule
  - library-rule
  - cv3
type: rule
cssclasses:
  - bk-rule
boards:
  - "[[Carrier v3]]"
---

# CV3 LR-11 Thermal relief between component PTH and copper planes

**Board:** [[Carrier v3]]  
**Record:** `LR-11` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 14.3.3j |
| Rule (as written) | [[Thermal relief]] between component [[NPTH and PTH\|PTH]] and copper planes |
| Applies here | All GND THT [[Pad size\|pads]]. Two v2 pads are starved (J6.8, U1.2) |
| Verification | [[DRC]] `starved_thermal` = 0 |
