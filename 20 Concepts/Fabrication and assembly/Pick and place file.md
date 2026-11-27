---
aliases:
  - "CPL"
  - "centroid file"
  - "pick-and-place"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Pick and place file

> [!abstract] Definition
> The CPL ([[Placement by noise and function|component placement]] list): X, Y, rotation and side for every SMD part, used by the assembly machine.

## On our boards

![[cpl_board1_pcb.png]]
**Board 1 PCB.** The CPL gives each part X, Y, rotation and side; values from the PCB file are shown for U9, L_BOOST1 and U8.

![[cpl_board1_3d.png]]
**Board 1 3D.**

![[pick_and_place_path_board1.gif]]
**GIF.** The machine visits each CPL coordinate in turn (a few Board 1 parts shown).

## How it works (3 layers of "how?")

- **How?** Exported from [[KiCad 7 versus KiCad 10|KiCad]]'s footprint positions.

  - **And how does that work?** JLC matches it to the [[BOM]] by [[Reference designator|reference designator]].

    - **And how does that work?** Rotations often need correcting per library because footprint zero-orientation conventions differ.

## Why it matters (3 layers of "why?")

- **Why?** Wrong rotation = a diode or IC placed backwards, which [[DRC]] cannot catch.

  - **But why?** [[Board 1]] orders "+[[Solder paste stencil|SMT Stencil]]" only, so bro places parts by hand and the CPL is a reference, not a machine input.

    - **But why?** Pin-1 marks on [[Silkscreen|silk]] (e.g. [[Magnetometer|MMC5983MA]] dot on pad 1) are the human version of the CPL.

## Related
- [[BOM]]
- [[Gerber files]]
- [[Hand soldering]]
- [[Solder paste stencil]]
