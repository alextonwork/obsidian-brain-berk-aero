---
aliases:
  - "clearances"
  - "spacing"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Clearance

> [!abstract] Definition
> The minimum distance between copper of different nets.

## On our boards

![[clear_board1_pcb.png]]
**Board 1 PCB.** 12 V armed net (green) next to GND (magenta) kept at the 0.15-0.20 mm class clearance or more.

![[clear_board1_3d.png]]
**Board 1 3D.**

![[clearance_netclasses_board1.gif]]
**GIF.** Netclass clearances in the Board 1 project against the fab minimum.

## How it works (3 layers of "how?")

- **How?** Set per board, per netclass and by custom rules.

  - **And how does that work?** JLC standard: 0.10 mm (2L) / 0.09 mm (multilayer) minimum.

    - **And how does that work?** Higher voltage or [[Galvanic isolation|isolation]] needs more.

## Why it matters (3 layers of "why?")

- **Why?** Too close → shorts from fab tolerance or contamination.

  - **But why?** [[Carrier v3|The carrier]] ISO rule (≥ 0.8 mm) keeps grounds isolated.

    - **But why?** Boards use 0.15-0.2 mm, comfortably above JLC.

## Related
- [[Isolation clearance]]
- [[Netclass]]
- [[JLC capabilities]]
