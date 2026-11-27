---
aliases:
  - "Edge.Cuts"
  - "outline"
tags:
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

# Board outline

> [!abstract] Definition
> The Edge.Cuts shape of the PCB: what the fab routes out.

## On our boards

![[outline_board1_pcb.png]]
**Board 1 PCB.** 74.1 x 140.1 mm outline with M3 holes MH1 (top-left) and MH4 (bottom-right).

![[outline_board1_3d.png]]
**Board 1 3D.**

![[board_outline_sizes.gif]]
**GIF.** Outline areas of the project boards from the Edge.Cuts bounding boxes.

## How it works (3 layers of "how?")

- **How?** Drawn on Edge.Cuts as a closed outline.

  - **And how does that work?** Every hole and pad must sit inside it.

    - **And how does that work?** The [[Drill file|drill file]] includes every hole, whether inside or not.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] r35 had 4 [[NPTH and PTH|NPTH]] relief holes 13 mm outside the 74 mm outline — in the drill file, so a fab query or mis-drill ([[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1|B1 FND-024]]).

  - **But why?** r36 removed them ([[B1 DEC-009 Wire strain-relief holes at the pyro battery and arm pads|B1 DEC-009]]).

    - **But why?** So outline checks belong in every release check.

## Related
- [[Drill file]]
- [[Edge clearance]]
- [[NPTH and PTH]]
