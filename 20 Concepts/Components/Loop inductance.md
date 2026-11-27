---
aliases:
  - "loop area"
  - "parasitic inductance"
tags:
  - emc
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Loop inductance

> [!abstract] Definition
> The inductance of a closed current path, proportional to the area it encloses. It sets the voltage spike $L\,di/dt$ when current changes fast, and how much the loop radiates or picks up.

## On our boards

![[loop_l_board1_pcb.png]]
**Board 1 PCB.** Boost hot loop: U9 (TPS61088), L_BOOST1 (1 µH) and output caps C17-C19 (22 µF); 5V_SYS and BOOST_SW highlighted. Loop area sets $L$.

![[loop_l_board1_sch.png]]
**Board 1 schematic.** The loop U9 (TPS61088) - L_BOOST1 - C17/C18/C19 carries the switching edge.

![[loop_l_board1_3d.png]]
**Board 1 3D.** Boost block in the r37 render.

![[loop_l_lc1_pcb.png]]
**LC1 PCB.** Fire-path return loop: Q4/Q5 (AO3400A), shunt R33 (10 mΩ) and FIRE_N; its area sets the $L\,di/dt$ spike on the fire pulse.

![[loop_inductance_ringing.gif]]
**GIF.** $V_{spike} = L\,\frac{di}{dt}$: ringing amplitude $\approx I\sqrt{L/C_{oss}}$ grows with loop inductance (values illustrative).

## How it works (3 layers of "how?")

- **How?** Current around a loop makes flux through it; $L = \Phi/I$.

  - **And how does that work?** Bigger area, more flux, more inductance.

    - **And how does that work?** Putting the return directly under the outgoing path (over a plane, or twisting wires) shrinks the area.

## Why it matters (3 layers of "why?")

- **Why?** It is the physics behind the [[Hot loop]] rule: keep the switching loop tiny.

  - **But why?** Twisted [[igniter]] and [[SYNC link Board 1 to box|SYNC]] leads have small loop area, so less pickup and less radiation.

    - **But why?** Long loose pyro leads have µH of inductance, hence flyback clamps.

## The math
Two parallel wires, length $l$, [[Clearance|spacing]] $d$, radius $a$: $L \approx \frac{\mu_0 l}{\pi}\ln\frac{d}{a}$. For $l = 1$ m, $d = 10$ mm, $a = 0.5$ mm: $L \approx 0.4\,\mu\text{H}\times\ln 20 \approx 1.2\,\mu$H.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 1 output capacitor first]]

## Related
- [[Hot loop]]
- [[Via inductance]]
- [[Flyback diode]]
- [[Return current path]]
- [[TI SLVA773 Five steps to a good boost layout]]
