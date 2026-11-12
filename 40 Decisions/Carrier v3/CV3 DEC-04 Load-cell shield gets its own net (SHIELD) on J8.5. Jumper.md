---
aliases:
  - "CV3 DEC-04"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-04 Load-cell shield gets its own net (SHIELD) on J8.5. Jumper

**Board:** [[Carrier v3]]  
**Record:** `DEC-04` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Load cell\|Load-cell]] shield gets its own net (SHIELD) on J8.5. Jumper J20 picks where it goes: 1-2 = GND (same as v2), 2-3 = CHASSIS = plated hole H3, which bonds to the aluminium tray through its standoff screw |
| Why (source) | NASA-HDBK-4001A s5.2.8 (shields are not signal returns), [[CV3 LR-25 Signal returns should be isolated from harness shields by\|LR-25]]/26. v2 tied the shield straight to GND ([[CV3 FND-04 Load-cell shield (5th wire) is tied to signal GND at J8.5\|FND-04]]) |
| Alternatives considered | Shield fixed to GND (v2); shield floating |
| Status | PROPOSED. Bro to pick the default jumper position after a noise check ([[CV3 THR-003 Zero-load noise on the PCB is no worse than on the\|THR-003]]) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Pigtail shield terminations]]

## Related
- [[NASA-HDBK-4001A Electrical grounding architecture]]
