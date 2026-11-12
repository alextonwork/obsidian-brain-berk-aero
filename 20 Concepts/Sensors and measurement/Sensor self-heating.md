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

## Related
- [[Barometer]]
- [[Cold-junction compensation]]
- [[Thermal resistance]]
