---
aliases:
  - "INA333"
  - "in-amp"
  - "instrumentation amp"
tags:
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Instrumentation amplifier

> [!abstract] Definition
> A precision [[Differential signal|differential]] amplifier with very high input impedance and common-mode rejection, whose gain is set by one resistor. [[LC1]] uses a TI INA333 at gain 100 to read the [[igniter]] loop resistance.

## On our boards

![[ina_lc1_pcb.png]]
**LC1 PCB.** U12 (INA333) reads the igniter loop through 100 kΩ input resistors (spec D26).

![[ina_lc1_sch.png]]
**LC1 schematic.** RG on INA_RG1/RG2.

![[inst_amp_ina333_lc1.gif]]
**GIF.** Only $V_+-V_-$ is amplified; the volts of common-mode are rejected.

## How it works (3 layers of "how?")

- **How?** Two input buffers present high impedance to the source.

  - **And how does that work?** A difference stage subtracts them, rejecting common-mode ([[Common-mode voltage]]).

    - **And how does that work?** INA333 gain $G = 1 + 100\,\text{k}\Omega/R_G$; $R_G = 1.01$ kΩ gives 100.

## Why it matters (3 layers of "why?")

- **Why?** Continuity test current is only about 1.6 mA, so a 1-2 Ω igniter drops only a few mV, riding on FIRE+.

  - **But why?** Gain 100 brings that to hundreds of mV for the ADC.

    - **But why?** 100 kΩ input resistors (D26) limit fault current into the amp and keep the sense from being a [[Dead bus fire path|fire path]].

## The math
$$G = 1 + \frac{100\,\text{k}\Omega}{R_G} = 1 + \frac{100}{1.01} \approx 100$$
Loop current $I = V(FIRE^-)/R_R$, loop resistance $R = V_{diff}/I$ ([[Continuity sense]]). At 1.6 mA and 2 Ω: $V_{diff} = 3.2$ mV → 320 mV after gain.

## How we used it
LC1 continuity sense, [[LC paper design|paper design]] D26.

## Sources
- [[TI INA333 datasheet]]
- [[Berk launch controller paper design]]

## Related
- [[Continuity sense]]
- [[Common-mode voltage]]
