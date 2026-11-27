---
aliases:
  - "θJA"
  - "theta JA"
  - "RthetaJA"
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

# Thermal resistance

> [!abstract] Definition
> How many degrees a part heats per watt dissipated along a path (°C/W). Lower is better.

## On our boards

![[rth_lc1_pcb.png]]
**LC1 PCB.** U5 (TPS26636 eFuse) thermal pad uses the footprint via array (DEC-002).

![[rth_lc1_sch.png]]
**LC1 schematic.**

![[thermal_resistance_chain.gif]]
**GIF.** $T_j=T_a+P\,\theta_{JA}$; 41.7 °C/W is the paper-design eFuse value on an EVM-style board.

## How it works (3 layers of "how?")

- **How?** Conduction through copper, [[Via|vias]] and [[FR-4]]; convection to air.

  - **And how does that work?** Exposed [[Pad size|pads]] with [[Thermal vias|thermal vias]] cut θ a lot.

    - **And how does that work?** Datasheet θ_JA is measured on a standard JEDEC board, not yours.

## Why it matters (3 layers of "why?")

- **Why?** It turns watts into degrees.

  - **But why?** It is why exposed pads get via arrays ([[TPS61088]], [[TPS2557]], [[TPS26636]]).

    - **But why?** And why the [[LP2985]] in [[Package types|SOT-23]] (about 180-205 °C/W) is only fine at tiny loads.

## The math
$$\Delta T = P\,\theta$$

## Sources
- [[JPL PD-ED-1226 Thermal design practices]]
- [[TI SNOAA47 PCB thermal resistance in temperature sensing]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SNOA967A Temperature sensor PCB guidelines#Ground planes carry heat to the sensor (2.1)]]

![[TI SNOAA47 PCB thermal resistance in temperature sensing#Thermal resistance gives offset and lag]]

## Related
- [[Junction temperature]]
- [[Thermal vias]]
- [[TI SNOA967A Temperature sensor PCB guidelines]]
- [[TI SNOAA47 PCB thermal resistance in temperature sensing]]
