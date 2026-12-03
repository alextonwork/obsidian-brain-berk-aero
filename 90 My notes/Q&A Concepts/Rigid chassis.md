---
aliases:
  - "rigid enclosure"
  - "stiff chassis"
  - "metal chassis"
  - "chassis"
tags:
  - concept
  - qa
  - mechanical
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Rigid chassis

> [!abstract] Definition
> A frame or enclosure stiff enough (machined aluminium, steel, thick G-10 plate) that it does not bend under the loads the boards see, so the mounting points stay flat and fixed.

## On our boards

![[mount_cv3.png]]
**Carrier v3 render.** H1-H4 (M3 mounting holes). A rigid, flat plate under these keeps the board flat; H3/H4 sit 16 mm in from the right edge.

![[chassis_stiffness.gif]]
**GIF.** The same load on plates of PLA, FR-4 and aluminium: deflection drops as $1/(E t^3)$.

## How it works (3 layers of "how?")

- **How?** Stiffness comes from the material's modulus $E$ and, much more, from thickness: plate bending stiffness grows with $E t^3$.

  - **And how does that work?** Aluminium ($E \approx 69$ GPa) is about 3× stiffer than FR-4 in-plane (~20 GPa) and about 20× stiffer than PLA (~3.5 GPa).

    - **And how does that work?** Ribs, flanges and closed boxes add stiffness without much weight.

## Why it matters (3 layers of "why?")

- **Why?** A stiff, flat chassis holds the board flat and does not creep, so screw tightness stays put.

  - **But why?** But stiff is not enough: a rigid chassis that is out of flat forces the board to bend when it is screwed down.

    - **But why?** Aluminium expands about 23 ppm/°C and FR-4 about 14-17 in-plane, so long boards need a little give (one fixed hole, the rest slightly oversized).

## The math
Plate bending stiffness: $$D = \frac{E t^3}{12(1-\nu^2)}$$ Doubling thickness gives 8× the stiffness; switching PLA to aluminium at the same thickness gives about 20×.

## Related
- [[Mounting a board in a rigid chassis]]
- [[Flexible 3D-printed chassis]]
- [[PCB stiffening]]
- [[Standoff screws]]
- [[Composite resins and reinforcements]]
