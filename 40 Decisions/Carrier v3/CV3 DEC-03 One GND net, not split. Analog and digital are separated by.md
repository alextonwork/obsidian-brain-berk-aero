---
aliases:
  - "CV3 DEC-03"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-03 One GND net, not split. Analog and digital are separated by

**Board:** [[Carrier v3]]  
**Record:** `DEC-03` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | One GND net, not split. Analog and digital are separated by [[Placement by noise and function\|placement]]: analog parts on the right, [[Teensy 4.1\|Teensy]] and digital on the left, thermocouple modules on the bottom row |
| Why (source) | ECSS 70-12C [[Analog and digital zoning\|analog/digital zoning]] ([[CV3 LR-22 Separate analog and digital zones; digital signals should\|LR-22]]) with SCAA082A "no [[Plane splits\|plane splits]]" |
| Alternatives considered | Split AGND/DGND joined at one point (rejected: the [[ADS1220]] modules each have one GND pin, so a split would carry digital [[Return current path\|return current]] across the gap) |
| Status | PROPOSED |
