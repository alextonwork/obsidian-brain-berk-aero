---
aliases:
  - "CV3 LR-22"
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

# CV3 LR-22 Separate analog and digital zones; digital signals should

**Board:** [[Carrier v3]]  
**Record:** `LR-22` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 13.14a/e, 13.12.2a–c |
| Rule (as written) | Separate analog and digital [[Copper pour\|zones]]; digital signals should not route through analog zones |
| Applies here | [[ADS1220]] + [[Load cell\|load cell]] + pressure zone vs [[Teensy 4.1\|Teensy]]/SPI0/LED zone |
| Verification | [[Placement by noise and function\|Placement]] map, `checks.py` M3 |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Zone management (13.12.2a)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
