---
aliases:
  - "finish"
  - "surface finishes"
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

# Surface finish

> [!abstract] Definition
> The coating on exposed copper [[Pad size|pads]] that protects them until soldering. Options here: **[[HASL]]** (lead-free hot-air solder level, JLC default) and **[[ENIG]]** (electroless nickel, immersion gold). [[Board 1]] chose ENIG (bro's call, logged).

## On our boards

![[finish_carrier_pcb.png]]
**Carrier v3 PCB.** Carrier v3 uses leaded HASL (coarse 2.54 mm pitch); Board 1 uses ENIG for fine-pitch parts.

![[finish_carrier_3d.png]]
**Carrier v3 3D.**

![[finish_board1_pcb.png]]
**Board 1 PCB.** U4 (BMP581, 2 x 2 mm LGA) wants flat ENIG pads.

![[finish_board1_3d.png]]
**Board 1 3D.**

![[surface_finish_thickness.gif]]
**GIF.** Relative coating thickness of the three finishes (typical values).

## How it works (3 layers of "how?")

- **How?** HASL dips the board in solder and blows off the excess: cheap, robust, but leaves uneven domes.

  - **And how does that work?** ENIG plates nickel (the solderable barrier) then a thin gold layer that keeps it from oxidising; it is flat.

    - **And how does that work?** The gold dissolves into the solder; the joint forms on the nickel.

## Why it matters (3 layers of "why?")

- **Why?** Uneven HASL domes on fine-pitch [[Package types|LGA]]/QFN pads ([[IMU|BMI088]], [[Barometer|BMP581]], MMC5983, [[BQ25622]], [[TPS61088]]) under a stencil cause opens and tilts ([[B1 FND-021 Surface finish not chosen; JLC default is lead-free HASL|FND-021]]).

  - **But why?** ENIG's risk is "black pad": corroded nickel from a bad plating bath makes brittle joints ([[Black pad]]).

    - **But why?** Sood's reliability papers frame this trade; the flat finish won for a sensor-dense board.

## How we used it
Board 1: ENIG. [[Carrier v3]]: through-hole [[Hand soldering|hand assembly]], HASL fine.

## Sources
- [[Sood Building reliable PCBs lessons learned]]
- [[Sood PCB quality metrics that drive reliability]]

## Related
- [[ENIG]]
- [[HASL]]
- [[Black pad]]
- [[Solder paste stencil]]
