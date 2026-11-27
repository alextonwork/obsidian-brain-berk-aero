---
aliases:
  - "black-pad"
tags:
  - fab
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Black pad

> [!abstract] Definition
> An [[ENIG]] defect: during immersion gold, the nickel is over-corroded, leaving a dark, phosphorus-rich layer that solder wets poorly. Joints look fine but fracture under low stress.

## On our boards

![[blackpad_board1_pcb.png]]
**Board 1 PCB.** U8 (BQ25622 charger, 0.4 mm class WQFN) has many small ENIG pads; a black pad here would show up as a cold joint on one pin.

![[blackpad_board1_sch.png]]
**Board 1 schematic.** U8 (BQ25622).

![[blackpad_board1_3d.png]]
**Board 1 3D.** U8 and its neighbours.

![[black_pad_ni_corrosion.gif]]
**GIF.** Stack of ENIG (Cu, Ni, Au) and how nickel corrosion spikes form under the thin gold layer.

## How it works (3 layers of "how?")

- **How?** Immersion gold is a displacement reaction that attacks nickel.

  - **And how does that work?** Poor bath control lets it attack nickel grain boundaries aggressively.

    - **And how does that work?** The joint forms on a weak layer and fails brittle.

## Why it matters (3 layers of "why?")

- **Why?** It is the main reason not to pick ENIG blindly.

  - **But why?** It is a fab process issue you cannot see on delivery.

    - **But why?** For a hobby board from a large fab the risk is low compared with [[HASL]] opens on [[Package types|LGA]] parts.

## Sources
- [[Sood Building reliable PCBs lessons learned]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Sood Building reliable PCBs lessons learned#Black pad in ENIG]]

## Related
- [[ENIG]]
- [[Surface finish]]
- [[Sood Building reliable PCBs lessons learned]]
