---
aliases:
  - "CV3 LR-12"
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

# CV3 LR-12 Track width into a PTH pad should be le half the pad

**Board:** [[Carrier v3]]  
**Record:** `LR-12` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 14.3.5a |
| Rule (as written) | [[Track width]] into a [[NPTH and PTH\|PTH]] pad should be ≤ half the pad diameter |
| Applies here | Power tracks |
| Verification | `checks.py` R6 |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Track width into a through-hole pad (14.3.5a)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
