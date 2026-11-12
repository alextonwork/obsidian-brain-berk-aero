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

## Related
- [[Thermocouple]]
- [[MAX31856]]
- [[Sensor self-heating]]
