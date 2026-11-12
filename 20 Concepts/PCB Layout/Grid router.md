---
aliases:
  - "router3"
  - "A* router"
  - "maze router"
tags:
  - tools
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Grid router

> [!abstract] Definition
> The small A*/maze router written for [[Carrier v3|carrier v3]] (`tools_routing/router3.py`) with line-of-sight smoothing, used instead of [[Freerouting]].

## How it works (3 layers of "how?")

- **How?** A grid over the board marks blocked cells ([[Pad size|pads]], keepouts, the analog B.Cu [[Copper pour|zones]]).

  - **And how does that work?** A* finds the cheapest path with a penalty for B.Cu and [[Via|vias]].

    - **And how does that work?** Line-of-sight smoothing straightens the result.

## Why it matters (3 layers of "why?")

- **Why?** It can forbid B.Cu in the analog zones, which Freerouting could not express easily.

  - **But why?** It produced 214 mm of B.Cu track (v2: 1569).

    - **But why?** Honest note: angled runs and about 100 vias under the [[Teensy 4.1|Teensy]] still need a human look.

## Related
- [[Freerouting]]
- [[Carrier v3]]
- [[Solid ground plane]]
