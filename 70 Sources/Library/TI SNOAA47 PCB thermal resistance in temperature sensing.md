---
aliases:
  - "B1 SRC-011"
  - "LC1 SRC-011"
  - "CV3 SRC-015"
tags:
  - source
  - library
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
  - "[[Board 2 perception board]]"
  - "[[Board 3 gimbal board]]"
  - "[[Board 3 rev B servo board]]"
  - "[[Board 2 rev B perception board]]"
---

# TI SNOAA47 PCB thermal resistance in temperature sensing

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-011`, [[LC1]] `SRC-011`, [[Carrier v3]] `SRC-015`

**Open the PDF:** [[Analyzing PCB Thermal Resistance in High-Accuracy.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://www.ti.com/lit/an/snoaa47a/snoaa47a.pdf

## What it is
TI app note: thermal resistance between the object and the sensor causes offset and lag.

## How we used it
Background for the baro and cold-junction [[Placement by noise and function|placement]]. No numbers used.

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Thermal resistance gives offset and lag
> [!quote] Page 3, Eq. 1. [[Analyzing PCB Thermal Resistance in High-Accuracy.pdf#page=3|Open the PDF at page 3]]
>
>  where
>
>  • TOFS is a temperature offset between the measured object and the sensor Equation 1 shows that the sensor temperature offset is zero only in two cases: if RSO is zero or if RSA is infinite. If there is a difference between TOBJ and TAIR (and RSA is not significantly higher then RSO), some offset between the sensor and object temperature can be observed. This shift increases as the difference between TOBJ and TAIR increases, or when RSA becomes smaller and approaches the RSO value. It is very important for precise measurements to minimize the value of RSO and properly estimate it during design.

**How this ties to our boards:** Whatever thermal resistance sits between the thing you measure and the sensor shows up as an offset and a slow response. Background for the barometer and cold-junction placement; no numbers were used.

**Used in:** [[Thermal resistance]], [[Cold-junction compensation]]
