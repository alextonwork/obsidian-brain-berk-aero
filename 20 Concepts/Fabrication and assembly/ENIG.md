---
aliases:
  - "electroless nickel immersion gold"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# ENIG

> [!abstract] Definition
> Electroless nickel / immersion gold [[Surface finish|surface finish]]: about 3-6 µm Ni under 0.05-0.1 µm Au. Flat, solderable, good shelf life.

## On our boards

![[enig_board1_pcb.png]]
**Board 1 PCB.** LGA sensors U4 (BMP581) and U5 (MMC5983MA) need flat pads, so Board 1 uses ENIG.

![[enig_board1_sch.png]]
**Board 1 schematic.** U4/U5 sheet region.

![[enig_board1_3d.png]]
**Board 1 3D.** U4 and U5.

![[enig_plating_steps.gif]]
**GIF.** ENIG = electroless nickel then a very thin immersion gold coat.

## How it works (3 layers of "how?")

- **How?** Nickel is deposited chemically (no current) on copper.

  - **And how does that work?** Immersion gold displaces a thin layer of nickel atoms.

    - **And how does that work?** At soldering, gold dissolves and solder bonds to nickel.

## Why it matters (3 layers of "why?")

- **Why?** Flat [[Pad size|pads]] for fine-pitch stencil printing.

  - **But why?** Chosen for [[Board 1]] at order.

    - **But why?** Costs more than [[HASL]] and has a process-control risk ([[Black pad|black pad]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA The art of metal whisker appreciation#Pb in Sn is a mitigation, not an elimination]]

![[Sood Building reliable PCBs lessons learned#Black pad in ENIG]]

## Related
- [[Surface finish]]
- [[Black pad]]
- [[HASL]]
- [[NASA The art of metal whisker appreciation]]
- [[Sood Building reliable PCBs lessons learned]]
