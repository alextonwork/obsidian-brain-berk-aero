---
aliases:
  - "ECM"
  - "dendrites"
  - "dendritic growth"
tags:
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Electrochemical migration

> [!abstract] Definition
> **ECM**: metal ions dissolving at one conductor and depositing as dendrites toward another across a board *surface*, in the presence of moisture, bias and ionic contamination (often flux residue).

## On our boards

![[ecm_board1_pcb.png]]
**Board 1 PCB.** The 12 V armed pyro net (green) runs close to GND (magenta): the highest-voltage surface gap on the board.

![[ecm_board1_3d.png]]
**Board 1 3D.** Same area in the render.

![[ecm_dendrite_growth.gif]]
**GIF.** Dendrites grow from cathode to anode across a contaminated, damp surface and can bridge the gap.

## How it works (3 layers of "how?")

- **How?** Moisture plus ionic residue forms an electrolyte film.

  - **And how does that work?** Bias dissolves metal at the anode.

    - **And how does that work?** Ions plate out at the cathode as dendrites that grow back to the anode.

## Why it matters (3 layers of "why?")

- **Why?** Residual flux from [[Hand soldering|hand soldering]] is the main contaminant.

  - **But why?** Hence "clean flux with IPA after soldering" in the [[Board 1]] assembly rules.

    - **But why?** Outdoor use in a closed case in the sun makes condensation likely.

## Sources
- [[Sood Building reliable PCBs lessons learned]]

## Related
- [[Conductive anodic filament]]
- [[Hand soldering]]
- [[Metal whiskers]]
