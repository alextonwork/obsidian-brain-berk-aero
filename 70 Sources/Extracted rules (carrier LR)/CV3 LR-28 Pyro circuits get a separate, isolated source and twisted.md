---
aliases:
  - "CV3 LR-28"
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

# CV3 LR-28 Pyro circuits get a separate, isolated source and twisted

**Board:** [[Carrier v3]]  
**Record:** `LR-28` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | HDBK-4001A §5.2.6 |
| Rule (as written) | Pyro circuits get a separate, isolated source and twisted shielded wiring |
| Applies here | [[Board 1]] side. The carrier only has to *keep* B1_GND isolated |
| Verification | [[Isolation clearance\|ISO netclass]], [[DRC]] |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Pyrotechnic subsystem interfaces (5.2.6)]]

## Related
- [[NASA-HDBK-4001A Electrical grounding architecture]]
