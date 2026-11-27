---
aliases:
  - "Biot–Savart"
  - "Biot Savart"
  - "magnetic field of a wire"
tags:
  - math
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Biot-Savart law

> [!abstract] Definition
> The law giving the magnetic field produced by a current-carrying conductor: each small piece of current $I\,d\vec l$ contributes $d\vec B = \frac{\mu_0}{4\pi}\frac{I\,d\vec l\times\hat r}{r^2}$.

## On our boards

![[biot_board1_pcb.png]]
**Board 1 PCB.** FND-005: the pyro limiter sat 10.6 mm from U5 (MMC5983MA); a fire pulse there exceeds Earth's field.

![[biot_board1_3d.png]]
**Board 1 3D.**

![[biot_savart_pyro_to_mag.gif]]
**GIF.** Long straight wire: $B=\mu_0I/(2\pi r)$; 3.8 A at 10.6 mm ≈ 72 µT.

## How it works (3 layers of "how?")

- **How?** Break the copper path into short segments.

  - **And how does that work?** Sum each segment's contribution at the sensor point (vector cross product).

    - **And how does that work?** For a long straight wire this integrates to $B = \mu_0 I/(2\pi r)$.

## Why it matters (3 layers of "why?")

- **Why?** It turns "keep current away from the mag" into a number: 14.5 µT at U5 during a fire.

  - **But why?** It showed the old "100 µT" estimate was a crude straight-wire number for the old layout.

    - **But why?** It proves the [[Magnetometer|MMC5983MA]] will not saturate (±800 µT), so the glitch is temporary.

## The math
$$\vec B(\vec r) = \frac{\mu_0}{4\pi}\int \frac{I\,d\vec l \times (\vec r - \vec r')}{|\vec r - \vec r'|^3},\qquad B_{wire} = \frac{\mu_0 I}{2\pi r}$$
[[Board 1]] ch1 at 3.78 A: 14.5 µT at U5, 9.9 µT at U4, 5.6 µT at U2; ch2: 2.0 µT at U5. [[Return current path|Return current]] modelled as a line in In1 (medium confidence).

## How we used it
Board 1 verification of FND-005/FND-027; bench check: fire into 1 Ω dummy and compare the mag glitch to ~15 µT.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#DC ground currents upset magnetometers]]

## Figures
![[plot_biot_savart.png]]

## Related
- [[Magnetometer]]
- [[Pyro channel]]
- [[Return current path]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
