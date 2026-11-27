---
aliases:
  - "RHP zero"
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

# Right-half-plane zero

> [!abstract] Definition
> A feature of boost (and buck-boost) converter dynamics: when the duty cycle increases to raise the output, the output first **drops** (because the switch is on longer and less energy reaches the output that cycle) before it rises.

## On our boards

![[rhpz_board1_pcb.png]]
**Board 1 PCB.** Boost power stage and COMP parts.

![[rhpz_board1_sch.png]]
**Board 1 schematic.** Comp chosen for $f_c\approx20$ kHz.

![[rhpz_board1_3d.png]]
**Board 1 3D.**

![[rhp_zero_boost_u9.gif]]
**GIF.** RHPZ drops as load rises; crossover is kept several times below it at the heaviest load.

## How it works (3 layers of "how?")

- **How?** Increasing D lengthens the on-time, during which the output is disconnected from the inductor.

  - **And how does that work?** So the immediate response has the wrong sign, which in the transfer function is a zero in the right half of the s-plane.

    - **And how does that work?** It adds 90° of phase lag with rising gain, which no [[Compensation network|compensation]] can cancel.

## Why it matters (3 layers of "why?")

- **Why?** It limits how fast a boost loop can be.

  - **But why?** Crossing over above it would oscillate.

    - **But why?** Hence $f_c \le f_{RHPZ}/5$ on [[Board 1]].

## The math
$$f_{RHPZ} = \frac{R_{load}(1-D)^2}{2\pi L}$$

## Related
- [[Compensation network]]
- [[Boost converter]]
