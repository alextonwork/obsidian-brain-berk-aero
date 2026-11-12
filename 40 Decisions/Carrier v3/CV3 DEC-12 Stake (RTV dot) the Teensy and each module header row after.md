---
aliases:
  - "CV3 DEC-12"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-12 Stake (RTV dot) the Teensy and each module header row after

**Board:** [[Carrier v3]]  
**Record:** `DEC-12` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Stake (RTV dot) the [[Teensy 4.1\|Teensy]] and each module header row after assembly, and add the hold-down decision to the open list |
| Why (source) | ECSS-Q-ST-70-61C: parts over 5 g need staking (LR-35). Teensy mass is UNK ([[PJRC Teensy 4.1 pinout cards\|DS-04]]) |
| Alternatives considered | Rely on socket friction |
| Status | PROPOSED (needs mass, [[PJRC Teensy 4.1 pinout cards\|DS-04]]) |
