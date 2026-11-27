---
aliases:
  - "Excellon"
  - "drill files"
  - "drill holes"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Drill file

> [!abstract] Definition
> The Excellon file listing every hole: position, diameter and whether it is plated ([[NPTH and PTH|PTH]]) or not (NPTH).

## On our boards

![[drill_board1_pcb.png]]
**Board 1 PCB.** MH4 (M3 mounting hole) is non-plated; vias and pads like TP10 are plated, so they go in different drill sections.

![[drill_board1_3d.png]]
**Board 1 3D.** MH4 and TP10.

![[drill_file_via_sizes.gif]]
**GIF.** The drill file groups holes by diameter and plating; this is the via part for Board 1.

## How it works (3 layers of "how?")

- **How?** Exported alongside the [[Gerber files|Gerbers]].

  - **And how does that work?** PTH and NPTH are often separate files.

    - **And how does that work?** Slots are routed paths, flagged by JLC if narrower than its minimum (0.6 mm USB-C slots on [[Board 1]]).

## Why it matters (3 layers of "why?")

- **Why?** Holes are drilled before plating, so a wrong flag gives plated holes where you wanted insulation or vice versa.

  - **But why?** Board 1 r35 had **off-board drill holes**, which is why r35 must not be ordered (see board1-r36 review).

    - **But why?** Hole positions are checked against the [[Board outline|outline]] by the geometry script.

## How we used it
Board 1 r36; NPTH wire-relief holes on the [[Arming plug|XT30]] pigtails ([[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1|FND-024]]).

## Related
- [[Gerber files]]
- [[NPTH and PTH]]
- [[Board outline]]
- [[Geometry checks script]]
