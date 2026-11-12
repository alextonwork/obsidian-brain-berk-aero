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

# eFuse limit dissipation calculation

> [!question] What this calculates
> How much power the [[TPS26636|high-side eFuse]] burns while it is current-limiting into a low-resistance loop or a short, and whether it survives.

## Formula
$$P_{lim} = (V_{in} - I_{lim}R_{ext})\,I_{lim},\qquad E = P_{lim}\,t_{win},\qquad R_{onset} = \frac{V_{full}}{I_{lim,min}} - R_{bat,min} - R_{path}$$

## Where it comes from
In [[Current limiting|current limit]] the [[eFuse]] becomes a constant-current source: whatever voltage the load doesn't take, the eFuse drops. Power = voltage across it × current. It limits only when the external loop is below the onset resistance; above it the current is set by the loop.

## Worked example with our numbers
$V_{full} = 8.4$ V, $I_{lim,min} = 4.26$ A, $R_{bat,min} = 0.04$ Ω, $R_{path} = 0.136$ Ω:
$$R_{onset} = 8.4/4.26 - 0.04 - 0.136 = 1.80\ \Omega$$
Lowest PRESENT loop (0.6 Ω minus error): the eFuse drops about 4.8 V → **25 W**; into a dead short **39 W**. Over the longest window (1.8 s): 46 J and 70 J. With $R_{th} = 41.7$ °C/W the die heads for [[Thermal shutdown|thermal shutdown]] (154 °C) and latches off, which is the intended end state for a loop that stays shorted. During a real ignition (1.3 ms at 20 W) the eFuse absorbs only 26 mJ.

## What it means
- Limiting is brief in normal use: the bridgewire burns in milliseconds.
- A 3S pack raises the low-loop corner to 47 W ([[3S pack for the launch controller]]).
- A 15 A eFuse would never limit, moving the stress to everything else ([[15 A eFuse that never limits]]).

## Sources
- [[TI TPS2663x eFuse datasheet]]
- [[Berk launch controller paper design]]

## Figures
![[plot_fire_current_vs_loop.png]]

## Related
- [[eFuse]]
- [[TPS26636]]
- [[Thermal shutdown]]
- [[Junction temperature]]
