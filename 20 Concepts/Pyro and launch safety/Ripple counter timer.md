---
aliases:
  - "CD74HC4060"
  - "74HC4060"
  - "4060 counter"
  - "Q14"
tags:
  - logic
  - timing
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Ripple counter timer

> [!abstract] Definition
> A long, repeatable delay made from an RC oscillator and a binary counter: the counter divides the oscillator by $2^{n}$, so a fast, small-capacitor oscillator makes a seconds-long time. [[LC1]] uses a CD74HC4060 (14 stages), taking Q14 (÷8192 to first rise).

## On our boards

![[ripple_lc1_pcb.png]]
**LC1 PCB.** U6 (74HC4060) with its Rt (57.6 kΩ) and Ct (10 nF C0G) oscillator.

![[ripple_lc1_sch.png]]
**LC1 schematic.** Q14 = COUNT_OK; D7 stops the oscillator once it is high.

![[ripple_counter_4060.gif]]
**GIF.** Each stage halves the frequency; a 790 Hz RC oscillator gives ~10.4 s at Q14.

## How it works (3 layers of "how?")

- **How?** The 4060's internal inverters plus external $R_t$, $C_t$ form an oscillator with $f \approx 1/(k R_t C_t)$, $k \approx 2.2$.

  - **And how does that work?** Each stage halves the frequency; Q14 first rises after $2^{13} = 8192$ cycles.

    - **And how does that work?** MR (master reset) is tied to RELEASED, so any release resets the count to zero instantly; a diode from Q14 to the oscillator node stops the oscillator once Q14 is high, latching it (D50).

## Why it matters (3 layers of "why?")

- **Why?** A pure RC delay of 10 s needs a huge capacitor and a high-impedance node that leakage would ruin; a counter needs only 10 nF.

  - **But why?** The time is set by a ratio of cycles, so it tolerates threshold drift better than a single comparator.

    - **But why?** Without the latch, Q14 would fall again after $2 \times T_{count}$ (16.6 s minimum), which would drop [[Hardware sequencer|COUNT_OK]] mid-sequence.

## The math
$$T_{count} = \frac{2^{13}}{f} = 8192\,k\,R_t C_t = 8192 \times 2.2 \times 57.6\,\text{k}\Omega \times 10\,\text{nF} \approx 10.4\ \text{s}$$
With the ±20 % design allowance: 8.3 to 12.5 s. Monte Carlo (10 000 runs, tolerances only): 9.09-11.74 s ([[Monte Carlo tolerance analysis]]).

## How we used it
[[LC paper design]] COUNT_OK; LC1 same.

## Figures
![[anim_4060_counter.gif]]

## Related
- [[Hardware sequencer]]
- [[Monte Carlo tolerance analysis]]
- [[Dead-man LAUNCH button]]
