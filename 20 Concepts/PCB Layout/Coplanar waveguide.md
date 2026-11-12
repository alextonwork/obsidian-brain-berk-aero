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
