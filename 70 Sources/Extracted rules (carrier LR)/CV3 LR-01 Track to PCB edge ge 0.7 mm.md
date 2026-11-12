---
aliases:
  - "CV3 LR-01"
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

# CV3 LR-01 Track to PCB edge ge 0.7 mm

**Board:** [[Carrier v3]]  
**Record:** `LR-01` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 Table 14-1 A1 |
| Rule (as written) | Track to PCB edge ≥ 0.7 mm |
| Reason | Edge damage, routing tolerance |
| Applies here | All tracks |
| Verification | `checks.py` R1 |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Edge and hole distances (Table 14-1)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
