---
aliases:
  - "via fencing"
tags:
  - rf
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Via fence

> [!abstract] Definition
> A row of ground [[Via|vias]] along both sides of an RF trace, stitching the side copper to the plane.

## On our boards

![[fence_board1_pcb.png]]
**Board 1 PCB.** No via fence on Board 1: only 1 GND via lies within 1.6 mm of the 6.1 mm GPS feed, which is short (~0.06 λ).

![[fence_board1_3d.png]]
**Board 1 3D.**

![[via_fence_spacing.gif]]
**GIF.** A fence needs vias closer than about λ/10; at 1.575 GHz that is ~10 mm.

## How it works (3 layers of "how?")

- **How?** Vias spaced well under λ/10 apart.

  - **And how does that work?** They block fields leaking sideways.

    - **And how does that work?** They also give the [[Return current path|return current]] a direct path near the trace.

## Why it matters (3 layers of "why?")

- **Why?** Recommended in the GPS fix (B1 audit).

  - **But why?** Not added on [[Board 1]] because the feed is only 6.1 mm.

    - **But why?** Open item for any longer RF run.

## Related
- [[Coplanar waveguide]]
- [[GND stitching vias]]
