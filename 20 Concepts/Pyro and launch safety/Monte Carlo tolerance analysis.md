---
aliases:
  - "Monte Carlo"
  - "tolerance analysis"
  - "worst-case analysis"
tags:
  - analysis
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# Monte Carlo tolerance analysis

> [!abstract] Definition
> Estimating the spread of a circuit's output by simulating it thousands of times with each component value drawn randomly from its tolerance distribution.

## On our boards

![[mc_lc1_pcb.png]]
**LC1 PCB.** U6 (74HC4060) oscillator parts: their tolerances drive the spread.

![[mc_lc1_sch.png]]
**LC1 schematic.**

![[monte_carlo_count_time.gif]]
**GIF.** Random R, C, k and threshold draws (analysis/mc_timers.py): all 10 000 count times land between 8 s and 13 s.

## How it works (3 layers of "how?")

- **How?** Model the output as a function of component values (e.g. $T = 8192\,k R_t C_t$).

  - **And how does that work?** Draw each value from its distribution (uniform or normal within tolerance) for N = 10 000 trials.

    - **And how does that work?** Report min/max or percentiles, and compare with the hand worst-case corners.

## Why it matters (3 layers of "why?")

- **Why?** Pure worst-case stacking is pessimistic; Monte Carlo shows the realistic spread.

  - **But why?** The [[LC paper design]] uses both: Monte Carlo count timer 9.09-11.74 s and worst case 9.02-11.82 s (14 %); window 1.36-1.62 s vs 1.35-1.64 s (10 %).

    - **But why?** The design allowance (±20 % → 8.3-12.5 s, 1.2-1.8 s) is wider still, covering temperature and ageing not in the model.

## The math
$$\hat\mu = \frac1N\sum T_i,\quad \text{spread} = [\min T_i, \max T_i]$$ $N=10\,000$, $R_t = 57.6$ kΩ, $C_t = 10$ nF, $R_W = 2.15$ MΩ, $C_W = 1.0$ µF (E96 nearest values).

## How we used it
LC paper `analysis/mc_timers.py`.

## Figures
![[lcp_fig_mc.svg]]

## Related
- [[Ripple counter timer]]
- [[Fire window one-shot]]
- [[Number ledger]]
