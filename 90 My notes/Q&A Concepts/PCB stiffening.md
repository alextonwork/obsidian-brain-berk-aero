---
aliases:
  - "stiffener"
  - "board stiffener"
  - "stiffening rib"
  - "stiffener bar"
tags:
  - concept
  - qa
  - mechanical
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# PCB stiffening

> [!abstract] Definition
> Making a board bend less: more support points, a bonded or screwed stiffener bar (metal or G-10), thicker laminate, or a frame around it.

## On our boards

![[mount_board1.png]]
**Board 1 render (r37).** Supported only at MH1-MH4 (M3 mounting holes): 133 mm unsupported along the long side.

![[pcb_stiffening.gif]]
**GIF.** Same load, three boards: plain 1.6 mm, 2.4 mm, and 1.6 mm with a centre support. Deflection drops a lot each time.

## How it works (3 layers of "how?")

- **How?** Stiffness grows with thickness cubed: 1.6 → 2.4 mm laminate is about 3.4× stiffer.

  - **And how does that work?** Extra supports shorten the unsupported span, and stiffness against bending grows fast as the span shrinks.

    - **And how does that work?** Stiffener bars run along the long axis, where the board bends most.

## Why it matters (3 layers of "why?")

- **Why?** Less flex means fewer [[MLCC cracking|flex cracks]] and less [[Solder joint fatigue|solder fatigue]].

  - **But why?** A stiffer board has a higher natural frequency, ideally above the strongest launch vibration input.

    - **But why?** It is one of the standard flight-hardware fixes ([[Avionics MLCC crack mitigation]]).

## The math
$$\frac{D_2}{D_1} = \left(\frac{t_2}{t_1}\right)^3 = \left(\frac{2.4}{1.6}\right)^3 \approx 3.4$$

## How we used it
[[Board 1]] is 1.6 mm, held at four corners with a 133 mm unsupported span along the long side. A centre support or stiffener bar is the obvious first step if it gets vibration tested.

## Related
- [[Mounting a board in a rigid chassis]]
- [[Rigid chassis]]
- [[Avionics MLCC crack mitigation]]
- [[Board flex]]
- [[Composite resins and reinforcements]]
