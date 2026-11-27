---
tags:
  - layout
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Via inductance

> [!abstract] Definition
> The small series inductance of a via barrel, roughly $L \approx 0.2\,h[\ln(4h/d)+1]$ nH with $h$ and $d$ in mm.

## On our boards

![[vind_board1_pcb.png]]
**Board 1 PCB.** Bypass caps drop to the In1 GND plane, so the effective via length is the 0.2104 mm prepreg, not 1.6 mm.

![[vind_board1_3d.png]]
**Board 1 3D.**

![[via_inductance_length.gif]]
**GIF.** A 0.3 mm via is ~0.1 nH to In1 but ~1.3 nH through the full 1.6 mm board.

## How it works (3 layers of "how?")

- **How?** A via is a short wire.

  - **And how does that work?** Its inductance adds to whatever loop it is in.

    - **And how does that work?** Parallel [[Via|vias]] divide it.

## Why it matters (3 layers of "why?")

- **Why?** In a [[Hot loop|hot loop]] each via adds $L\\,di/dt$ spike.

  - **But why?** That is why hot loops are kept on one layer ([[PMID capacitor loop]]).

    - **But why?** And why [[Decoupling capacitor|decoupling caps]] have their own via next to the pad.

## The math
For a 1.6 mm board, 0.3 mm hole: $L\approx0.2\times1.6\times[\ln(21.3)+1]\approx 1.3$ nH through the whole board; about 0.2-0.4 nH to In1.

## Related
- [[Via]]
- [[Hot loop]]
