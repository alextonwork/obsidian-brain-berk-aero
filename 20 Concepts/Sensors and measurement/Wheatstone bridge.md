---
aliases:
  - "bridge"
  - "bridge circuit"
tags:
  - analog
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Wheatstone bridge

> [!abstract] Definition
> Four resistors in a diamond, excited across one diagonal and read across the other. When balanced the output is zero; any small change in one arm gives an output proportional to the change.

## How it works (3 layers of "how?")

- **How?** Two voltage dividers share the excitation.

  - **And how does that work?** The output is the difference between the two divider midpoints, so only the *imbalance* appears.

    - **And how does that work?** Both midpoints sit near $V_{ex}/2$, which is a large common-mode the ADC must reject ([[Common-mode voltage]]).

## Why it matters (3 layers of "why?")

- **Why?** Measuring a 0.1 % change directly would need impossible absolute accuracy; a bridge cancels the 99.9 %.

  - **But why?** It also cancels effects common to all arms, like temperature.

    - **But why?** [[Ratiometric measurement|Ratiometric]] reading then cancels the excitation voltage too.

## The math
$$V_{out} = V_{ex}\left(\frac{R_3}{R_3+R_4} - \frac{R_2}{R_1+R_2}\right)\approx V_{ex}\,\frac{\Delta R}{R}\ \text{(full bridge)}$$
[[Load cell]] at 3.3 V: midpoints 1.65 V (THR-001 check: AIN1/AIN2 about 1.65 V at idle).

## How we used it
Load cell bridge on carrier J8; healthy idle readings AIN1/AIN2 ≈ 1.65 V.

## Related
- [[Load cell]]
- [[Ratiometric measurement]]
- [[Common-mode voltage]]
