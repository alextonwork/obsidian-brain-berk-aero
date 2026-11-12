---
aliases:
  - "CV3 LR-21"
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

# CV3 LR-21 Critical tracks should be on one layer, with vias minimised

**Board:** [[Carrier v3]]  
**Record:** `LR-21` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 13.7.2b/c |
| Rule (as written) | [[Critical analog track\|Critical tracks]] should be on one layer, with [[Via\|vias]] minimised |
| Applies here | LC_SIG±, AVDD_SEL |
| Verification | `checks.py` M1 (layer count, vias) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Highly critical signals (13.13.2.3)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
