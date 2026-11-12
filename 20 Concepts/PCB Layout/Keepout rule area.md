---
aliases:
  - "rule area"
  - "keepout"
  - "keep-out"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Keepout rule area

> [!abstract] Definition
> A [[KiCad 7 versus KiCad 10|KiCad]] rule area that forbids tracks, [[Via|vias]], copper or [[Pad size|pads]] on chosen layers inside a region.

## How it works (3 layers of "how?")

- **How?** Drawn like a [[Copper pour|zone]] with "keepout" rules.

  - **And how does that work?** [[DRC]] enforces it.

    - **And how does that work?** [[Board 1]] keep_U2_BMI088 and keep_U4_BMP581 on F.Cu only.

## Why it matters (3 layers of "why?")

- **Why?** Bosch: no routing or structures on the top layer under an inertial sensor; inner/bottom allowed.

  - **But why?** A rule area makes the rule survive future edits.

    - **But why?** Residual: 2 vias at the [[IMU|BMI088]] east edge stay outside it ([[B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track|B1 FND-025]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No tracks under components on outer layers (req 1200394)]]

## Related
- [[MEMS package stress]]
- [[B1 DEC-007 No copper, vias or mask on F.Cu under the BMI088 and BMP581]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
