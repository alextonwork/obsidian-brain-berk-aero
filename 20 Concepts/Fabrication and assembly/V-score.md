---
aliases:
  - "V-cut"
  - "V-groove"
  - "V score"
  - "V-scoring"
  - "score line"
tags:
  - fab
  - mechanical
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# V-score

> [!abstract] Definition
> A V-shaped groove cut partway through the top and bottom of a PCB panel along a straight line, so the boards can be snapped apart after assembly. Also called a **V-cut** or **V-groove**.

## Visual

![[v_score_snap.gif]]
**GIF.** The panel is grooved top and bottom, then snapped along the line: a hard bend right at the score.

## How it works (3 layers of "how?")

- **How?** The fab cuts a groove from each side, leaving a thin web of board (roughly a third of the thickness) in the middle.

  - **And how does that work?** After assembly the panel is snapped along the line by hand, or run through a wheel-type depaneler.

    - **And how does that work?** Grooves can only run in straight lines, edge to edge across the whole panel.

## Why it matters (3 layers of "why?")

- **Why?** Snapping bends the board right at the line, the highest strain it will likely ever see ([[Board flex]]).

  - **But why?** Chips near the line, especially big [[MLCC|MLCCs]] lying across it, can get [[Flex crack|flex cracks]] during the snap.

    - **But why?** So keep big MLCCs back from V-score lines and turn their long axis parallel to the line ([[MLCC placement for board flex]]).

## How we used it
Matters whenever a board is ordered panelised with V-cuts: leave parts clear of the score line ([[Edge clearance]]).

## How it fails if done wrong
Parts too close to the score line get cracked or knocked off, and the snapped edge is left rough.

## Related
- [[Depanelization]]
- [[Breakaway tabs]]
- [[Board flex]]
- [[Flex crack]]
- [[MLCC placement for board flex]]
- [[Edge clearance]]
