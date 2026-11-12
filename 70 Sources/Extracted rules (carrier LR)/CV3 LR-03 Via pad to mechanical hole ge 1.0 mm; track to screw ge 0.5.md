---
aliases:
  - "CV3 LR-03"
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

# CV3 LR-03 Via pad to mechanical hole ge 1.0 mm; track to screw ge 0.5

**Board:** [[Carrier v3]]  
**Record:** `LR-03` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 Table 14-1 A4/A5 |
| Rule (as written) | [[Via]] pad to mechanical hole ≥ 1.0 mm; track to screw ≥ 0.5 mm |
| Reason | Screw/standoff shorting copper |
| Applies here | [[Mounting holes\|M3 holes]]. The screw head size isn't in the document; **5.5 mm head assumed** ([[CV3 UNK-010 M3 screw head standoff diameter\|UNK-010]]) |
| Verification | `checks.py` R4 |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Edge and hole distances (Table 14-1)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
