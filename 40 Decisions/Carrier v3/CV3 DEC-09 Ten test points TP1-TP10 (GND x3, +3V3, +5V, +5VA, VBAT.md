---
aliases:
  - "CV3 DEC-09"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-09 Ten test points TP1-TP10 (GND x3, +3V3, +5V, +5VA, VBAT

**Board:** [[Carrier v3]]  
**Record:** `DEC-09` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Ten [[Test points\|test points]] TP1-TP10 (GND x3, +3V3, +5V, [[Analog and digital supply split\|+5VA]], VBAT, AVDD_SEL, SYNC_IN, PRESS_A0), 2 mm [[Pad size\|pads]] with 1 mm holes for scope hooks |
| Why (source) | [[CV3 FND-08 No test points\|FND-08]], [[CV3 TEST-001 Test access labelled test points for GND (x3), 3V3, +5V\|TEST-001]], [[CV3 LR-14 Test points separate from component pads\|LR-14]] ([[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-010]] ECSS-Q-ST-70-12C 14.3.3g: test points separate from component pads). Bro's [[FNIRSI 2C53T scope\|FNIRSI]] 2C53T needs a hook point and a ground on each block |
| Alternatives considered | None (v2 had none) |
| Status | PROPOSED |
