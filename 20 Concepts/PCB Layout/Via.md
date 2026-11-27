---
aliases:
  - "vias"
  - "plated via"
tags:
  - layout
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

# Via

> [!abstract] Definition
> A plated hole that connects copper on different layers. Described by drill (hole) diameter and pad (ring) diameter, e.g. 0.6/0.3 mm.

## On our boards

![[via_board1_pcb.png]]
**Board 1 PCB.** Vias of three sizes; the HiCurrent netclass uses 0.8 / 0.4 mm on the pyro nets.

![[via_board1_3d.png]]
**Board 1 3D.**

![[board1_via_sizes.gif]]
**GIF.** Via size mix counted from the Board 1 PCB file.

## How it works (3 layers of "how?")

- **How?** Drilled, then the barrel is copper plated.

  - **And how does that work?** The ring around the hole on each layer is the annular ring.

    - **And how does that work?** Vias add a little inductance (about 0.5-1 nH) and resistance.

## Why it matters (3 layers of "why?")

- **Why?** They let traces change layers and connect parts to planes.

  - **But why?** Each via in a [[Hot loop|hot loop]] adds inductance.

    - **But why?** Sizes trade density against reliability ([[Annular ring]]).

## How we used it
[[Board 1]]: 0.6/0.3 standard plus 0.45/0.2 GND vias at tight IC pins (both JLC standard). [[Carrier v3]]: 0.9/0.3 to meet ECSS hole + 0.6 ([[CV3 DEC-10 Pads and vias sized to ECSS minimums 1.0 mm-hole pads|CV3 DEC-10]]). [[LC1]] FIRE netclass 1.0/0.5.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Pad size for vias (7.5.3f)]]

## Related
- [[Annular ring]]
- [[Via in pad]]
- [[Tented via]]
- [[Teardrop]]
- [[Via inductance]]
- [[Vias per amp]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
