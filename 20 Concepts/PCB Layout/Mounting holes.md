---
aliases:
  - "mounting hole"
  - "M3 holes"
tags:
  - mechanical
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Mounting holes

> [!abstract] Definition
> Holes for screws/standoffs (M3 here), with keepouts so screw heads cannot touch copper.

## On our boards

![[mh_board1_pcb.png]]
**Board 1 PCB.** Corner with MH1 (M3 hole, 3.2 mm NPTH; MH2-MH4 match it): copper stays clear around them.

![[mh_board1_3d.png]]
**Board 1 3D.**

![[mounting_hole_sizes.gif]]
**GIF.** A 3.2 mm hole gives an M3 screw 0.2 mm of play; the head needs a ~5.5 mm copper-free circle.

## How it works (3 layers of "how?")

- **How?** 3.2 mm hole for M3.

  - **And how does that work?** ECSS: via pad to hole ≥ 1.0 mm, track to screw ≥ 0.5 mm, hole edge to board edge ≥ 1.0 mm.

    - **And how does that work?** Screw head about 5.5 mm assumed ([[CV3 UNK-010 M3 screw head standoff diameter|CV3 UNK-010]]).

## Why it matters (3 layers of "why?")

- **Why?** A screw or standoff touching copper shorts a net to chassis.

  - **But why?** Flex near holes cracks [[MLCC|MLCCs]].

    - **But why?** Carrier H3 is plated on purpose: it bonds the shield to the tray (CHASSIS) ([[CV3 DEC-04 Load-cell shield gets its own net (SHIELD) on J8.5. Jumper|CV3 DEC-04]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Edge and hole distances (Table 14-1)]]

## Related
- [[Edge clearance]]
- [[Chassis bond]]
- [[MLCC cracking]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
