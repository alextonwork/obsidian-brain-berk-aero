---
aliases:
  - "MLCC termination"
  - "end caps"
  - "end terminations"
  - "soft termination"
  - "flex termination"
  - "flex-term"
  - "flexible termination"
tags:
  - component
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# MLCC terminations

> [!abstract] Definition
> The metal end caps on each end of a chip capacitor. They connect the internal plates and are the part that gets soldered to the pads.

## Visual

![[mlcc_terminations_layers.gif]]
**GIF.** Plates alternate between the two end caps. Each cap is a Cu/Ag base, a Ni barrier and Sn plating. Flex cracks start at the cap edge.

## How it works (3 layers of "how?")

- **How?** Inside, the plates alternate: every other plate reaches the left end cap, the rest reach the right one.

  - **And how does that work?** Each end cap is built in layers: a fired copper or silver base, a nickel barrier, then tin plating that takes the solder.

    - **And how does that work?** Soft-termination ("flex-term") parts add a conductive polymer layer that can give a little when the board bends.

## Why it matters (3 layers of "why?")

- **Why?** The edge of the termination, under the solder fillet, is where board strain concentrates, so [[Flex crack|flex cracks]] start there.

  - **But why?** From there the crack runs diagonally (about 45°) into the ceramic and can cut across plates of opposite polarity, shorting the cap.

    - **But why?** Soft terminations absorb some of that strain, which is why they are the fix when a big MLCC has to sit near an edge, hole or connector.

## How we used it
Standard tin-plated terminations on all boards so far. Soft termination is the option to reach for if a big MLCC has to go somewhere the board flexes ([[MLCC placement for board flex]]).

## Related
- [[MLCC]]
- [[MLCC cracking]]
- [[MLCC placement for board flex]]
- [[Board flex]]
