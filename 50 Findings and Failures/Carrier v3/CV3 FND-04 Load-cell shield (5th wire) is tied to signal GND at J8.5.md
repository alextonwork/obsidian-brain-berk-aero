---
aliases:
  - "CV3 FND-04"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-04 Load-cell shield (5th wire) is tied to signal GND at J8.5

**Board:** [[Carrier v3]]  
**Record:** `FND-04` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | [[Load cell\|Load-cell]] shield (5th wire) is tied to signal GND at J8.5, so cable shield current shares the signal return |
| Source / rule | [[CV3 LR-25 Signal returns should be isolated from harness shields by\|LR-25]], [[CV3 LR-26 Shields aren't circuit returns; pigtail shield terminations\|LR-26]] |
| Requirements | [[CV3 THR-004 Load-cell shield (5th wire) is not used as a signal return\|THR-004]] |
| v3 change | New SHIELD net: J8.5 -> J20 (shunt 1-2 = SHIELD-GND, the v2/tested config; 2-3 = CHASSIS = plated M3 hole H3 for the tray bond) |
| Evidence | schematic |
| Evidence status | design change |
| Human acceptance | PENDING bro ([[CV3 DEC-04 Load-cell shield gets its own net (SHIELD) on J8.5. Jumper\|DEC-04]]) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Signal returns isolated from shields (5.2.3)]]

## Related
- [[NASA-HDBK-4001A Electrical grounding architecture]]
