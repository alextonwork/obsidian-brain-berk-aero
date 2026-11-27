---
aliases:
  - "self-heating"
  - "baro self-heating"
tags:
  - thermal
  - sensor
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Sensor self-heating

> [!abstract] Definition
> A temperature or [[Pressure transducer|pressure sensor]] reading high because nearby parts (or its own dissipation) warm it above the air it is meant to measure.

## On our boards

![[selfheat_carrier_pcb.png]]
**Carrier v3 PCB.** J4 picks the excitation, which sets the bridge self-heating.

![[selfheat_carrier_3d.png]]
**Carrier v3 3D.**

![[self_heating_bridge.gif]]
**GIF.** $P=V^2/R$: higher excitation means more signal but more heat in the gauges.

## How it works (3 layers of "how?")

- **How?** Heat flows from regulators, resistors and the MCU through copper and [[FR-4]].

  - **And how does that work?** Copper planes spread heat well, so a sensor connected to a hot plane warms too.

    - **And how does that work?** TI SNOAA47 quantifies board [[Thermal resistance|thermal resistance]]; SNOA967A gives layout rules (distance, slots, symmetric paths).

## Why it matters (3 layers of "why?")

- **Why?** The [[Barometer|BMP581]] compensates for its own temperature, not for gradients.

  - **But why?** [[Thermocouple]] cold junctions read wrong if one side is warmer.

    - **But why?** The [[Pyro current limiting resistor|pyro limiter]] takes 34-38 W while firing: 7 mm from the baro was too close.

## How we used it
[[Board 1]] baro distances after rework; carrier TC row on the bottom edge away from the [[LDO]].

## Sources
- [[TI SNOA967A Temperature sensor PCB guidelines]]
- [[TI SNOAA47 PCB thermal resistance in temperature sensing]]
- [[JPL PD-ED-1226 Thermal design practices]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SNOA967A Temperature sensor PCB guidelines#Ground planes carry heat to the sensor (2.1)]]

![[TI SNOA967A Temperature sensor PCB guidelines#Place the sensor away from heat sources (2.2)]]

![[TI SNOA967A Temperature sensor PCB guidelines#Isolation island cut-out (2.3)]]

## Related
- [[Barometer]]
- [[Cold-junction compensation]]
- [[Thermal resistance]]
- [[TI SNOA967A Temperature sensor PCB guidelines]]
