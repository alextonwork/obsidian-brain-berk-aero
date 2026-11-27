---
aliases:
  - "bleed resistor"
  - "ESD bleed"
tags:
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Static bleed

> [!abstract] Definition
> A high-value resistor (or path) that lets static charge on [[igniter]] leads drain away instead of building up a voltage across the initiator.

## On our boards

![[bleed_lc1_pcb.png]]
**LC1 PCB.** 100 kΩ bleeds on FIRE_P (green) and FIRE_N (magenta): inside the 10k-100k range of SRC-128 13.3.1.6.

![[bleed_lc1_sch.png]]
**LC1 schematic.**

![[static_bleed_rc.gif]]
**GIF.** $\tau=RC$: the bleed drains static in milliseconds while drawing only µA in normal use.

## How it works (3 layers of "how?")

- **How?** Static on long leads can reach kilovolts.

  - **And how does that work?** A bleed resistor to ground discharges it slowly and harmlessly.

    - **And how does that work?** On [[LC1]] the sense network (1 kΩ [[Continuity sense|R_S]]/R_R, 100k/33k dividers, 100 kΩ INA inputs) already gives FIRE± a DC path to ground.

## Why it matters (3 layers of "why?")

- **Why?** ESD across the bridgewire, or bridgewire-to-case, can ignite some initiators.

  - **But why?** A bleed makes the leads sit at a defined potential.

    - **But why?** It must be high enough that it is not a [[Dead bus fire path|fire path]] itself; its current is part of the fault-current budget.

## Related
- [[Shorting plug]]
- [[Continuity sense]]
- [[TVS diode]]
