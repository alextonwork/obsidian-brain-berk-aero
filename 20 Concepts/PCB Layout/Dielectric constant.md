---
aliases:
  - "εr"
  - "permittivity"
  - "er"
tags:
  - rf
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Dielectric constant

> [!abstract] Definition
> Relative permittivity $\\varepsilon_r$ of the PCB insulation: how much it slows signals and increases capacitance compared with vacuum. [[FR-4]] is about 4.2-4.6.

## On our boards

![[dk_board1_pcb.png]]
**Board 1 PCB.** GPS_RF_IN (green, 0.36 mm): its 51 Ω design uses $E_r=4.4$ for the 7628 prepreg (DEC-004).

![[dk_board1_3d.png]]
**Board 1 3D.**

![[dielectric_constant_z0.gif]]
**GIF.** Higher $E_r$ lowers $Z_0$: the 0.36 mm feed is 51 Ω only if the fab really uses $E_r\approx4.4$ (Hammerstad-Jensen, same as rework/scripts/z.py).

## How it works (3 layers of "how?")

- **How?** Signal speed $v = c/\sqrt{\varepsilon_{eff}}$.

  - **And how does that work?** A microstrip sees a mix of board and air, so $\\varepsilon_{eff}$ is between 1 and εr.

    - **And how does that work?** Capacitance per length scales with εr.

## Why it matters (3 layers of "why?")

- **Why?** It sets impedance and [[Electrical length|wavelength]] on the board.

  - **But why?** At 1.575 GHz on FR-4, a wavelength on the board is about 10 cm.

    - **But why?** An 18 mm GPS trace is then 0.17 λ — long enough that impedance matters ([[B1 FND-007 GPS RF trace 18 mm at about 67-68 ohm|B1 FND-007]]).

## The math
$$\lambda = \frac{c}{f\sqrt{\varepsilon_{eff}}} = \frac{3\times10^8}{1.575\times10^9\sqrt{3.3}}\approx 0.105\ \text{m}$$

## Related
- [[Microstrip impedance]]
- [[Stackup]]
- [[Electrical length]]
