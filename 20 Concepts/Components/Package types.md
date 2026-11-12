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
