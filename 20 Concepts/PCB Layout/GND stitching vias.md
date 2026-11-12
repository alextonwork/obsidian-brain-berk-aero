---
aliases:
  - "stitching vias"
  - "ground stitching"
tags:
  - layout
  - grounding
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# GND stitching vias

> [!abstract] Definition
> [[Via|Vias]] that tie ground pours on different layers together at regular [[Clearance|spacing]] ([[Board 1]]: about every 3 mm).

## How it works (3 layers of "how?")

- **How?** Each [[Copper pour|pour]] on F/In2/B is joined to the In1 plane.

  - **And how does that work?** Spacing short compared with the wavelengths of noise.

    - **And how does that work?** Removes floating or resonating [[Copper islands|islands]].

## Why it matters (3 layers of "why?")

- **Why?** An unstitched pour can act as an antenna.

  - **But why?** Stitching gives return currents many short paths.

    - **But why?** Five were removed on Board 1 to fit the 25.4 mm [[RFM96W]] row spacing — [[DRC]] clean.

## Related
- [[Solid ground plane]]
- [[Copper pour]]
- [[Copper islands]]
