---
aliases:
  - "pour"
  - "zone"
  - "zones"
  - "GND pour"
  - "zone fill"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Copper pour

> [!abstract] Definition
> A zone that fills empty board area with copper of one net (usually GND), with clearance to other nets.

## On our boards

![[pour_board1_pcb.png]]
**Board 1 PCB.** Dimmed copper = GND and rail pours; tracks and pads are drawn brighter.

![[pour_board1_3d.png]]
**Board 1 3D.**

![[pour_lc1_pcb.png]]
**LC1 PCB.** GND pour (green traces are GND tracks) around U13 (STM32G071).

![[copper_pour_fill.gif]]
**GIF.** The pour floods free area with one net and keeps a clearance gap from other nets.

## How it works (3 layers of "how?")

- **How?** Drawn as a zone [[Board outline|outline]] with a net and priority.

  - **And how does that work?** The fill algorithm floods it around other copper ([[KiCad 7 versus KiCad 10|KiCad]]: press B to refill).

    - **And how does that work?** Connection to [[Pad size|pads]] is solid or [[Thermal relief|thermal relief]].

## Why it matters (3 layers of "why?")

- **Why?** More copper = lower impedance ground, better shielding, better heat spreading.

  - **But why?** Balanced copper also helps the fab (less [[Warpage|warp]]).

    - **But why?** Pours must be refilled after edits, or [[Gerber files|Gerbers]] carry stale copper — [[Release package|release.py]] refills on a temp copy.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No slivers under 0.1 mm (7.7a)]]

## Related
- [[Solid ground plane]]
- [[Thermal relief]]
- [[Copper islands]]
- [[Hatched copper pours]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
