---
aliases:
  - "CV3 LR-26"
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

# CV3 LR-26 Shields aren't circuit returns; pigtail shield terminations

**Board:** [[Carrier v3]]  
**Record:** `LR-26` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | HDBK-4001A §5.2.8 |
| Rule (as written) | Shields aren't circuit returns; pigtail shield terminations strongly discouraged; overshield terminations shouldn't be carried into the interior of equipment |
| Applies here | [[Load cell\|Load-cell]] shield. Terminate it to chassis (tray) where possible |
| Verification | Design decision [[CV3 DEC-04 Load-cell shield gets its own net (SHIELD) on J8.5. Jumper\|DEC-04]] |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Pigtail shield terminations]]

## Related
- [[NASA-HDBK-4001A Electrical grounding architecture]]
