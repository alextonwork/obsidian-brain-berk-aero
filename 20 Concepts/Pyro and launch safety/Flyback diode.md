---
aliases:
  - "flyback Schottky"
  - "freewheel diode"
  - "catch diode"
tags:
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Flyback diode

> [!abstract] Definition
> A diode across an inductive load (or from a [[Switch node|switch node]] back to the supply) that gives the inductor's current somewhere to go when the switch opens, clamping the voltage spike.

## How it works (3 layers of "how?")

- **How?** Current in an inductance cannot stop instantly: $V = L\,di/dt$.

  - **And how does that work?** When the FET opens (or the match burns open), the drain flies up until something conducts.

    - **And how does that work?** The [[Schottky diode|Schottky]] from PYRO_x_LO to the rail conducts first and clamps the drain at rail + about 0.4 V.

## Why it matters (3 layers of "why?")

- **Why?** The [[MOSFET|AO3400A]] has no avalanche rating, so it must never be driven into breakdown.

  - **But why?** Metres of match leads are an inductance of several µH.

    - **But why?** The [[TVS diode|TVS]] (D1) only protects the supply rail, not the drain.

## The math
Lead inductance $\approx 1\,\mu$H/m for a loose pair. At 4 A interrupted in 1 µs: $V = L\,di/dt = 2\,\mu\text{H}\times 4\,\text{A}/1\,\mu\text{s} = 8$ V above the rail, and much more for faster interruption.

## How we used it
[[Board 1]] D3/D4 (SS14-class, SMA) added in rev B ([[B1 FND-009 Pyro low side thin copper, no Schottkys|FND-009]]).

## Related
- [[Pyro channel]]
- [[Schottky diode]]
- [[TVS diode]]
- [[MOSFET]]
