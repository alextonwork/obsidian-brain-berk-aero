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

## Related
- [[Hand soldering]]
- [[MLCC cracking]]
- [[Solder paste stencil]]
