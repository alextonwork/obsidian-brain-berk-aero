---
aliases:
  - "pyrotechnic shock"
  - "pyro shock"
  - "separation shock"
tags:
  - concept
  - qa
  - mechanical
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Pyroshock

> [!abstract] Definition
> The short, very sharp, high-frequency shock that runs through a vehicle's structure when pyrotechnic devices fire (separation bolts, ejection charges). It lasts only milliseconds.

## On our boards

![[pyro_channel_board1.gif]]
**Board 1 pyro channel (existing vault GIF).** The charges these channels fire are the pyroshock source.

![[pyroshock_wave.gif]]
**GIF.** A pyroshock: a sharp, high-frequency burst that dies away in milliseconds (shape illustrative).

## How it works (3 layers of "how?")

- **How?** A pyro event rings the structure at thousands of hertz, often at hundreds to thousands of g.

  - **And how does that work?** It dies away with distance and at every bolted joint.

    - **And how does that work?** Unlike slow vibration, it barely moves heavy parts but strongly shakes small, stiff, brittle ones.

## Why it matters (3 layers of "why?")

- **Why?** Brittle parts like MLCCs and crystals can crack, and already-cracked caps ([[Latent failure|latent damage]]) can be finished off.

  - **But why?** Solder joints of heavy parts take a sharp jolt.

    - **But why?** Mitigation: distance and joints between the charge and the avionics, isolators, small MLCC case sizes, flex-term parts, and staking.

## How we used it
[[Board 1]] fires its own [[Pyro channel|pyro channels]] for recovery, so the shock from those charges reaches the avionics bay.

## Related
- [[MLCC cracking risk phases]]
- [[Avionics MLCC crack mitigation]]
- [[Pyro channel]]
- [[Latent failure]]
- [[Staking]]
