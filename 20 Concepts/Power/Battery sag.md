---
aliases:
  - "sag"
  - "internal resistance"
tags:
  - power
  - battery
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Battery sag

> [!abstract] Definition
> The drop in battery terminal voltage under load because of the cell's internal resistance: $V = V_{oc} - I R_{int}$, worse when cold.

## How it works (3 layers of "how?")

- **How?** Each cell has an internal resistance (LC ledger: 0.04-0.3 Ω for the pack, cold worst).

  - **And how does that work?** At fire current the terminal voltage drops.

    - **And how does that work?** Firmware thresholds (warn 7.4, not-ready 7.0, abort 6.8 V) are set on resting voltage with this in mind.

## Why it matters (3 layers of "why?")

- **Why?** The fire current is computed at the lowest voltage firing is still allowed (6.8 V, cold) — 2.18 A, 9 % above [[All-fire and no-fire current|all-fire]].

  - **But why?** During FIRE, battery checks are suspended because the pack sags by design ([[LCP D56 In FIRE only ABORT, key or charger abort; continuity and|LCP D56]]).

    - **But why?** The buck must still see ≥ 4.75 V at fire: 5.15 V, 0.40 V margin.

## The math
$$I_{fire} = \frac{V_{bat}}{R_{bat}+R_{path}+R_{loop}}$$

## Related
- [[Fire current worst case calculation]]
- [[Li-ion 2S pack]]
