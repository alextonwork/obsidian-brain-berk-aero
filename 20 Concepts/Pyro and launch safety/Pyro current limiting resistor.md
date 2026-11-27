---
aliases:
  - "R_PYRO"
  - "pyro limiter"
  - "limiter resistor"
  - "CRM2512"
  - "CRM2512-JW-4R7ELF"
  - "pyro limiter resistor"
tags:
  - pyro
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Pyro current limiting resistor

> [!abstract] Definition
> A series resistor in a [[Pyro channel|pyro channel]] that sets the fire current and limits it if the [[igniter]] or wiring is shorted. On [[Board 1]] it is **2× Bourns CRM2512-JW-4R7ELF in parallel per channel (2.35 Ω)**.

## On our boards

![[plim_board1_pcb.png]]
**Board 1 PCB.** PYRO1_HI (green): the parallel limiter pair feeds J_PYRO1 (DEC-001, 2.35 Ω per channel).

![[plim_board1_sch.png]]
**Board 1 schematic.**

![[plim_board1_3d.png]]
**Board 1 3D.**

![[pyro_limiter_short_current.gif]]
**GIF.** $I=V/(R_{lim}+R_{load})$: the resistor sets the fire current and bounds the short-circuit current.

## How it works (3 layers of "how?")

- **How?** It turns the pyro pack's low impedance into a defined current source: $I \approx V/R$.

  - **And how does that work?** During the pulse it absorbs most of the energy, $I^2 R t$, far more than its steady 2 W rating, so what matters is its **pulse rating curve** (power vs pulse width).

    - **And how does that work?** Two parts in parallel split the power: each takes 16.8 W for the pulse, about 2.3× margin against the CRM2512 curve at 50 ms.

## Why it matters (3 layers of "why?")

- **Why?** A single 2.2 Ω part at 34 W for 50 ms has about 12 % margin on the CRM2512 curve (about 39 W at 50 ms read off the log scale) and fails outright as a CRCW-HP ([[B1 DEC-001 The pyro limiter is 2x Bourns CRM2512-JW-4R7ELF in parallel|DEC-001]]).

  - **But why?** The alternative was one part and a 20 ms firmware limit (about 63 W allowed, 1.8× margin), but that relies on firmware and on the e-match firing in 20 ms.

    - **But why?** Its heat (34-38 W while firing) is why it had to move out of the sensor area ([[B1 FND-005 Pyro limiter 7 mm from baro, 10.6 mm from mag|FND-005]]).

## The math
$$P = \frac{V^2 R}{(R+R_m)^2}\ \text{per channel},\qquad P_{each} = P/2$$ With 13 V, $R=2.35$ Ω, $R_m \approx 1$ Ω: $I = 3.88$ A, $P = 35.4$ W, $P_{each} = 17.7$ W (the audit used 16.8 W). See [[Pulse power rating]].

## How we used it
Board 1 DEC-001 (PYRO-002, PYRO-003). Stock on Digi-Key not readable (JavaScript); check when ordering.

## Sources
- [[Bourns CRM2512 datasheet]]

## Figures
![[plot_pulse_resistor.png]]

## Related
- [[Pyro channel]]
- [[Pulse power rating]]
- [[Derating]]
