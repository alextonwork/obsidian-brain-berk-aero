---
aliases:
  - "strain gauges"
  - "gauge factor"
tags:
  - sensor
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Strain gauge

> [!abstract] Definition
> A resistive foil sensor whose resistance changes in proportion to strain: $\Delta R / R = GF\,\varepsilon$.

## How it works (3 layers of "how?")

- **How?** Foil is etched in a long zig-zag so most of its length lies along the strain axis.

  - **And how does that work?** Stretching lengthens and narrows the conductor; resistance rises.

    - **And how does that work?** Because $\Delta R/R$ is only about $10^{-3}$ at full load, it must be read in a bridge.

## Why it matters (3 layers of "why?")

- **Why?** It is the cheapest, most linear way to measure force.

  - **But why?** Its tiny signal is why the [[Load cell|load cell]] needs a 24-bit ADC.

    - **But why?** It is also a temperature sensor by accident, which is why four matched gauges in a bridge cancel temperature drift.

## The math
$$\frac{\Delta R}{R} = GF\cdot\varepsilon,\quad GF\approx 2$$ At $\varepsilon = 500\,\mu\varepsilon$: $\Delta R/R = 10^{-3}$, so a 350 Ω gauge changes by 0.35 Ω.

## Related
- [[Load cell]]
- [[Wheatstone bridge]]
