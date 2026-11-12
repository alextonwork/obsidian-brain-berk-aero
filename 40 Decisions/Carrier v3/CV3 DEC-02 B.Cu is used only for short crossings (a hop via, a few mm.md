---
aliases:
  - "CV3 DEC-02"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-02 B.Cu is used only for short crossings (a hop via, a few mm

**Board:** [[Carrier v3]]  
**Record:** `DEC-02` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | B.Cu is used only for short crossings (a "hop": via, a few mm on B.Cu, via). No B.Cu copper in the two analog [[Copper pour\|zones]]: [[ADS1220\|ADS1220 #1]] + [[Load cell\|load cell]] (x 160-200, y 79-113) and ADS1220 #2 + pressure clamp (x 120-146, y 82-108) |
| Why (source) | Keeps the plane whole under the analog parts ([[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]], [[CV3 LR-23 Use ground planes; route clock signals over unbroken\|LR-23]]). v2 had 1569 mm of B.Cu track, which cut the plane into strips ([[CV3 FND-03 Both layers carry about 1.5 m of track each, so neither GND\|FND-03]]) |
| Alternatives considered | Allow B.Cu anywhere (v2 approach) |
| Status | PROPOSED |
