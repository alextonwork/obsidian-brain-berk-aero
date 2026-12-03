---
aliases:
  - "reflow profile"
  - "reflow thermal profile"
  - "soak zone"
  - "time above liquidus"
  - "TAL"
tags:
  - concept
  - qa
  - assembly
  - process
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Thermal profile

> [!abstract] Definition
> The temperature-versus-time curve a board goes through in reflow: preheat, soak, reflow (peak) and cooling.

## On our boards

![[reflow_board1_3d.png]]
**Board 1 3D.** The board that will be hot-plate reflowed; its 1206 MLCCs are the parts most sensitive to ramp and cooling rates.

![[thermal_profile.gif]]
**GIF.** A lead-free reflow profile: ramp, soak, reflow peak above 217 °C, then a controlled cool. The red bands are where too fast a ramp or cool cracks MLCCs.

## How it works (3 layers of "how?")

- **How?** Preheat ramps at about 1-3 °C/s so parts and board heat evenly.

  - **And how does that work?** Soak (roughly 150-200 °C) evens out temperature across big and small parts and activates the flux.

    - **And how does that work?** Reflow peaks about 20-40 °C above the solder melting point (SAC305 melts at 217 °C, peak about 240-250 °C) for roughly 45-90 s above melting, then the board cools at a few °C/s at most.

## Why it matters (3 layers of "why?")

- **Why?** Ramping or cooling too fast cracks MLCCs by thermal shock ([[MLCC cracking]]) and stresses the laminate.

  - **But why?** Too hot or too long keeps the board above $T_g$ longer: more [[Z-axis expansion]] and [[Delamination]] risk.

    - **But why?** Too cool or too short gives dull, grainy, weak joints.

## How we used it
[[Board 1]] hot-plate assembly rules: preheat with the board, cool naturally at 2-3 °C/s or slower, no fan ([[Reflow soldering]]).

## Related
- [[Reflow soldering]]
- [[Hand soldering]]
- [[MLCC cracking]]
- [[Glass transition temperature]]
- [[Delamination]]
