---
aliases:
  - "refdes"
  - "reference designators"
  - "refs"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Reference designator

> [!abstract] Definition
> The unique label of each part (R21, U9, C5...).

## On our boards

![[refdes_board1_pcb.png]]
**Board 1 PCB.** Silk labels U9 (TPS61088), C17 (22 µF), L_BOOST1 (1 µH) match the BOM and schematic.

![[refdes_board1_3d.png]]
**Board 1 3D.**

![[refdes_prefix_counts_board1.gif]]
**GIF.** Board 1 part count per prefix (R, C, U, Q, D, J, TP...).

## How it works (3 layers of "how?")

- **How?** Assigned in the schematic.

  - **And how does that work?** Shown on silkscreen and the Fab layer.

    - **And how does that work?** Used in [[BOM]] and [[Pick and place file|CPL]].

## Why it matters (3 layers of "why?")

- **Why?** Links the schematic, board and assembly.

  - **But why?** [[Board 1]] hid about 110 refs on [[Silkscreen|silk]] for space but kept them on F.Fab.

    - **But why?** Findings cite refs so a human can find the spot (Ctrl+Shift+F in [[KiCad 7 versus KiCad 10|KiCad]]).

## Related
- [[Silkscreen]]
- [[BOM]]
