---
aliases:
  - "CV3 LR-02"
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

# CV3 LR-02 Conductive surface pattern to PCB edge ge 0.25 mm

**Board:** [[Carrier v3]]  
**Record:** `LR-02` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 Table 14-1 A6 |
| Rule (as written) | Conductive surface pattern to PCB edge ≥ 0.25 mm |
| Reason | Same |
| Applies here | [[Copper pour\|Zones]] (board setting is 0.4 mm) |
| Verification | [[DRC]] copper-to-edge |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Edge and hole distances (Table 14-1)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
