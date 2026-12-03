---
aliases:
  - "snap-fit"
  - "snap fit"
  - "plastic enclosure clips"
  - "enclosure clips"
  - "snap clips"
  - "snap-fit clip"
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

# Snap-fit enclosure

> [!abstract] Definition
> A plastic enclosure whose halves (or the PCB itself) are held by flexible plastic hooks (clips) that bend aside during assembly and snap back behind a ledge.

## On our boards

![[edge_strain_board1.png]]
**Board 1 render (r37).** If clips held Board 1 at its edges, they would load the red edge band, where C47 (10 µF 25 V X5R capacitor, 1206) sits 6.4 mm in.

![[snap_fit_clip.gif]]
**GIF.** A snap-fit clip bends aside as the lid goes on, then springs back behind the ledge. Strain $\varepsilon = \tfrac{3}{2}\,y t/L^2$.

## How it works (3 layers of "how?")

- **How?** Each clip is a small [[Cantilever lever force|cantilever]] beam with a hook on the end.

  - **And how does that work?** Pushing the parts together bends the beam until the hook passes the ledge, then it springs back and locks.

    - **And how does that work?** Strain in the beam sets whether the clip survives: too short or too thick and it cracks.

## Why it matters (3 layers of "why?")

- **Why?** Clips that grab the PCB edge, or a board forced into place, load the board edge ([[PCB edge strain]]).

  - **But why?** Plastic clips creep and loosen over time and in heat ([[Thermoplastics]]), so the board can rattle and flex in vibration.

    - **But why?** Better: clip the enclosure halves together, and hold the board on screws or in slots and ribs.

## The math
Max strain in a straight cantilever snap of length $L$, thickness $t$, deflection $y$: $$\varepsilon = \frac{3}{2}\frac{y\,t}{L^2}$$ Keep $\varepsilon$ under the plastic's allowed strain (a few % for PLA/ABS); a longer or thinner beam gives less strain for the same hook.

## Related
- [[Cantilever lever force]]
- [[Thermoplastics]]
- [[Flexible 3D-printed chassis]]
- [[Edge connector]]
- [[PCB edge strain]]
