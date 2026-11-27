---
aliases:
  - "package"
  - "packages"
  - "SOT-23"
  - "QFN"
  - "LGA"
  - "0603"
  - "1206"
  - "2512"
tags:
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Package types

> [!abstract] Definition
> The physical part bodies used on the boards and what they mean for assembly: through-hole (THT), SOT-23, SOD-123, 0603/0805/1206/1210/2512 chips, SOIC, TSSOP/HTSSOP, QFN/SON, LGA, LQFP.

## On our boards

![[packages_board1_pcb.png]]
**Board 1 PCB.** Same board, very different bodies: R_PYRO1 (2512), C17 (1206), Q11 (SOT-23), U9 (VQFN-20), R3 (0603).

![[package_footprint_areas.gif]]
**GIF.** Package body areas used on Board 1, 0603 to 2512.

## How it works (3 layers of "how?")

- **How?** Chip sizes are imperial codes: 0603 = 0.06 × 0.03 in (1.6 × 0.8 mm), 2512 = 6.3 × 3.2 mm.

  - **And how does that work?** Leaded (SOT, SOIC, TSSOP, LQFP) can be inspected and reworked by hand; leadless (QFN, SON, LGA) hide joints underneath.

    - **And how does that work?** Exposed thermal [[Pad size|pads]] need [[Via|vias]] to a plane and paste windowing.

## Why it matters (3 layers of "why?")

- **Why?** [[Carrier v3|The carrier]] is THT-first so bro can hand-solder it; only three SMD parts.

  - **But why?** [[Board 1]] has fine-pitch LGA sensors, hence stencil and [[ENIG]].

    - **But why?** [[LC1]] swapped some parts for packages with verified [[KiCad 7 versus KiCad 10|KiCad]] [[Footprint|footprints]] ([[TPS26636]] HTSSOP-20, [[MOSFET|AO3400A]] SOT-23, CSD17577Q3A SON).

## Related
- [[Footprint]]
- [[Land pattern verification]]
- [[Hand soldering]]
- [[Solder paste stencil]]
