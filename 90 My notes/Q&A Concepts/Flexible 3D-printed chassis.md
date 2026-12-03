---
aliases:
  - "3D-printed enclosure"
  - "printed chassis"
  - "flexible chassis"
  - "3D printed chassis"
  - "why flexible chassis causes trouble"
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

# Flexible 3D-printed chassis

> [!abstract] Definition
> An enclosure or mounting frame printed in [[Thermoplastics|thermoplastic]] (PLA, PETG, ABS). It is far less stiff than metal and slowly creeps, so the board's mounting points can move and bend it.

## On our boards

![[mount_board1.png]]
**Board 1 render (r37).** Four corner holes over a 133 mm span: on a printed frame, any boss height error bends the board along that span.

![[printed_chassis_creep.gif]]
**GIF.** A printed frame warps and creeps under screw load over time; the board screwed to it bends with it.

## How it works (3 layers of "how?")

- **How?** Printed plastic is roughly 10-20× less stiff than aluminium (PLA ~3.5 GPa vs 69 GPa), and weaker still between printed layers.

  - **And how does that work?** Screws into plastic slowly lose tightness as the plastic creeps, and heat (sun, a hot regulator) softens it near its glass transition.

    - **And how does that work?** Printed parts are rarely perfectly flat: warping during printing leaves the mounting bosses at different heights.

## Why it matters (3 layers of "why?")

- **Why?** When the bosses are out of plane, tightening the screws bends the board ([[Board flex]]).

  - **But why?** A flexing frame passes its own bending straight into the board during handling, drops and vibration instead of shielding it.

    - **But why?** Fixes: [[Heat-set brass insert|heat-set inserts]], thicker ribbed bosses, printing the mounting face flat on the bed, mounting the board to a stiff sub-plate (aluminium or G-10) that floats in the print, or soft grommets so the board is isolated.

## Related
- [[Thermoplastics]]
- [[Rigid chassis]]
- [[Heat-set brass insert]]
- [[Mounting a board in a rigid chassis]]
- [[Board flex]]
- [[Snap-fit enclosure]]
