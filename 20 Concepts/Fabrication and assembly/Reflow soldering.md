---
aliases:
  - "reflow"
  - "hot plate"
  - "hot-plate reflow"
tags:
  - assembly
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Reflow soldering

> [!abstract] Definition
> Melting pre-applied [[Solder paste stencil|solder paste]] on all [[Pad size|pads]] at once by heating the whole board through a temperature profile (preheat, soak, reflow peak, cool).

## On our boards

![[reflow_board1_pcb.png]]
**Board 1 PCB.** Reflowed parts with exposed pads: U8 (BQ25622) and U9 (TPS61088) need enough time above 217 °C for the big pad to melt.

![[reflow_board1_3d.png]]
**Board 1 3D.**

![[reflow_profile_sac305.gif]]
**GIF.** The oven ramps the whole board through preheat and soak to a short peak above the solder melting point.

## How it works (3 layers of "how?")

- **How?** Preheat evaporates solvents and activates flux.

  - **And how does that work?** Peak (about 240-250 °C for lead-free) melts the solder; surface tension self-aligns parts.

    - **And how does that work?** Controlled cooling forms the joints without thermal shock.

## Why it matters (3 layers of "why?")

- **Why?** Hot-plate reflow is how bro will assemble [[Board 1]].

  - **But why?** Too fast cooling or local heating cracks [[MLCC|MLCCs]] ([[MLCC cracking]]).

    - **But why?** So the [[Bring-up procedure|bring-up]] rules say preheat with the board, cool naturally (≤ 2-3 °C/s, no fan).

## How we used it
Board 1 FND-022 assembly rules.

## Sources
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
- [[ECSS-Q-ST-70-61C High reliability assembly]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-61C High reliability assembly#Lead-free soldering is out of scope]]

## Related
- [[Hand soldering]]
- [[MLCC cracking]]
- [[Solder paste stencil]]
- [[ECSS-Q-ST-70-61C High reliability assembly]]
