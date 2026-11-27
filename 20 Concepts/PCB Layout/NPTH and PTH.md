---
aliases:
  - "NPTH"
  - "PTH"
  - "plated through-hole"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# NPTH and PTH

> [!abstract] Definition
> **PTH**: plated through-hole (copper barrel, electrical). **NPTH**: non-plated through-hole (mechanical only).

## On our boards

![[npth_carrier_pcb.png]]
**Carrier v3 PCB.** J8 (load-cell terminal) uses plated through holes, soldered on both sides.

![[npth_carrier_3d.png]]
**Carrier v3 3D.**

![[npth_board1_pcb.png]]
**Board 1 PCB.** MH3 (M3 hole) is NPTH: no copper ring, drilled in a separate NPTH file.

![[npth_board1_3d.png]]
**Board 1 3D.**

![[npth_vs_pth.gif]]
**GIF.** PTH holes are copper-plated and connect layers; NPTH are plain mechanical holes.

## How it works (3 layers of "how?")

- **How?** They come in separate [[Drill file|drill files]].

  - **And how does that work?** NPTH used for mounting, strain-relief and alignment holes.

    - **And how does that work?** PTH for leads, [[Via|vias]], plated [[Mounting holes|mounting holes]].

## Why it matters (3 layers of "why?")

- **Why?** A hole in the wrong file is mis-made.

  - **But why?** [[Board 1]] off-board holes were NPTH ([[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1|B1 FND-024]]).

    - **But why?** Carrier H3 changed from NPTH to plated to carry CHASSIS.

## Related
- [[Drill file]]
- [[Board outline]]
- [[Via]]
