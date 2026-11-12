---
aliases:
  - "CV3 LR-30"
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

# CV3 LR-30 Place the sensor away from the main heat-generating parts

**Board:** [[Carrier v3]]  
**Record:** `LR-30` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | SNOA967A §2.2 |
| Rule (as written) | Place the sensor away from the main heat-generating parts (corner, partitioned area) |
| Applies here | [[MAX31856\|MAX31856 breakouts]]: the cold-junction sensor reads the die, which must match the thermocouple terminal temperature. Keep U1, D1, the [[Teensy 4.1\|Teensy]] and the LEDs away from the TC row |
| Verification | [[Placement by noise and function\|Placement]] map + distance table |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SNOA967A Temperature sensor PCB guidelines#Place the sensor away from heat sources (2.2)]]

## Related
- [[TI SNOA967A Temperature sensor PCB guidelines]]
