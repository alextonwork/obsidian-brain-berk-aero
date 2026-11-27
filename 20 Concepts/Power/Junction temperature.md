---
aliases:
  - "Tj"
  - "junction temp"
tags:
  - thermal
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Junction temperature

> [!abstract] Definition
> The temperature of the silicon die inside a package. It is what limits a part, and it is higher than the board temperature by $P\,\theta$.

## On our boards

![[tj_lc1_pcb.png]]
**LC1 PCB.** U5 (TPS26636) sits on copper that spreads heat from its thermal pad (DEC-002).

![[tj_lc1_sch.png]]
**LC1 schematic.**

![[junction_temp_theta.gif]]
**GIF.** Every watt raises $T_j$ by $\theta_{JA}$; 154 °C is where the paper-design eFuse shuts down.

## How it works (3 layers of "how?")

- **How?** Heat flows from the die through the package to the board and air.

  - **And how does that work?** Each path has a [[Thermal resistance|thermal resistance]] θ (°C/W).

    - **And how does that work?** $T_J = T_A + P\,\theta_{JA}$.

## Why it matters (3 layers of "why?")

- **Why?** Reliability falls quickly with junction temperature.

  - **But why?** JPL PD-ED-1226 says limit and analyse it.

    - **But why?** Examples: [[TPS61088]] about 1.2 W × 36.4 °C/W ≈ 45 °C rise; carrier [[LDO]] 12 °C; [[LC1]] FET bound 80 °C.

## The math
$$T_J = T_A + P_D\,\theta_{JA}$$

## Sources
- [[JPL PD-ED-1226 Thermal design practices]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[JPL PD-ED-1226 Thermal design practices#Limit junction temperature]]

## Related
- [[Thermal resistance]]
- [[LDO]]
- [[Derating]]
- [[JPL PD-ED-1226 Thermal design practices]]
