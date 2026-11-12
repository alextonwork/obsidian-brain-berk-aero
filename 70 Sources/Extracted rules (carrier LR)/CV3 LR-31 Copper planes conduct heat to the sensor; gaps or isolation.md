---
aliases:
  - "CV3 LR-31"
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

# CV3 LR-31 Copper planes conduct heat to the sensor; gaps or isolation

**Board:** [[Carrier v3]]  
**Record:** `LR-31` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | SNOA967A §2.1, §2.3 |
| Rule (as written) | Copper planes conduct heat to the sensor; gaps or [[Galvanic isolation\|isolation]] [[Copper islands\|islands]] reduce it |
| Applies here | Optional: no 3V3/5V [[Copper pour\|pour]] under the TC sockets, GND only |
| Verification | Review |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SNOA967A Temperature sensor PCB guidelines#Ground planes carry heat to the sensor (2.1)]]

## Related
- [[TI SNOA967A Temperature sensor PCB guidelines]]
