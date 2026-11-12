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
