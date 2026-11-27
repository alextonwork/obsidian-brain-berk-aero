---
aliases:
  - "decoupling"
  - "bypass capacitor"
  - "decoupling caps"
  - "bypass cap"
tags:
  - power
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Decoupling capacitor

> [!abstract] Definition
> A capacitor placed right at an IC's supply pin that supplies the fast current pulses the IC draws, so they do not have to travel from the regulator through the inductance of the supply traces.

## On our boards

![[decap_board1_pcb.png]]
**Board 1 PCB.** VSYS (green) at U9 (TPS61088): C11 (100 nF) for high frequency, C9/C10 (10 µF) for bulk.

![[decap_board1_sch.png]]
**Board 1 schematic.** VSYS decoupling.

![[decap_board1_3d.png]]
**Board 1 3D.**

![[decoupling_cap_impedance.gif]]
**GIF.** Each cap is low impedance only near its self-resonance $1/(2\pi\sqrt{LC})$, so values are mixed.

## How it works (3 layers of "how?")

- **How?** When a chip switches it draws a short current pulse.

  - **And how does that work?** The trace from the regulator has inductance and cannot deliver it instantly, so without a local cap the pin voltage dips.

    - **And how does that work?** A nearby capacitor delivers the pulse and is recharged slowly; its own loop (pin → cap → ground → pin) must be short to keep the inductance low.

## Why it matters (3 layers of "why?")

- **Why?** Supply dips at a sensor or ADC appear directly as noise in the measurement.

  - **But why?** Different values cover different frequencies (100 nF for fast edges, µF for slower bulk).

    - **But why?** That is why the [[Placement by noise and function|placement]] scripts put each IC\'s caps first and as close as possible to the pin they serve.

## How we used it
[[Board 1]] [[CAN bus|TJA1051T/3]]: 100 nF 2.6 mm + 4.7 µF 3.7 mm on VCC, 100 nF 2.2 mm on VIO. Carrier: C8 [[Differential signal|differential]] cap at the [[ADS1220]] pins. [[LC1]]: 22 × 100 nF 50 V [[X7R and X5R dielectrics|X7R]].

## Sources
- [[TI SCAA082A High speed layout guidelines]]

## Related
- [[Hot loop]]
- [[Bulk capacitance]]
- [[MLCC]]
