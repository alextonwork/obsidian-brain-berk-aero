---
aliases:
  - "CV3 LR-05"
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

# CV3 LR-05 Component hole pad on solder side should be hole + ge 0.8 mm

**Board:** [[Carrier v3]]  
**Record:** `LR-05` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 7.5.3d |
| Rule (as written) | Component hole pad on solder side should be hole + ≥ 0.8 mm |
| Reason | [[Annular ring]] after drill wander |
| Applies here | All [[NPTH and PTH\|PTH]] [[Pad size\|pads]] (v2 sockets are 1.0 / 1.7, i.e. +0.7) |
| Verification | `checks.py` R3 |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Pad size for component holes (7.5.3d)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
