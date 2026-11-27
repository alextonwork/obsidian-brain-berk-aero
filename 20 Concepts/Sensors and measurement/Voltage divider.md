---
aliases:
  - "divider"
  - "resistor divider"
  - "dividers"
  - "potential divider"
tags:
  - analog
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Voltage divider

> [!abstract] Definition
> Two resistors in series across a voltage; the midpoint is a fixed fraction of it: $V_{out} = V_{in} R_2/(R_1+R_2)$.

## On our boards

![[div_carrier_pcb.png]]
**Carrier v3 PCB.** Two dividers at the Teensy end: R1/R2 for PRESS_A0 (green), R3/R4 for the +5 V monitor on A1 (magenta, 5 V → 1.67 V).

![[div_carrier_3d.png]]
**Carrier v3 3D.**

![[voltage_divider_carrier.gif]]
**GIF.** Ratio sets the scale; the parallel resistance sets the source impedance the ADC sees.

## How it works (3 layers of "how?")

- **How?** Current through both resistors is the same.

  - **And how does that work?** Each resistor drops a share of the voltage in proportion to its value.

    - **And how does that work?** Its output impedance is $R_1 \parallel R_2$, which the load (an ADC pin) must not disturb.

## Why it matters (3 layers of "why?")

- **Why?** It scales a voltage into an ADC's range: the 0.5-4.5 V pressure output into the [[Teensy 4.1|Teensy]]'s 3.3 V.

  - **But why?** It sets thresholds: [[Under-voltage lockout|UVLO]] pins, feedback pins, the [[Window comparator|window comparator]]'s ARM/2 reference.

    - **But why?** It is also a sensor readout: [[NTC temperature window|NTC]] dividers, the [[Countdown dial|countdown dial]] ladder.

## The math
$$V_{out} = V_{in}\frac{R_2}{R_1+R_2},\qquad R_{th} = R_1 \parallel R_2$$
Carrier A0 (7.5k top, 15k bottom): $4.5 \times \frac{15}{22.5} = 3.0$ V, and the PRS-001/SYS-005 check "A0 ≤ 3.3 V at 5.5 V in" holds because the output is [[Ratiometric measurement|ratiometric]]: at a 5.5 V supply the transducer's maximum is $0.9\times5.5 = 4.95$ V, and $4.95\times\frac{15}{22.5} = 3.30$ V. (A fault that put the full 5.5 V on the signal wire would give 3.67 V.) A1 rail check (15k top, 7.5k bottom): $5.045\times\frac{7.5}{22.5} = 1.68$ V.
[[LC1]] FIRE± sense: 100k/33k gives $\times 0.248$, so 8.4 V reads 2.08 V.

## How we used it
Carrier PRS-001 (A0 7.5k/15k, A1 15k/7.5k), [[Board 1]] boost and buck feedback, LC1 [[eFuse]] UVLO 360k/100k (about 5.5 V), FIRE± sense 100k/33k, TS network 9.09k/174k, dial ladder.

## How it fails if done wrong
Divider placed far from the ADC pin → the long high-impedance node picks up noise ([[CV3 DEC-07 The pressure dividers (R1R2, R3R4, C6, C7) sit right at the|DEC-07]]).

## Related
- [[Feedback divider]]
- [[Anti-alias filter]]
- [[NTC divider calculation]]
- [[Countdown dial]]
- [[Window comparator]]
