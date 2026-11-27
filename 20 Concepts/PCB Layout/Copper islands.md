---
aliases:
  - "islands"
  - "floating copper"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Copper islands

> [!abstract] Definition
> Isolated pieces of copper left by a [[Copper pour|pour]] that connect to nothing (or to their net by a single thin neck).

## On our boards

![[island_board1_pcb.png]]
**Board 1 PCB.** GND pour (dimmed) between tracks near U14 (74LVC1G32); stitching vias keep each piece tied down.

![[island_board1_3d.png]]
**Board 1 3D.**

![[copper_island_floating.gif]]
**GIF.** A pour piece connected to nothing floats; remove it or tie it to the net.

## How it works (3 layers of "how?")

- **How?** Pours flood every gap including tiny ones.

  - **And how does that work?** Islands with no connection float.

    - **And how does that work?** [[KiCad 7 versus KiCad 10|KiCad]] can remove them; [[Board 1]] scripts (islands.py) connected the last GND islands.

## Why it matters (3 layers of "why?")

- **Why?** A floating island couples noise and can resonate.

  - **But why?** Very small islands can lift (ECSS: features ≥ 0.1 mm).

    - **But why?** So islands are removed or stitched.

## Related
- [[Copper pour]]
- [[GND stitching vias]]
- [[Slivers]]
