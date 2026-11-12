---
aliases:
  - "CV3 LR-09"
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

# CV3 LR-09 No tented vias (space)

**Board:** [[Carrier v3]]  
**Record:** `LR-09` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 7.8.2.2a3 |
| Rule (as written) | No [[Tented via\|tented vias]] (space) |
| Reason | Entrapment, outgassing |
| Applies here | **Tailored out:** on a hand-soldered ground prototype, tented vias reduce solder shorts. Recorded as a deviation ([[CV3 DEV-01 ECSS 70-12C vias not tented unless agreed deviation\|DEV-01]]) |
| Verification | Inspection of the via setting |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Solder mask web and tented vias (7.8.2.2)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
