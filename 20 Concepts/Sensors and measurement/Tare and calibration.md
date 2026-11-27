---
aliases:
  - "tare"
  - "calibration"
  - "zeroing"
  - "software zero"
tags:
  - calibration
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Tare and calibration

> [!abstract] Definition
> **Tare** subtracts the zero-load reading; **calibration** finds the slope (counts per newton) from known weights. Together: $F = (\text{counts} - \text{tare})/k$.

## On our boards

![[tare_carrier_pcb.png]]
**Carrier v3 PCB.** Load cell to ADS1220 #1: tare removes the cell and stand offset before a static fire.

![[tare_carrier_3d.png]]
**Carrier v3 3D.**

![[tare_load_cell.gif]]
**GIF.** $F=k\,(c-c_0)$: tare finds $c_0$, a known mass finds $k$.

## How it works (3 layers of "how?")

- **How?** Warm up 10-15 min so offsets stop drifting.

  - **And how does that work?** Record the zero reading and store it as the tare offset.

    - **And how does that work?** Hang known masses (bench: 100 g to 2 kg; planned kettlebells 5/10/20 kg) and fit a line; the slope is $k$.

## Why it matters (3 layers of "why?")

- **Why?** [[Load cell|Load cells]] have an arbitrary zero and a per-unit sensitivity.

  - **But why?** Linearity must be checked across the range actually used, not just at small loads.

    - **But why?** The [[LC1 UDP link|UDP]] header carries tare and counts/N, so [[LC1]] can display newtons, or counts if uncalibrated ($k=0$).

## The math
Least squares slope over $n$ points: $k = \frac{\sum (m_i - \bar m)(c_i - \bar c)}{\sum (m_i-\bar m)^2}$. Bench: $k \approx 20\,800$ counts/kg $= 2\,121$ counts/N ($g = 9.807$).

## How we used it
P2 thrust: slope ≈ 20,800 counts/kg, ~1 % linear 100 g-2 kg; kettlebell sign-off pending. Pressure: software zero; second point vs gauge pending.

## Figures
![[plot_load_cell.png]]

## Related
- [[Load cell]]
- [[Pressure transducer]]
- [[Load cell counts per kg derivation]]
- [[LC1 UDP link]]
