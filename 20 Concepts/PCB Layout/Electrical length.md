---
aliases:
  - "wavelength"
tags:
  - rf
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Electrical length

> [!abstract] Definition
> A trace's length measured in wavelengths at the signal frequency. Rule of thumb: above about λ/10 a trace must be treated as a transmission line.

## On our boards

![[elen_board1_pcb.png]]
**Board 1 PCB.** GPS_RF_IN shortened from 18 mm to 6.1 mm (FND-007).

![[elen_board1_3d.png]]
**Board 1 3D.**

![[electrical_length_gps.gif]]
**GIF.** $\lambda=c/(f\sqrt{\varepsilon_{eff}})\approx105$ mm; 6.1 mm is about 0.06 λ, so mismatch matters less than at 18 mm.

## How it works (3 layers of "how?")

- **How?** Wavelength on the board $\\lambda = c/(f\\sqrt{\\varepsilon_{eff}})$.

  - **And how does that work?** Electrical length $= \\ell/\\lambda$.

    - **And how does that work?** Short lines (< λ/20) barely transform the impedance.

## Why it matters (3 layers of "why?")

- **Why?** GPS 1.575 GHz: λ ≈ 105 mm, so 18 mm ≈ 0.17 λ (matters) and 6.1 mm ≈ 0.06 λ (minor).

  - **But why?** CAN at 1 Mbit/s: edges of tens of ns, line lengths of cm on the board are electrically short.

    - **But why?** [[SPI]] at a few MHz over 50-70 mm: fine.

## The math
$$\frac{\ell}{\lambda} = \frac{18\,\text{mm}}{105\,\text{mm}} \approx 0.17$$

## Related
- [[Microstrip impedance]]
- [[Dielectric constant]]
