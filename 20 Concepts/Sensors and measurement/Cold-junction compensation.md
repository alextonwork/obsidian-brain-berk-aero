---
aliases:
  - "cold junction"
  - "CJC"
tags:
  - sensor
  - thermal
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Cold-junction compensation

> [!abstract] Definition
> Correcting a thermocouple reading for the temperature of the point where its wires join the copper circuit, which is measured separately.

## On our boards

![[cjc2_carrier_pcb.png]]
**Carrier v3 PCB.** TC1 header J14, one of four MAX31856 breakouts (J14-J17); the carrier keeps each module's cold-junction sensor at an even temperature (DEC-06).

![[cjc2_carrier_3d.png]]
**Carrier v3 3D.**

![[cold_junction_type_k.gif]]
**GIF.** The chip adds back the measured cold-junction temperature, so a hot spot on the module is a direct error.

## How it works (3 layers of "how?")

- **How?** The TC voltage only tells the *difference* between hot and cold junction.

  - **And how does that work?** An on-chip sensor in the [[MAX31856]] measures the cold-junction temperature.

    - **And how does that work?** The chip adds the two; any gradient between the terminal and the on-chip sensor is a direct error.

## Why it matters (3 layers of "why?")

- **Why?** A warm [[LDO]] or [[Teensy 4.1|Teensy]] next to a breakout heats one side of its terminal: a few °C error that looks real.

  - **But why?** That is why the TC row sits away from heat sources with symmetric thermal paths (TI SNOA967A).

    - **But why?** And why [[Carrier v3|the carrier]] treats "keep the cold junction uniform" as the board's only job for temperature.

## How we used it
Carrier [[CV3 DEC-06 Thermocouple measurand is the hot junction. The carrier's|DEC-06]], TMP-002.

## Sources
- [[TI SNOA967A Temperature sensor PCB guidelines]]
- [[TI SNOAA47 PCB thermal resistance in temperature sensing]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SNOA967A Temperature sensor PCB guidelines#Ground planes carry heat to the sensor (2.1)]]

![[TI SNOA967A Temperature sensor PCB guidelines#Place the sensor away from heat sources (2.2)]]

![[TI SNOAA47 PCB thermal resistance in temperature sensing#Thermal resistance gives offset and lag]]

## Related
- [[Thermocouple]]
- [[MAX31856]]
- [[Sensor self-heating]]
- [[TI SNOA967A Temperature sensor PCB guidelines]]
- [[TI SNOAA47 PCB thermal resistance in temperature sensing]]
