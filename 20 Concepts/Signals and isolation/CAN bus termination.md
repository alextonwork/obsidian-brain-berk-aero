---
aliases:
  - "120 Ω termination"
  - "termination resistor"
  - "termination"
tags:
  - bus
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# CAN bus termination

> [!abstract] Definition
> A 120 Ω resistor across [[CAN bus|CAN_H]] and CAN_L at **each of the two physical ends** of the bus, matching the twisted pair's [[Microstrip impedance|characteristic impedance]] so edges are absorbed instead of reflected.

## On our boards

![[canterm2_board3b_pcb.png]]
**Board 3B PCB.** Split termination: R19 + R20 (60.4 Ω each = 121 Ω) with C46 (4.7 nF) from CAN_MID to GND at this bus end.

![[canterm2_board3b_sch.png]]
**Board 3B schematic.**

![[can_termination_reflection.gif]]
**GIF.** Board 1 is mid-bus with no 120 Ω (CAN-001); Boards 2/3 terminate the ends.

## How it works (3 layers of "how?")

- **How?** A signal edge travelling down a line sees the line's impedance $Z_0$ (about 120 Ω for twisted pair).

  - **And how does that work?** At an unterminated end the impedance jumps to infinity and the edge reflects back with the same polarity ($\Gamma = +1$).

    - **And how does that work?** With $R = Z_0$ at the end, $\Gamma = 0$: the edge is absorbed. Two ends in parallel also give the 60 Ω the drivers are specified for.

## Why it matters (3 layers of "why?")

- **Why?** [[Reflection|Reflections]] at 1 Mbit can flip a sampled bit.

  - **But why?** Too much termination overloads the drivers; too little lets the recessive state float.

    - **But why?** So only the two ends terminate: [[Board 1]], in the middle, does not.

## The math
$$\Gamma = \frac{R_L - Z_0}{R_L + Z_0}$$ With $R_L = 120\,\Omega = Z_0$: $\Gamma=0$. Bus load: $120 \parallel 120 = 60\,\Omega$ (correct); a third terminator gives $40\,\Omega$.

## How we used it
Board 1: none (mid-bus). [[Board 2 perception board|Boards 2/3]]: 120 Ω each (requirement passed to their designs).

## Related
- [[CAN bus]]
- [[Reflection]]
