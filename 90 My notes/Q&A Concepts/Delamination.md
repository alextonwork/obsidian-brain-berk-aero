---
aliases:
  - "delam"
  - "blistering"
  - "PCB blistering"
tags:
  - concept
  - qa
  - fab
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Delamination

> [!abstract] Definition
> Separation between the layers of a PCB (prepreg from core, or resin from copper), often visible as a blister.

## On our boards

![[fr4_board1_3d.png]]
**Board 1 3D.** The FR-4 layers that could separate if trapped moisture turns to steam during reflow.

![[delamination_blister.gif]]
**GIF.** Moisture in the resin turns to steam during reflow and pushes two layers apart into a blister.

## How it works (3 layers of "how?")

- **How?** Resin absorbs moisture from the air; in reflow that moisture turns to steam and pushes the layers apart.

  - **And how does that work?** Cracks, voids and [[FR-4 web fracture|web fractures]] give the steam somewhere to collect.

    - **And how does that work?** Every extra or hotter reflow cycle weakens the resin bond further.

## Why it matters (3 layers of "why?")

- **Why?** A blistered area can lift traces, crack via barrels and shift impedance.

  - **But why?** It often shows up only during soldering or rework, after the board passed inspection.

    - **But why?** Prevention: bake boards that have sat in humid air before reflow, stay inside the [[Thermal profile|thermal profile]], and use High-Tg laminate for boards that see many cycles.

## Sources
- https://www.aivon.com/blog/pcb-manufacturing/fr4-pcb-resin-void-causes-and-manufacturing-prevention/
- https://www.youtube.com/watch?v=M8XuY3RsIKI&t=275

## Related
- [[FR-4 web fracture]]
- [[Crazing and measling]]
- [[Thermal profile]]
- [[Glass transition temperature]]
- [[Cure cycle]]
