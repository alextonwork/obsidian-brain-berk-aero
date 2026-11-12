---
aliases:
  - "CV3 LR-24"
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

# CV3 LR-24 Analog and digital planes may be combined if splitting

**Board:** [[Carrier v3]]  
**Record:** `LR-24` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 13.14c/d |
| Rule (as written) | Analog and digital planes may be combined if splitting hurts; then decouple |
| Applies here | One [[Solid ground plane\|GND plane]], zoned by [[Placement by noise and function\|placement]] |
| Verification | Design decision [[CV3 DEC-03 One GND net, not split. Analog and digital are separated by\|DEC-03]] |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Mixed analog and digital boards (13.14)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
