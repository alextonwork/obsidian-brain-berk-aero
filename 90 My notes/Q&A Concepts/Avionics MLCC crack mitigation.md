---
aliases:
  - "how avionics designs mitigate in-flight cracking"
  - "MLCC crack mitigation"
  - "in-flight MLCC cracking"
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

# Avionics MLCC crack mitigation

> [!abstract] Definition
> The standard set of measures flight hardware uses so MLCCs do not crack in flight, or so a crack is harmless if it happens.

## On our boards

![[mlcc_mitigation_layers.gif]]
**GIF.** Layers of defence: each one stops some of the cracks that get past the layer before.

## How it works (3 layers of "how?")

- **How?** **Soft-termination (flex-term) MLCCs** absorb board bending in the end caps ([[Flexible-termination MLCC]]).

  - **And how does that work?** **Fail-open / floating-electrode MLCCs** fail open instead of short ([[Floating-electrode MLCC]]); **[[PCB stiffening]]** keeps the board from bending in the first place.

    - **And how does that work?** **No hand-soldering touch-ups** on MLCCs: a soldering iron is a local thermal shock, so rework is done with controlled reflow or hot air and preheat, or the part is replaced.

## Why it matters (3 layers of "why?")

- **Why?** Most cracks are made during assembly and handling ([[MLCC cracking risk phases]]) and are [[Latent failure|latent]], so screening alone cannot catch them.

  - **But why?** Layering the fixes means one slip does not cause a short.

    - **But why?** Small case sizes, careful placement ([[MLCC placement for board flex]]), [[Staking|staking]] and a controlled [[Thermal profile|thermal profile]] complete the set.

## How we used it
[[Board 1]] already uses: no MLCC 1210 or larger, placement away from edges, and soldering rules. Candidates to add: flex-term or floating-electrode parts for C47 (10 µF 25 V X5R capacitor, 1206) on the armed 12 V pyro net, and a centre support.

## Example: an MLCC flex crack written as an FMEA row
See [[FMEA]] for the method.

| Item | Failure mode | Cause | Effect | Detection | Mitigation |
|---|---|---|---|---|---|
| C47 (10 µF 25 V X5R capacitor, 1206) on the armed 12 V pyro net | Flex crack → short | Board bent in assembly, screwing down or plugging in; iron touch-up | Short across the armed pyro supply; heat, possible fire | Often none at test ([[Latent failure]]) | Placement away from edges, flex-term or floating-electrode part, no iron touch-ups |
| Any 1206 MLCC near an edge | Flex crack → open | Same | Lost decoupling; more ripple | Ripple or brown-out under load | Same |

## Related
- [[Flexible-termination MLCC]]
- [[Floating-electrode MLCC]]
- [[PCB stiffening]]
- [[MLCC cracking risk phases]]
- [[MLCC placement for board flex]]
- [[Latent failure]]
- [[FMEA]]
