---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# Fire current worst case calculation

> [!question] What this calculates
> The lowest fire current the [[LC1|launch controller]] can deliver while still allowed to fire: cold battery, at the abort threshold, highest loop that still reads PRESENT.

## Formula
$$I_{fire,worst} = \frac{V_{abort}}{R_{band,hi} + R_{meas} + R_{bat,cold} + R_{path,max}}$$

## Where it comes from
Ohm's law around the fire loop with every series resistance at its worst. The battery is modelled as an EMF with [[Battery sag|internal resistance]]; firmware aborts below 6.8 V, so the EMF can be no lower than that while firing is allowed. The [[Continuity sense|loop resistance]] can be at most the PRESENT band edge plus the measurement error.

## Worked example with our numbers
Ledger values: $V_{abort} = 6.8$ V, $R_{band,hi} = 2.6$ Ω, $R_{meas} = 0.068$ Ω, $R_{bat,cold} = 0.30$ Ω (assumed), $R_{path,max} = 0.152$ Ω (fuse 7.7 + switch 10 + key 20 + [[Key switch and ABORT|ABORT]] 20 + FET 20 + shunt 10 + PCB 20 + [[eFuse]] 45 mΩ).
$$I = \frac{6.8}{2.6+0.068+0.30+0.152} = \frac{6.8}{3.12} = 2.18\ \text{A}$$
Margin over [[All-fire and no-fire current|all-fire]] 2.0 A: $2.18/2.0 = 1.09$, i.e. **9 %**. At NOT READY (7.0 V) with the assumed real loop: 2.37 A (19 %).

## What it means
- This is why the PRESENT band's upper edge was lowered from 3.0 to 2.6 Ω.
- It rests on assumed [[igniter|initiator]] and cold-battery numbers: confirm with the real e-match.
- With a typical loop the eFuse limits at 4.3-5.3 A instead.

## Sources
- [[Berk launch controller paper design]]

## Figures
![[plot_fire_current_vs_loop.png]]

## Related
- [[All-fire and no-fire current]]
- [[igniter]]
- [[Continuity sense]]
- [[Battery sag]]
- [[Number ledger]]
- [[3S pack for the launch controller]]
