---
aliases:
  - "thermoset"
  - "thermosets"
  - "thermoset composite"
  - "thermoset laminate"
  - "thermosetting"
tags:
  - concept
  - qa
  - material
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Rigid thermoset composite

> [!abstract] Definition
> A material made of reinforcing fibers held in a resin that cures into a permanent, chemically cross-linked network. Once cured it cannot be melted or reshaped. [[FR-4]] is one.

## On our boards

![[fr4_board1_3d.png]]
**Board 1 3D.** The board itself is a rigid thermoset composite: glass cloth in cured epoxy (FR-4).

![[thermoset_crosslink.gif]]
**GIF.** Curing ties the resin chains together with cross-links. After that, heating softens it a little but it never melts again.

## How it works (3 layers of "how?")

- **How?** Liquid or partly cured resin soaks the reinforcement (glass cloth, carbon fiber, paper).

  - **And how does that work?** Heat and pressure during the [[Cure cycle|cure cycle]] start a chemical reaction that ties the resin molecules into one network (cross-linking).

    - **And how does that work?** The fibers carry the load; the resin holds them in place and passes stress between them.

## Why it matters (3 layers of "why?")

- **Why?** Cross-linked resin does not melt in reflow, so a PCB keeps its shape at 250 °C. It softens above $T_g$ but does not flow.

  - **But why?** It is stiff and strong for its weight, and a good electrical insulator.

    - **But why?** But it is brittle: bent too far it cracks instead of bending permanently ([[FR-4 web fracture]], [[Crazing and measling]]).

## Where FR-4 fits
[[FR-4]] is the everyday example: woven glass cloth in an epoxy resin that is cross-linked in a [[Cure cycle|cure cycle]]. Its weak points are the resin: it softens above the [[Glass transition temperature|glass transition]], grows in thickness ([[Z-axis expansion]]), and cracks as [[FR-4 web fracture|web fractures]], [[Crazing and measling|crazing]] and [[Delamination|delamination]].

## Sources
- https://www.atlasfibre.com/designing-with-thermoset-composites/
- https://thegundcompany.com/materials/thermoset-rigid-composites/
- https://en.wikipedia.org/wiki/Thermoset_polymer_matrix
- https://www.instron.com/en/resources/blog/2014/april/thermoset-and-thermoplastic-composites-what-is-the-difference/

## Related
- [[Thermoplastics]]
- [[Cure cycle]]
- [[Composite resins and reinforcements]]
- [[FR-4]]
- [[Glass transition temperature]]
