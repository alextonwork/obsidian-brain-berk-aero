---
aliases:
  - "B1 SRC-013"
  - "LC1 SRC-013"
  - "CV3 SRC-013"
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

# TI SCAA082A High speed layout guidelines

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-013`, [[LC1]] `SRC-013`, [[Carrier v3]] `SRC-013`

**Open the PDF:** [[High Speed Layout Guidelines (Rev. A).pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://www.ti.com/lit/an/scaa082a/scaa082a.pdf

## What it is
TI app note on return paths: keep the reference plane continuous under signals, never route over a gap, do not split planes, place blocks so no split is needed.

## How we used it
Board 1 solid In1 plane; carrier one unsplit GND with B.Cu as plane (DEC-01..03, LR-23); LC1 two solid inner GND planes (DEC-013).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Do not split ground planes or route over a gap
> [!quote] Page 10, Split ground planes. [[High Speed Layout Guidelines (Rev. A).pdf#page=10|Open the PDF at page 10]]
>
>  • Split ground planes act as slot antennas and radiate.
>
>  • A routed trace over a gap creates large loop areas, because the return current cannot flow beside the signal, and the signal can induce noise into the nonrelated reference plane (Figure 7).
>
>  • With a proper signal routing, crosstalk also can arise in the return current path due to discontinuities in the ground plane. Always take care of the return current (Figure 10). Figure 7: Do not route a signal referenced to digital ground over analog ground and vice versa. The return current cannot take the direct way along the signal trace and so a loop area occurs.

**How this ties to our boards:** Return current wants to flow right under its signal. A gap forces it around, making a loop antenna. This is the reason all three boards use solid, unsplit ground planes (B1 In1, carrier B.Cu, LC1 two inner GND layers).

**Used in:** [[Return current path]], [[Plane splits]], [[Solid ground plane]], [[Split AGND and DGND planes]], [[CV3 LR-23 Use ground planes; route clock signals over unbroken]], [[LC1 DEC-013 4 layers In1 and In2 are solid GND, top and bottom have GND]]
