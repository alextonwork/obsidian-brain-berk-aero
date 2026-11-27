---
aliases:
  - "crosstalk coupling"
tags:
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Capacitive coupling

> [!abstract] Definition
> Noise injected from one conductor into a nearby one through their mutual capacitance: $i = C_m\,dV/dt$.

## On our boards

![[capc_board1_pcb.png]]
**Board 1 PCB.** SPI0_SCK (magenta) and BMI088_GYR_CS (green) near U2 (BMI088): neighbours couple through $C_m$.

![[capc_board1_3d.png]]
**Board 1 3D.**

![[capacitive_coupling_current.gif]]
**GIF.** $i=C_m\,dV/dt$: faster edges inject more current into a neighbour.

## How it works (3 layers of "how?")

- **How?** Two traces form a tiny capacitor.

  - **And how does that work?** A fast voltage edge on one pushes current into the other.

    - **And how does that work?** The victim\'s impedance turns that current into voltage.

## Why it matters (3 layers of "why?")

- **Why?** Switch nodes have huge dV/dt.

  - **But why?** [[Board 1]] [[I2C]] passes 0.18-0.6 mm from charger SW copper: about 0.1 pF, a few mV spike, accepted with a scope check ([[B1 FND-017 I2C SCLSDA leave U8 between the IC and L1, so they pass|B1 FND-017]]).

    - **But why?** Distance and a ground between them reduce it.

## The math
$$i = C_m\frac{dV}{dt}$$

## Related
- [[Switch node]]
- [[Crosstalk]]
