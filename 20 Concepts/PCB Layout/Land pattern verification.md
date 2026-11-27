---
tags:
  - process
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Land pattern verification

> [!abstract] Definition
> Checking a footprint's [[Pad size|pads]] against the manufacturer's drawing: positions, sizes, pitch, pin 1, exposed pad.

## On our boards

![[landpat_board1_pcb.png]]
**Board 1 PCB.** U2 (BMI088) LGA-16 land pattern: 0.25 x 0.675 mm pads to check against the Bosch drawing.

![[landpat_board1_3d.png]]
**Board 1 3D.**

![[land_pattern_check_u2.gif]]
**GIF.** Real U2 (BMI088) pad positions from the PCB with the 4.5 x 3.0 mm body drawn over them.

## How it works (3 layers of "how?")

- **How?** Read the mechanical drawing and recommended [[Footprint|land pattern]].

  - **And how does that work?** Measure the [[KiCad 7 versus KiCad 10|KiCad]] footprint (scripted or with the measure tool).

    - **And how does that work?** Confirm pin 1 marking against the symbol.

## Why it matters (3 layers of "why?")

- **Why?** Library footprints can differ from the specific part.

  - **But why?** [[LC1 FND-002 BQ25886 exposed pad assumed 2.6 x 2.6 mm (KiCad QFN-24 4x4|LC1 FND-002]]: KiCad [[BQ25886]] EP 2.6 mm vs TI example 2.7 mm — solderable, bro\'s call.

    - **But why?** The [[LC paper design|paper design]]\'s parts were changed where this check could not be done.

## Related
- [[Footprint]]
