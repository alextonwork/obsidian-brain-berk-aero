---
aliases:
  - "Isat"
  - "saturation current"
tags:
  - power
  - magnetics
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Inductor saturation

> [!abstract] Definition
> When the current through an inductor gets so high that its [[Prepreg and core|core]] cannot store more magnetic flux, its inductance collapses and current rises very steeply.

## How it works (3 layers of "how?")

- **How?** The core material has a maximum flux density $B_{sat}$.

  - **And how does that work?** Flux is proportional to current ($\Phi = L i / N$); past $I_{sat}$ the permeability falls.

    - **And how does that work?** With less L, $di/dt = V/L$ explodes and the current jumps to the IC [[Current limiting|current limit]].

## Why it matters (3 layers of "why?")

- **Why?** Saturation in normal operation means huge current spikes and heat.

  - **But why?** The inductor must have $I_{sat}$ above the worst-case peak current.

    - **But why?** [[Board 1]]: [[XAL4020-102]] $I_{sat}$ 8.7 A > 6.7 A worst-case peak, but < 9.4-10.5 A max IC limit, which only matters in a short. [[LC1]]: MDMK4040T1R0MM 5.0 A vs the [[BQ25886]] need of ≥4 A ([[LC1 FND-006 L1 (1 uH MD-4040) saturation current vs BQ25886 peak switch|LC1 FND-006]]).

## The math
$$I_{peak} = I_{in,avg} + \frac{\Delta i_L}{2} < I_{sat}$$

## Figures
![[plot_boost_current.png]]

## Related
- [[Boost converter]]
- [[Current limiting]]
