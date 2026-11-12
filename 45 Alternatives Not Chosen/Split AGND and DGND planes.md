---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Split AGND and DGND planes

> [!warning] Not chosen
> Cut the [[Solid ground plane|ground plane]] into an analog part and a digital part, joined at one point (often under the ADC).

## Why we did not choose it
The [[ADS1220]] modules each have one GND pin, so a split would force digital [[Return current path|return current]] across the join or make the module straddle it. A split also forces any trace crossing it to return the long way round, creating [[Loop inductance|loop area]] ([[Plane splits]], TI SCAA082A). [[Carrier v3|The carrier]] v3 decision is one GND net with zoning ([[CV3 DEC-03 One GND net, not split. Analog and digital are separated by|DEC-03]]).

## What we chose instead
One solid ground; analog on the right, [[Teensy 4.1|Teensy]] and digital on the left, [[Thermocouple|thermocouples]] on the bottom row ([[Analog and digital zoning]]).

## When it would be the right choice
Mixed-signal boards with true separate analog and digital grounds on the converter, and strict routing discipline so nothing crosses the split.

## Sources
- [[TI SCAA082A High speed layout guidelines]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Mixed analog and digital boards (13.14)]]

![[TI SCAA082A High speed layout guidelines#Do not split ground planes or route over a gap]]

## Related
- [[Solid ground plane]]
- [[Plane splits]]
- [[Analog and digital zoning]]
- [[Ground loop]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[TI SCAA082A High speed layout guidelines]]
