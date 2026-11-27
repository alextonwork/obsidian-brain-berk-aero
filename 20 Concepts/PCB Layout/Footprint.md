---
aliases:
  - "footprints"
  - "land pattern"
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

# Footprint

> [!abstract] Definition
> The PCB land pattern of a part: [[Pad size|pads]], holes, [[Silkscreen|silk]], courtyard and fab [[Board outline|outline]].

## On our boards

![[fp_board1_pcb.png]]
**Board 1 PCB.** The U9 (TPS61088) footprint: copper pads, silk and courtyard (yellow box).

![[fp_board1_3d.png]]
**Board 1 3D.** The package on those pads.

![[footprint_pads_u9.gif]]
**GIF.** Real U9 (TPS61088) pad positions from the Board 1 PCB, drawn pad by pad.

## How it works (3 layers of "how?")

- **How?** Drawn from the datasheet\'s recommended land pattern.

  - **And how does that work?** Pad 1 position and orientation must match the symbol.

    - **And how does that work?** Libraries: [[KiCad 7 versus KiCad 10|KiCad]] stock or custom (`vtvl_board1.pretty`, `lc1.pretty`).

## Why it matters (3 layers of "why?")

- **Why?** A wrong footprint means a dead board.

  - **But why?** [[Board 1]] checked [[BQ25622]] pad for pad; [[Magnetometer|MMC5983MA]] pin 1 is rotated 90° vs the drawing; [[RFM96W]] rows are 25.4 mm not 26.67.

    - **But why?** [[LC1]] swapped parts whose footprint could not be verified (TPS25947, IRLHS6342, SiS444DN).

## Related
- [[Pad size]]
- [[Courtyard]]
- [[Land pattern verification]]
