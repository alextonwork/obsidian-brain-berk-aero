---
aliases:
  - "cantilever"
  - "lever arm"
  - "cantilevered lever force"
  - "bending moment"
tags:
  - concept
  - qa
  - mechanical
  - math
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Cantilever lever force

> [!abstract] Definition
> A force applied at the free end of something held at one end (a cantilever) creates a bending moment that grows with the distance: $M = F L$. A connector at a board edge far from the nearest screw is a cantilever.

## On our boards

![[edge_conn_board1.png]]
**Board 1 render (r37).** J_PWR1/J_PWR2 (Molex Micro-Fit 3.0 power connectors) sit 7 mm from the top edge between MH1 and MH2 (M3 mounting holes): the plug force has a short lever to a screw.

![[edge_conn_lc1.png]]
**LC1 render (run 26).** The JST XH row on the right edge spans the 93 mm between H2 and H4 (M3 mounting holes); the middle connectors are furthest from a screw.

![[cantilever_moment.gif]]
**GIF.** Push at the free end, fixed at the support: the bending moment $M = F x$ grows toward the support.

## How it works (3 layers of "how?")

- **How?** The support (screw, clamp, clip) is the fixed end; the push is at the free end.

  - **And how does that work?** The moment, and so the bending, is greatest right at the support.

    - **And how does that work?** Doubling the distance doubles the moment for the same push.

## Why it matters (3 layers of "why?")

- **Why?** A modest plug-in force far from a screw becomes a large bending moment at the board near that screw.

  - **But why?** That is why connectors get a mounting hole nearby, and why boards should be held while plugging in.

    - **But why?** The same formula sizes [[Snap-fit enclosure|snap-fit clips]].

## The math
$$M = F L, \qquad \sigma = \frac{6 F L}{b\,t^2}, \qquad \delta = \frac{F L^3}{3 E I}$$ Example: 10 N plug force, 20 mm from the screw, on a 20 mm wide strip of 1.6 mm FR-4: $\sigma = \frac{6 \cdot 10 \cdot 0.02}{0.02 \cdot 0.0016^2} \approx 23$ MPa, strain $\varepsilon = \sigma/E \approx 23/20\,000 \approx 0.12\,\%$, close to the 0.16 % in the [[Board flex]] example.

## Related
- [[Edge connector]]
- [[Snap-fit enclosure]]
- [[PCB edge strain]]
- [[Board flex]]
- [[Standoff screws]]
