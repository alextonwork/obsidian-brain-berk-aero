---
aliases:
  - "dropout"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[Board 1]]"
---

# Dropout voltage

> [!abstract] Definition
> The minimum input-to-output difference at which an [[LDO]] still regulates. Below it the pass element is fully on and the output just follows the input minus $I \cdot R_{on}$.

## On our boards

![[dropout_carrier_pcb.png]]
**Carrier v3 PCB.** U1 (LP2985-5.0) makes +5VA (magenta) from VBAT (green) for the analog side.

![[dropout_carrier_3d.png]]
**Carrier v3 3D.**

![[ldo_dropout_lp2985.gif]]
**GIF.** Below $V_{out}+V_{DO}$ the LDO stops regulating and the output follows the input.

## How it works (3 layers of "how?")

- **How?** The pass FET is a resistor at full gate drive; at the regulated current that resistance makes a minimum drop.

  - **And how does that work?** Datasheets give dropout at a stated current (e.g. [[TPS70933|TPS709]]: about 0.2 V class used in the LC ledger).

    - **And how does that work?** In dropout the regulator stops rejecting input ripple, so noise on the input passes straight through.

## Why it matters (3 layers of "why?")

- **Why?** It decides the lowest battery voltage at which a rail is still valid.

  - **But why?** On [[LC1]] the ARM LDO must still make 3.3 V while the pack sags during the fire pulse: the ledger shows 0.96 V of headroom at fire.

    - **But why?** On [[Board 1]] the [[RFM96W]] breakout regulator sits in dropout from 3.3 V, so bro checks 3.2-3.3 V at the module before transmitting ([[B1 FND-030 Three use notes that were not written down (1) do not plug|B1 FND-030]]).

## The math
$$V_{in,min} = V_{out} + V_{dropout}$$ LC1 ARM LDO: headroom at fire $= V_{INT,fire} - (3.3 + 0.2) \approx 0.96$ V.

## Related
- [[LDO]]
- [[Battery sag]]
