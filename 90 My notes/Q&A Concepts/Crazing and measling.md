---
aliases:
  - "crazing"
  - "resin cracking"
  - "resin crazing"
  - "measling"
  - "measles"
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

# Crazing and measling

> [!abstract] Definition
> Internal separations in [[FR-4]] at the glass weave. **Measling**: separate white spots where the glass threads cross. **Crazing** (resin cracking): those spots joined into connected cracks that follow the weave.

## On our boards

![[fr4_board1_pcb.png]]
**Board 1 PCB.** 4-layer, 1.6 mm FR-4. Crazing would show as a white cross-hatch under the solder mask, following the glass weave.

![[crazing_measling.gif]]
**GIF.** Measling: separate white spots at weave crossings. Crazing: the spots link up along the weave into connected cracks.

## How it works (3 layers of "how?")

- **How?** Resin and glass expand by different amounts, so heat, moisture or bending can break the bond at the weave crossings.

  - **And how does that work?** Separate breaks are measles. Once they link into a network they are crazing.

    - **And how does that work?** Both show as white spots or a white cross-hatch under the surface, in the pattern of the glass cloth.

## Why it matters (3 layers of "why?")

- **Why?** IPC-A-600 and IPC-6012 generally accept measling as cosmetic, but reject crazing that bridges between conductors.

  - **But why?** Connected crazing is a ready-made path for [[Conductive anodic filament|CAF]] between conductors at different voltages.

    - **But why?** Either one tells you the board saw too much heat or stress: rework, extra reflows or flexing.

## How it fails if done wrong
Crazing that bridges two nets at different voltages can grow a CAF short months later.

## Sources
- https://www.protoexpress.com/blog/why-fr4-material-in-pcb-fabrication/
- https://jlcpcb.com/blog/fr4-pcb-guide-material-specs-usage-tips

## Related
- [[FR-4 web fracture]]
- [[FR-4]]
- [[Conductive anodic filament]]
- [[Delamination]]
- [[Glass transition temperature]]
