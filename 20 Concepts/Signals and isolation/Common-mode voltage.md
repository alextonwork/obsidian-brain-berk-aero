---
aliases:
  - "common-mode"
  - "common mode"
  - "CMRR"
  - "common-mode rejection"
tags:
  - analog
  - signals
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Common-mode voltage

> [!abstract] Definition
> The **average** voltage of a [[Differential signal|differential pair]] relative to ground, $V_{CM} = (V_+ + V_-)/2$, as opposed to the **difference** $V_+ - V_-$ that carries the signal.

## On our boards

![[cm_board1_pcb.png]]
**Board 1 PCB.** U10 (TJA1051T/3) reads only $V_H-V_L$ within its common-mode range.

![[cm_board1_sch.png]]
**Board 1 schematic.**

![[cm_board1_3d.png]]
**Board 1 3D.**

![[common_mode_can.gif]]
**GIF.** $V_{CM}=(V_++V_-)/2$ can wander with ground offset; the receiver ignores it within range.

## How it works (3 layers of "how?")

- **How?** Noise coupling onto both wires of a tightly twisted or closely routed pair raises both equally: that is common-mode.

  - **And how does that work?** A differential receiver ([[CAN bus|CAN transceiver]], [[Instrumentation amplifier|instrumentation amplifier]], [[ADS1220]] [[Programmable gain amplifier|PGA]]) subtracts the two inputs, rejecting the common part by its CMRR.

    - **And how does that work?** It only works inside the receiver's allowed common-mode range: outside it, the input stage saturates and rejection collapses.

## Why it matters (3 layers of "why?")

- **Why?** The [[Load cell|load cell]] output sits at about half the 5 V excitation with only mV of difference: the ADC must reject 2.5 V of common-mode.

  - **But why?** The ADS1220 PGA has a limited input range at high gain, which is why its inputs must stay within the rails minus headroom.

    - **But why?** The INA333 on [[LC1]] measures a small ohmic drop riding on FIRE+ with the same idea.

## The math
$$V_{CM} = \frac{V_+ + V_-}{2},\quad V_{diff} = V_+ - V_-,\quad \text{CMRR} = 20\log_{10}\frac{A_{diff}}{A_{CM}}$$
Load cell at 5 V excitation: $V_{CM} \approx 2.5$ V while $V_{diff} \le 2\,\text{mV/V}\times5 = 10$ mV.

## How we used it
Load cell into ADS1220 #1; CAN; INA333 [[Continuity sense|continuity sense]] on LC1.

## Related
- [[Differential signal]]
- [[Instrumentation amplifier]]
- [[Wheatstone bridge]]
- [[CAN bus]]
