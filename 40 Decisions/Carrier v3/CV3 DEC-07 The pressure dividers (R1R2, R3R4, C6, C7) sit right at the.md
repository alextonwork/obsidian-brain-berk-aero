---
aliases:
  - "CV3 DEC-07"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-07 The pressure dividers (R1R2, R3R4, C6, C7) sit right at the

**Board:** [[Carrier v3]]  
**Record:** `DEC-07` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The pressure dividers (R1/R2, R3/R4, C6, C7) sit right at the [[Teensy 4.1\|Teensy]] A0/A1 end. The long run from J13 is the undivided transducer output (low impedance), not the divided high-impedance node |
| Why (source) | The Teensy ADC samples from a high-impedance divider node, so that node should be short ([[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly\|LR-20]] practice) |
| Alternatives considered | Dividers at J13 with a long divided trace (v2) |
| Status | PROPOSED |
