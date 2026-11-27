---
aliases:
  - "GPS feed"
  - "GPS_RF_IN"
  - "GPS RF trace"
  - "u.FL"
  - "MAX-M10S"
tags:
  - rf
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# GPS antenna feed

> [!abstract] Definition
> The RF trace from [[Board 1]]'s u.FL connector (J_GPS1) to the MAX-M10S GPS module's RF_IN pin, plus the antenna bias network (L3/R8/C14) that powers an active antenna through the same coax.

## On our boards

![[gpsfeed_board1_pcb.png]]
**Board 1 PCB.** GPS_RF_IN (green, 0.36 mm, 6.1 mm) and the bias network L3/R32/C45 feeding antenna DC (magenta).

![[gpsfeed_board1_sch.png]]
**Board 1 schematic.**

![[gpsfeed_board1_3d.png]]
**Board 1 3D.**

![[gps_bias_tee_l3.gif]]
**GIF.** $X_L=2\pi fL\approx267$ Ω at 1.575 GHz: high next to 50 Ω, so little RF leaks into the bias path.

## How it works (3 layers of "how?")

- **How?** The 1.575 GHz signal must see a constant 50 Ω from connector to pin, or part of it reflects ([[Reflection]]).

  - **And how does that work?** On a microstrip, impedance is set by [[Track width|trace width]] over the distance to the In1 [[Solid ground plane|ground plane]] ([[Microstrip impedance]]): 0.36 mm on [[JLC04161H-7628 stackup|JLC04161H-7628]] (0.2104 mm [[Prepreg and core|prepreg]], εr 4.4) gives 51.0 Ω.

    - **And how does that work?** The bias inductor feeds DC to the antenna's LNA while blocking RF from the supply; the trace was cut from 18.0 mm to 6.1 mm by moving the u.FL to the board edge next to U6.

## Why it matters (3 layers of "why?")

- **Why?** GPS signals arrive below the noise floor; every dB lost to mismatch costs fix time.

  - **But why?** The original 0.2 mm trace was about 67-68 Ω over 18 mm, a measurable mismatch at 1.5 GHz ([[B1 FND-007 GPS RF trace 18 mm at about 67-68 ohm|FND-007]]).

    - **But why?** Teardrops were skipped on GPS_RF_IN so the width stays constant.

## The math
See [[GPS microstrip calculation]]: Hammerstad–Jensen gives $Z_0 = 51.0\,\Omega$ for $w=0.36$ mm, $h=0.2104$ mm, $\varepsilon_r=4.4$, 35 µm copper. [[Electrical length|Wavelength]] on the board $\lambda \approx c/(f\sqrt{\varepsilon_{eff}}) \approx 3\times10^8/(1.575\times10^9 \times 1.82) \approx 105$ mm, so 6.1 mm is $\lambda/17$.

## How we used it
Board 1 r36: 5.9 mm at 0.36 mm plus a 0.23 mm neck at the pin. No [[Via fence|via fence]] added. Valid only if bro picks JLC04161H-7628 at order (UNK-003).

## How it fails if done wrong
Wrong stackup at order → different h → impedance off by tens of Ω. Teardrops on RF → impedance bump.

## Alternatives we did not choose
- [[Coplanar waveguide]]

## Sources
- [[JLCPCB JLC04161H-7628 stackup data]]
- [[TI SCAA082A High speed layout guidelines]]

## Related
- [[Microstrip impedance]]
- [[JLC04161H-7628 stackup]]
- [[Via fence]]
- [[Reflection]]
- [[GPS microstrip calculation]]
