---
aliases:
  - "copper to edge"
  - "track-to-edge"
tags:
  - layout
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Edge clearance

> [!abstract] Definition
> Distance from copper to the board edge.

## On our boards

![[edge_board1_pcb.png]]
**Board 1 PCB.** Top-left corner by MH1 (M3 hole): copper pulls back from Edge.Cuts (white line).

![[edge_board1_3d.png]]
**Board 1 3D.**

![[edge_clearance_board1.gif]]
**GIF.** Closest Board 1 track to the edge (~1.7 mm, from the PCB file) vs the 0.2 mm JLC limit.

## How it works (3 layers of "how?")

- **How?** Routing and [[Depanelization|depanelling]] tolerances need margin.

  - **And how does that work?** ECSS: track to edge ≥ 0.7 mm, conductive pattern ≥ 0.25 mm; JLC: 0.2 mm.

    - **And how does that work?** [[Carrier v2]] AVDD_SEL was 0.47 mm from the edge ([[CV3 FND-02 Excitationreference AVDD_SEL is 109 mm long, 69 mm of it on|CV3 FND-02]]).

## Why it matters (3 layers of "why?")

- **Why?** Copper at the edge can be exposed or shorted by the case.

  - **But why?** Edge damage in handling can cut tracks.

    - **But why?** [[Geometry checks script|checks.py]] R1 enforces it on [[Carrier v3|the carrier]].

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Edge and hole distances (Table 14-1)]]

## Related
- [[Board outline]]
- [[Mounting holes]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
