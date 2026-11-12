---
aliases:
  - "CV3 DEC-11"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-11 Zone fill thermal relief on through-hole pads only, solid

**Board:** [[Carrier v3]]  
**Record:** `DEC-11` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Copper pour\|Zone fill]]: [[Thermal relief\|thermal relief]] on through-hole [[Pad size\|pads]] only, solid connection on SMD pads. Two separate GND zones (F.Cu and B.Cu) with the [[Board outline\|board outline]] as boundary |
| Why (source) | [[CV3 LR-09 No tented vias (space)\|LR-09]] (thermal relief on [[NPTH and PTH\|PTH]] for [[Hand soldering\|hand soldering]]). v2 had 2 [[Starved thermal relief\|starved thermals]] ([[CV3 FND-07 Two starved thermal reliefs (J6.8, U1.2) were accepted in\|FND-07]]) |
| Alternatives considered | [[Thermal relief everywhere]] (v2) |
| Status | PROPOSED |
