---
aliases:
  - "CPWG"
  - "grounded coplanar waveguide"
tags:
  - rf
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Coplanar waveguide

> [!abstract] Definition
> A trace with ground copper on both sides on the same layer (CPWG when there is also a plane below), often with via fences.

## On our boards

![[cpwg_board1_pcb.png]]
**Board 1 PCB.** GPS_RF_IN (green) from J_GPS1 (U.FL) to U6 (MAX-M10S): the 0.36 mm RF trace with ground copper beside it.

![[cpwg_board1_3d.png]]
**Board 1 3D.**

![[coplanar_waveguide_gap.gif]]
**GIF.** Pulling side ground closer lowers $Z_0$, so the trace width must be re-tuned (curve illustrative).

## How it works (3 layers of "how?")

- **How?** The side grounds add capacitance, lowering $Z_0$ for a given width.

  - **And how does that work?** [[Via]] fences tie the side grounds to the plane.

    - **And how does that work?** The gap to the [[Copper pour|pour]] is part of the design.

## Why it matters (3 layers of "why?")

- **Why?** It shields the RF trace from neighbours.

  - **But why?** It was offered as an option in the audit B1 fix.

    - **But why?** [[Board 1]] used plain microstrip with a ≥ 0.6 mm pour gap instead, and no [[Via fence|via fence]] was added (REWORK note).

## Related
- [[Microstrip impedance]]
- [[Via fence]]
