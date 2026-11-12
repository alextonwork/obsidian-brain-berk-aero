---
aliases:
  - "CV3 DEC-01"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-01 2-layer board. B.Cu is kept as a continuous GND plane

**Board:** [[Carrier v3]]  
**Record:** `DEC-01` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | 2-layer board. B.Cu is kept as a continuous [[Solid ground plane\|GND plane]]; signals go on F.Cu |
| Why (source) | Bro's pick on the 2026-11-08 decision card. [[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]]/21 (ECSS 70-12C: analog over a plane), [[TI SCAA082A High speed layout guidelines\|SRC-013]] (TI SCAA082A: keep [[Return current path\|return paths]] continuous) |
| Alternatives considered | 4-layer (cleaner, about 2-3x the board cost at JLC, and none of the signals is fast) |
| Status | **DECIDED (bro)** |
