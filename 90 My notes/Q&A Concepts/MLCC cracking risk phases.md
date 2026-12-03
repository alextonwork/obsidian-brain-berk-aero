---
aliases:
  - "where MLCC cracking is most likely to happen"
  - "MLCC crack risk"
  - "MLCC crack risk phases"
tags:
  - concept
  - qa
  - reliability
  - component
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# MLCC cracking risk phases

> [!abstract] Definition
> Where in a board's life MLCCs are most likely to crack, from highest to lowest risk: assembly, rework and integration; launch vibration and pyroshock; and thermal cycling.

## On our boards

![[edge_strain_board1.png]]
**Board 1 render (r37).** The 1206 MLCCs with their distance from the nearest edge.

![[mlcc_risk_phases.gif]]
**GIF.** Relative share of MLCC cracks by life phase (illustrative): most are made during assembly, rework and integration.

## How it works (3 layers of "how?")

- **How?** **Assembly, rework and integration (highest risk).** Depaneling, hand-soldering touch-ups (local thermal shock from the iron), screwing the board into a chassis, mating connectors, test fixtures and handling all bend or shock the board.

  - **And how does that work?** **Launch vibration and pyroshock (operational risk).** The board resonates; heavy parts rock and flex it; [[Pyroshock|pyroshock]] slams small brittle parts; existing cracks grow.

    - **And how does that work?** **Thermal cycling.** Ceramic (~10 ppm/°C), solder and FR-4 (~14-17 ppm/°C in-plane) expand by different amounts, so every cycle works the joints and the chip a little and slowly grows small cracks.

## Why it matters (3 layers of "why?")

- **Why?** Most cracks are made on the ground and only show up in flight: [[Latent failure|latent failures]].

  - **But why?** So the biggest gains are in handling and assembly rules, not in flight design alone.

    - **But why?** Each phase has its own fixes ([[Avionics MLCC crack mitigation]]).

## How we used it
[[Board 1]] rules map onto the phases: no MLCC 1210 or larger, iron on the pad and no prying (assembly); preheat and natural cooling (thermal shock); the 1206 MLCCs, C47 (10 µF 25 V X5R capacitor) and C17-C19, C27, C29 (22 µF X5R capacitors), are the ones to watch.

## Related
- [[MLCC cracking]]
- [[Latent failure]]
- [[Pyroshock]]
- [[Avionics MLCC crack mitigation]]
- [[Board flex]]
- [[Thermal profile]]
- [[Solder joint fatigue]]
