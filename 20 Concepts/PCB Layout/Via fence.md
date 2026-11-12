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
