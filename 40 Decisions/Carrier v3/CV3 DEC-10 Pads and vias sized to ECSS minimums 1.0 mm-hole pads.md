---
aliases:
  - "CV3 DEC-10"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-10 Pads and vias sized to ECSS minimums 1.0 mm-hole pads

**Board:** [[Carrier v3]]  
**Record:** `DEC-10` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Pad size\|Pads]] and [[Via\|vias]] sized to ECSS minimums: 1.0 mm-hole pads enlarged 1.7 to 1.8 mm (hole + 0.8). Vias 0.9 mm pad / 0.3 mm hole (hole + 0.6) |
| Why (source) | [[CV3 LR-05 Component hole pad on solder side should be hole + ge 0.8 mm\|LR-05]], [[CV3 LR-06 Via pad should be hole + ge 0.6 mm\|LR-06]] ([[CV3 FND-05 26 vias are 0.6 mm pad 0.3 mm drill (+0.3); LR-06 asks for\|FND-05]], [[CV3 FND-06 All 2.54 mm socketheader pads are 1.7 mm on a 1.0 mm hole\|FND-06]]). JLC cost is unchanged |
| Alternatives considered | Keep v2 sizes |
| Status | PROPOSED |
