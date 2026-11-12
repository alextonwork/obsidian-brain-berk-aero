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
