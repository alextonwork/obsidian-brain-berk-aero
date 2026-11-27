---
aliases:
  - "pulse rating"
  - "pulse curve"
  - "pulse withstanding"
tags:
  - component
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Pulse power rating

> [!abstract] Definition
> How much power a resistor can take for a **short** pulse, given as a curve of power (or energy) against pulse width. For short pulses the element has no time to heat the substrate, so it can take many times its steady rating, but only up to the point where the thin film itself overheats.

## On our boards

![[pulse_board1_pcb.png]]
**Board 1 PCB.** Channel 2 limiter pair: ~16.8 W each for 50 ms, ~2.3× margin (DEC-001).

![[pulse_board1_sch.png]]
**Board 1 schematic.**

![[pulse_board1_3d.png]]
**Board 1 3D.**

![[pulse_power_rating.gif]]
**GIF.** Short pulses may exceed the continuous rating by a lot; the allowed power falls as the pulse gets longer.

## How it works (3 layers of "how?")

- **How?** For very short pulses the limit is energy into the resistive element's own heat capacity (adiabatic).

  - **And how does that work?** For long pulses it approaches the steady power rating (heat flowing out through the terminals).

    - **And how does that work?** In between the curve is roughly a straight line on log-log axes.

## Why it matters (3 layers of "why?")

- **Why?** A pyro pulse is 10-1000 ms at tens of watts: firmly in the pulse regime.

  - **But why?** Reading the curve wrongly by a factor of two decides whether a part survives.

    - **But why?** [[Board 1]]'s single 2.2 Ω choice failed this check; the parallel pair passes with 2.3× margin.

## The math
[[Pyro current limiting resistor|CRM2512]] (≥1 Ω) read from the datasheet curve: about 90 W at 10 ms, 27 W at 100 ms, 39 W at 50 ms. Log-log interpolation: $P(t) = P_1 (t/t_1)^{\log(P_2/P_1)/\log(t_2/t_1)}$, exponent $= \log(27/90)/\log(10) = -0.52$, so $P(50) = 90 \times 5^{-0.52} \approx 39$ W.

## Figures
![[plot_pulse_resistor.png]]

## Related
- [[Pyro current limiting resistor]]
- [[Derating]]
