---
aliases:
  - "MOSFETs"
  - "FET"
  - "FETs"
  - "AO3400A"
  - "CSD17577Q3A"
  - "low-side switch"
  - "low-side MOSFET"
tags:
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# MOSFET

> [!abstract] Definition
> A voltage-controlled transistor: gate voltage above threshold forms a channel between drain and source with resistance $R_{DS(on)}$. N-channel low-side switches are used on both pyro boards.

## On our boards

![[mosfet_board1_pcb.png]]
**Board 1 PCB.** Pyro channel 1: Q11 (AO3400A ARM) and Q12 (AO3400A FIRE) in series; gate and mid-point nets highlighted.

![[mosfet_board1_sch.png]]
**Board 1 schematic.** Two N-MOSFETs in series: both must be on for current to flow.

![[mosfet_board1_3d.png]]
**Board 1 3D.** Q11/Q12 (SOT-23).

![[mosfet_lc1_pcb.png]]
**LC1 PCB.** Q4/Q5 (AO3400A) switch the igniter return; gate nets LS_G/LS_G2 highlighted.

![[mosfet_lc1_sch.png]]
**LC1 schematic.** Low-side fire MOSFETs Q4/Q5 with shunt R33 (10 mΩ).

![[mosfet_transfer_curve.gif]]
**GIF.** Below $V_{th}$ nothing flows; above it $I_D \propto (V_{gs}-V_{th})^2$ until the part is fully enhanced (curve illustrative).

## How it works (3 layers of "how?")

- **How?** Gate is a capacitor; no DC gate current.

  - **And how does that work?** Above $V_{GS(th)}$ the channel conducts; $R_{DS(on)}$ is specified at particular $V_{GS}$ (2.5 V for logic-level parts).

    - **And how does that work?** Dissipation $P = I^2 R_{DS(on)}$ while on; switching loss in transitions.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] AO3400A: 48 mΩ max at 2.5 V, about 0.8 W for 50 ms (negligible), but no avalanche rating, so a [[Flyback diode|flyback diode]] is required.

  - **But why?** [[LC1]] uses two AO3400A in parallel (DEC-003) and CSD17577Q3A back-to-back for [[Battery protection IC|pack protection]] (DEC-004).

    - **But why?** A gate must never float: 100 kΩ [[Pull-up resistor|pull-downs]] and 10 Ω gate resistors.

## The math
$P = I^2 R_{DS(on)}$: LC1 $5.3^2\times 0.02\ \Omega \approx 0.6$-$0.8$ W (ledger 0.8 W hot), $\Delta T \le 35$ °C, $T_J \le 80$ °C.

## Sources
- [[AOS AO3400A datasheet]]
- [[TI CSD17577Q3A datasheet]]

## Related
- [[Pyro channel]]
- [[Back-to-back MOSFETs]]
- [[Flyback diode]]
- [[Pull-up resistor]]
