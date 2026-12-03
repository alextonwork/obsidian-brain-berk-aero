---
aliases:
  - "edge connectors"
  - "card-edge connector"
  - "board-edge connector"
  - "Edge connectors and snap-fit enclosures"
tags:
  - concept
  - qa
  - mechanical
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Edge connector

> [!abstract] Definition
> Two meanings: a **card-edge connector**, where gold fingers on the PCB's own edge plug into a slot; and, more loosely, any connector mounted at a board edge so a cable or mating board plugs in from the side.

## On our boards

![[edge_conn_board1.png]]
**Board 1 render (r37).** Edge connectors marked with their distance from the nearest edge; mounting holes in red.

![[edge_conn_lc1.png]]
**LC1 render (run 26).** The JST XH row on the right edge and J13/J14 at the bottom; mounting holes in red.

![[edge_connector_lever.gif]]
**GIF.** Pushing a plug into an edge connector far from the nearest screw levers the board edge down.

## How it works (3 layers of "how?")

- **How?** Mating takes force (often tens of newtons for a multi-pin power connector), applied right at the edge.

  - **And how does that work?** That force acts as a lever about the nearest screw or support ([[Cantilever lever force]]).

    - **And how does that work?** The connector's own pegs, through-hole pins or mounting tabs carry some of the load into the board.

## Why it matters (3 layers of "why?")

- **Why?** Every plug-in bends the edge a little: [[PCB edge strain]] on nearby MLCCs and joints.

  - **But why?** Repeated mating fatigues the solder joints of surface-mount connectors.

    - **But why?** Fixes: a mounting hole and standoff right next to the connector, through-hole or anchored connectors, and holding the board while mating.

## How we used it
Edge distances from the PCB files (centre of part to nearest edge):
- [[Board 1]]: J_PWR1/J_PWR2 (Molex Micro-Fit 3.0 power connectors) 7 mm, J_SIG1/J_SIG2 (JST GH 8-pin signal connectors) 3.2 mm, J_USB1 (USB-C connector) 5 mm.
- [[LC1]]: J8 and J10-J12 (JST XH connectors) run down the right edge 4.5 mm in; J13/J14 (JST XH 7/8-pin connectors) along the bottom edge.

## Related
- [[Cantilever lever force]]
- [[PCB edge strain]]
- [[Snap-fit enclosure]]
- [[Standoff screws]]
- [[Solder joint fatigue]]
