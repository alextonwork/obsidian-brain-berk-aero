---
aliases:
  - "courtyards"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Courtyard

> [!abstract] Definition
> The [[Keepout rule area|keep-out]] [[Board outline|outline]] around a footprint that no other part's courtyard may overlap.

## On our boards

![[court_board1_pcb.png]]
**Board 1 PCB.** Yellow outlines show each 2512 resistor R_PYRO3 and R_PYRO4 with space left between their courtyards.

![[court_board1_3d.png]]
**Board 1 3D.**

![[courtyard_overlap.gif]]
**GIF.** Move two parts together until their courtyards overlap and the DRC flags it.

## How it works (3 layers of "how?")

- **How?** Drawn on the F.Courtyard/B.Courtyard layer of each footprint.

  - **And how does that work?** [[DRC]] checks overlap.

    - **And how does that work?** It reserves room for the part body, solder fillet and tools.

## Why it matters (3 layers of "why?")

- **Why?** Overlapping courtyards mean parts collide or cannot be soldered.

  - **But why?** [[KiCad 7 versus KiCad 10|KiCad 10]] caught R8/TP7 touching ([[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7|B1 FND-019]]).

    - **But why?** v2 had a J19/C9 courtyard overlap fixed in v3.

## Related
- [[Footprint]]
- [[DRC]]
