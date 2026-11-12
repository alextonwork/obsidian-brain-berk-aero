---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# 3S pack for the launch controller

> [!warning] Not chosen
> Use a three-cell (11.1 V nominal, 12.6 V full) Li-ion pack instead of 2S.

## Why we did not choose it
2S already gives a worst-case cold, low-battery fire current above the [[All-fire and no-fire current|all-fire]] budget (2.18 A vs 2.0 A). 3S roughly doubles [[eFuse]] dissipation in [[Current limiting|current limit]] (47 W vs 25 W at the low-loop corner) and needs a buck-boost charger instead of a simple 5 V [[BQ25886|boost charger]] ([[LCP D24 2S, not 3S|LCP D24]]).

## What we chose instead
2S1P 18650 ([[Li-ion 2S pack]]) with the BQ25886 boost charger.

## When it would be the right choice
Very long leads or multiple [[igniter|igniters]] in series, where 2S cannot reach all-fire current.

## Sources
- [[Berk launch controller paper design]]

## Related
- [[Li-ion 2S pack]]
- [[Fire current worst case calculation]]
- [[eFuse limit dissipation calculation]]
