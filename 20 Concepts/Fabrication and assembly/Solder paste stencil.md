---
aliases:
  - "stencil"
  - "SMT stencil"
  - "solder paste"
tags:
  - fab
  - assembly
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Solder paste stencil

> [!abstract] Definition
> A laser-cut steel sheet with openings matching the SMD [[Pad size|pads]]. Paste is squeegeed through it so every pad gets the right amount before parts are placed and reflowed.

## On our boards

![[stencil_board1_pcb.png]]
**Board 1 PCB.** Paste openings follow the pads of U8 (BQ25622); small pads limit stencil thickness.

![[stencil_board1_3d.png]]
**Board 1 3D.**

![[stencil_area_ratio.gif]]
**GIF.** $AR = \frac{L W}{2(L+W)T}$: thinner stencils release paste from small apertures more reliably.

## How it works (3 layers of "how?")

- **How?** Made from the paste layer Gerber.

  - **And how does that work?** Paste volume is set by opening area times stencil thickness.

    - **And how does that work?** Large thermal pads use windowpaned openings so the part does not float.

## Why it matters (3 layers of "why?")

- **Why?** Fine-pitch [[Package types|LGA]]/QFN parts ([[IMU|BMI088]], [[Barometer|BMP581]], [[BQ25622]], [[TPS61088]]) cannot be hand-soldered reliably with an iron.

  - **But why?** A stencil plus hot plate gives repeatable joints.

    - **But why?** It works best on a flat finish, one reason [[ENIG]] was chosen ([[Surface finish]]).

## How we used it
[[Board 1]] order includes +SMT Stencil.

## Related
- [[Hand soldering]]
- [[Surface finish]]
- [[Reflow soldering]]
