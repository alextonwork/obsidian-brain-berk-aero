---
aliases:
  - "edge strain"
  - "board edge strain"
  - "board edge stress"
tags:
  - concept
  - qa
  - mechanical
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# PCB edge strain

> [!abstract] Definition
> Extra bending strain near a PCB's edges and corners, where the board is held, clamped, snapped or pushed, so it bends the most there.

## On our boards

![[edge_strain_board1.png]]
**Board 1 render (r37), with the 1206 MLCCs marked.** Shaded band = within 5 mm of an edge or 6 mm of a mounting hole. Labels give the distance to the nearest edge.

![[edge_strain_lc1.png]]
**LC1 render (run 26), with the 1206/1210 MLCCs marked.** C28 (220 nF C0G capacitor, 1210) sits well inside the board.

![[edge_strain_profile.gif]]
**GIF.** Strain across a board held at its edges and loaded: highest near the clamped edges and holes, lowest in the supported middle.

## How it works (3 layers of "how?")

- **How?** Screws, clips, card guides and depanel lines all act on or near the edge.

  - **And how does that work?** Connectors along the edge act as levers: a plug pushed in far from a screw bends the edge ([[Cantilever lever force]]).

    - **And how does that work?** In the middle of a well-supported board the strain spreads out and drops.

## Why it matters (3 layers of "why?")

- **Why?** Parts near the edge, especially big MLCCs, see the most strain ([[MLCC placement for board flex]]).

  - **But why?** A common rule of thumb is to keep big MLCCs several millimetres from board edges and mounting holes, and further from snap lines.

    - **But why?** Long boards supported only at the corners flex most along their long edges.

## How we used it
Measured from the PCB files (centre of part to nearest board edge / nearest mounting hole):
- [[Board 1]]: C47 (10 µF 25 V X5R capacitor, 1206) is the closest big MLCC to an edge at 6.4 mm. C27 and C29 (22 µF X5R capacitors, 1206) are 13.6 mm in; C17-C19 (22 µF boost output capacitors, 1206) 17.3 mm. The closest to a mounting hole is C29 at 18.6 mm.
- [[LC1]]: C12 (10 µF capacitor, 1206) is 11.5 mm from an edge; C28 (220 nF C0G capacitor, 1210), the biggest chip, is 35.5 mm in.

## Related
- [[MLCC placement for board flex]]
- [[Board flex]]
- [[Cantilever lever force]]
- [[Standoff screws]]
- [[Edge connector]]
- [[Mounting holes]]
