---
aliases:
  - "CV3 DEV-01"
tags:
  - deviation
  - decision
  - cv3
type: deviation
cssclasses:
  - bk-deviation
boards:
  - "[[Carrier v3]]"
---

# CV3 DEV-01 ECSS 70-12C vias not tented unless agreed deviation

**Board:** [[Carrier v3]]  
**Record:** `DEV-01` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Rule | ECSS 70-12C: [[Via\|vias]] not tented unless agreed |
| Deviation | Vias are tented ([[Solder mask\|solder mask]] over) |
| Why | JLC default, protects the plane, nothing probes vias |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Solder mask web and tented vias (7.8.2.2)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
