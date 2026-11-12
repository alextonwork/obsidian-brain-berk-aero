---
aliases:
  - "CV3 LR-07"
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

# CV3 LR-07 Copper and dielectric features ge 0.1 mm

**Board:** [[Carrier v3]]  
**Record:** `LR-07` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 7.7a |
| Rule (as written) | Copper and dielectric features ≥ 0.1 mm |
| Reason | [[Slivers]] and peelables |
| Applies here | [[Copper pour\|Zone]] min width |
| Verification | [[DRC]] (zone min width 0.2) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No slivers under 0.1 mm (7.7a)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
