---
aliases:
  - "pads"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Pad size

> [!abstract] Definition
> The copper land diameter or shape for a component lead or SMD terminal.

## On our boards

![[pad_board1_pcb.png]]
**Board 1 PCB.** Pad sizes side by side: R_PYRO1 (4.7 Ω 2512) vs a nearby 0603 part.

![[pad_board1_3d.png]]
**Board 1 3D.**

![[pad_sizes_board1.gif]]
**GIF.** Pad areas taken from the real Board 1 footprints.

## How it works (3 layers of "how?")

- **How?** Through-hole: pad diameter = hole + [[Annular ring|ring]].

  - **And how does that work?** SMD: [[Footprint|land pattern]] per the datasheet or IPC-7351.

    - **And how does that work?** The fab and assembler need a [[Solder mask|mask]] opening around each pad.

## Why it matters (3 layers of "why?")

- **Why?** Too small → weak joint, breakout; too big → bridges between pads.

  - **But why?** Carrier: 2.54 mm pitch headers at 1.8 mm pads leave a 0.74 mm gap.

    - **But why?** [[Board 1]] checked every IC land pattern against its datasheet (e.g. [[BQ25622]] RYK0018A pad for pad).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Pad size for component holes (7.5.3d)]]

## Related
- [[Annular ring]]
- [[Footprint]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
