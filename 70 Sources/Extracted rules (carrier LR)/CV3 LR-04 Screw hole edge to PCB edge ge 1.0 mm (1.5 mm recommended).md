---
aliases:
  - "CV3 LR-04"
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

# CV3 LR-04 Screw hole edge to PCB edge ge 1.0 mm (1.5 mm recommended)

**Board:** [[Carrier v3]]  
**Record:** `LR-04` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 Table 14-1 A7 |
| Rule (as written) | Screw hole edge to PCB edge ≥ 1.0 mm (1.5 mm recommended) |
| Reason | Edge breakout |
| Applies here | H1–H4 |
| Verification | `checks.py` R5 |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Edge and hole distances (Table 14-1)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
