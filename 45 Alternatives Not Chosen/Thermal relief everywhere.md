---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Thermal relief everywhere

> [!warning] Not chosen
> Use thermal-relief spokes on every pad connected to a [[Copper pour|pour]], SMD included.

## Why we did not choose it
Spokes add resistance and inductance. SMD [[Pad size|pads]] are reflowed, so heat sinking into the plane is not a soldering problem, and power pads need solid connections. Spokes also produce starved-thermal [[DRC]] errors where tracks cut them ([[Starved thermal relief]]).

## What we chose instead
SMD solid, THT with [[Thermal relief|thermal relief]] (they are hand soldered with an iron, which a solid plane would heat-sink away).

## When it would be the right choice
All-THT boards hand-soldered with a small iron.

## Related
- [[Thermal relief]]
- [[Starved thermal relief]]
- [[Hand soldering]]
