---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Carrier v3]]"
---

# 4-layer carrier board

> [!warning] Not chosen
> Make [[Carrier v3|carrier v3]] a 4-layer board with internal ground and power planes.

## Why we did not choose it
About 2-3× the JLC board cost and none of the carrier's signals is fast. The hard problem (one low-level analog pair) was solved by [[Placement by noise and function|placement]]: 9.5 mm traces on F.Cu with a solid B.Cu ground ([[CV3 DEC-01 2-layer board. B.Cu is kept as a continuous GND plane|DEC-01]], bro's pick).

## What we chose instead
2-layer, B.Cu kept as a continuous [[Solid ground plane|GND plane]], signals on F.Cu, B.Cu only for short hops and never in the analog [[Copper pour|zones]] ([[CV3 DEC-02 B.Cu is used only for short crossings (a hop via, a few mm|DEC-02]]). Result: bottom layer 89 % ground (was 76 %).

## When it would be the right choice
Fast digital or RF on the carrier, or if placement could not keep the analog pair short.

## Sources
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[TI SCAA082A High speed layout guidelines]]

## Related
- [[Solid ground plane]]
- [[Stackup]]
- [[Carrier v3]]
