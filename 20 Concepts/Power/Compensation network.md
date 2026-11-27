---
aliases:
  - "compensation"
  - "loop compensation"
  - "type-II compensation"
tags:
  - power
  - control
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Compensation network

> [!abstract] Definition
> The resistor-capacitor network on a converter's COMP pin that shapes the control loop's gain and phase so it responds fast but does not oscillate.

## On our boards

![[comp_board1_pcb.png]]
**Board 1 PCB.** The U9 (TPS61088) COMP network: R13 (13 kΩ), C15 (2.7 nF), C16 (15 pF).

![[comp_board1_sch.png]]
**Board 1 schematic.** Type II network, designed for $f_c\approx20$ kHz.

![[comp_board1_3d.png]]
**Board 1 3D.**

![[compensation_type2_u9.gif]]
**GIF.** $f_z=1/(2\pi R_{13}C_{15})$, $f_p=1/(2\pi R_{13}C_{16})$ shape the loop around 20 kHz.

## How it works (3 layers of "how?")

- **How?** The power stage plus error amplifier form a feedback loop with a crossover frequency $f_c$ where loop gain = 1.

  - **And how does that work?** A type-II network (R + C in series, plus a small C in parallel) adds a zero to boost phase near $f_c$ and a pole to roll off noise.

    - **And how does that work?** In a boost there is a right-half-plane (RHP) zero, which adds lag the loop cannot correct; $f_c$ must stay well below it ([[Board 1]]: below 1/5 of the [[Right-half-plane zero|RHP zero]]).

## Why it matters (3 layers of "why?")

- **Why?** Too fast → oscillation; too slow → big droop on load steps.

  - **But why?** The RHP zero moves down as duty cycle and load rise, so the worst case is low $V_{in}$ and full load.

    - **But why?** That is why the worst case (3.3 V in, 3.1 A) was used for every [[TPS61088]] calculation.

## The math
Boost RHP zero: $$f_{RHPZ} = \frac{R_{load}(1-D)^2}{2\pi L}$$ At 3.3 V in, 5 V/3.1 A ($R_{load}=1.61\,\Omega$, $D=0.34$, $L=1\,\mu H$): $f_{RHPZ}=\frac{1.61\times0.436}{2\pi\times1\,\mu H}\approx 112$ kHz. Board 1 picked $f_c = 20$ kHz, about 1/5.6 of it, with 13k + 2.7 nF and 15 pF (eq. 18-20).

## Related
- [[Boost converter]]
- [[Right-half-plane zero]]
