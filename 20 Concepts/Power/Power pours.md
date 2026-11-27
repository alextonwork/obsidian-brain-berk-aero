---
aliases:
  - "power pour"
  - "pour band"
tags:
  - layout
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Power pours

> [!abstract] Definition
> Wide copper areas ([[Copper pour|zones]]) used for power nets instead of traces, to carry amps with little drop and heat.

## On our boards

![[ppour_board1_pcb.png]]
**Board 1 PCB.** 5V_SYS (green) and VSYS (magenta) are copper pours on F.Cu/B.Cu around U9 (TPS61088), not thin tracks.

![[ppour_board1_3d.png]]
**Board 1 3D.**

![[pour_vs_track_resistance.gif]]
**GIF.** $R=R_\square\,L/w$ with $R_\square\approx0.5$ mΩ for 1 oz: width is everything at amps.

## How it works (3 layers of "how?")

- **How?** A zone fills a region with copper connected to one net.

  - **And how does that work?** Width can be many mm, cutting R and inductance.

    - **And how does that work?** [[Via]] arrays connect pours between layers (SLVA773: about [[Vias per amp|one via per amp]]).

## Why it matters (3 layers of "why?")

- **Why?** The [[Autorouter blind spots|autorouter]] widened power traces only to 0.5 mm.

  - **But why?** REV-B replaced them with 4 pours including a 6 mm B.Cu band; 5V_SYS has 49 vias for 3.1 A.

    - **But why?** Pours on the [[Hot loop|hot loops]] also keep them short and flat.

## Related
- [[IR drop]]
- [[Copper pour]]
- [[Vias per amp]]
