---
aliases:
  - "via-in-pad"
  - "vias in pads"
tags:
  - fab
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Via in pad

> [!abstract] Definition
> A via placed inside an SMD pad.

## How it works (3 layers of "how?")

- **How?** Without filling and capping, the open hole wicks solder away from the joint during reflow.

  - **And how does that work?** The joint starves or voids.

    - **And how does that work?** Filled-and-capped via-in-pad is a paid fab option.

## Why it matters (3 layers of "why?")

- **Why?** ECSS: no [[Via|vias]] in component [[Pad size|pads]].

  - **But why?** [[Board 1]]: none left in any component pad, only on test pads and a [[SYNC link Board 1 to box|J_BOX1]] mechanical tab.

    - **But why?** U8 CE via [[Annular ring|ring]] overlapping its pin was moved 0.1 mm ([[B1 CHG-002 U8 CE via moved|B1 CHG-002]]).

## Related
- [[Via]]
- [[Same-net via to pad spacing]]
