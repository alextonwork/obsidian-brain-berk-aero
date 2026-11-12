---
aliases:
  - "CV3 DEC-05"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-05 ADS1220 1 module moved next to J8 (load-cell terminal)

**Board:** [[Carrier v3]]  
**Record:** `DEC-05` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[ADS1220\|ADS1220 #1]] module moved next to J8 ([[Load cell\|load-cell]] terminal). AIN1/AIN2 are 5-7 mm from the J8 pins, on F.Cu, with no [[Via\|vias]] |
| Why (source) | [[CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+\|THR-002]] / [[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]] ([[Critical analog track\|highly critical analog]]: short, single layer, few vias). v2 traces were 106/102 mm on both layers with vias ([[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the\|FND-01]]) |
| Alternatives considered | Keep the module next to the [[Teensy 4.1\|Teensy]] and run a long shielded pair (v2) |
| Status | PROPOSED |
