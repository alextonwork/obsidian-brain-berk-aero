---
aliases:
  - "B1 SRC-005"
  - "LC1 SRC-005"
  - "CV3 SRC-026"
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

# Bhargava 2011 Buck converter EMI reduction by layout

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-005`, [[LC1]] `SRC-005`, [[Carrier v3]] `SRC-026`

**Open the PDF:** [[DC-DC Buck Converter EMI Reduction Using PCB.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://ieeexplore.ieee.org/

## What it is
IEEE Trans. EMC research paper: a flat high-di/dt loop on one layer over a [[Solid ground plane|ground plane]] radiates least; layout changes alone cut buck EMI.

## How we used it
Supporting source for the charger PMID loop fix (B1 DEC-006, CHG-004) and LC1 buck input cap (DEC-013).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Flat loop over a ground plane radiates least
> [!quote] Page 8, VII Conclusion. [[DC-DC Buck Converter EMI Reduction Using PCB.pdf#page=8|Open the PDF at page 8]]
>
>  VII. CONCLUSION This article suggested several dc-dc synchronous buck converter PCB layout modifications, which proved to be very effective in mitigation of the EMI problem. The parasitic loop inductance and the radiated emissions have been minimized by careful optimization of the PCB layout design. It was proved that a flat horizontal loop over a ground plane has the lowest radiated emissions. Also, the flat horizontal loop has very large area but a similar loop inductance as the vertical loops.

**How this ties to our boards:** Supporting source for the Board 1 charger PMID loop fix (DEC-006, CHG-004) and the LC1 buck input cap: keep the high di/dt loop flat on one layer right over ground.

**Used in:** [[PMID capacitor loop]], [[Hot loop]], [[Buck converter]], [[B1 DEC-006 Charger switch node moves to In2, so the PMID cap GND can]]
