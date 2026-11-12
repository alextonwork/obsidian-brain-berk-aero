---
aliases:
  - "placement"
  - "component placement"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Placement by noise and function

> [!abstract] Definition
> Placing parts so noisy and sensitive circuits are far apart, each block is next to what it connects to, and cables leave from one edge.

## How it works (3 layers of "how?")

- **How?** Group each IC with its own passives.

  - **And how does that work?** Order blocks along the board from noisiest to quietest.

    - **And how does that work?** Put connectors where the cables go, with protection ([[Load switch|load switch]], filter) right at the connector.

## Why it matters (3 layers of "why?")

- **Why?** Distance is the cheapest filter: coupled field falls off with distance.

  - **But why?** Short connections mean short loops.

    - **But why?** [[Board 1]] order: ports → radio → sensors (quiet middle) → pyro → power converters (bottom).

## How we used it
Board 1 [[Pyro current limiting resistor|pyro limiter]] moved from 7 mm to ≥ 28.6 mm from the baro and mag ([[B1 FND-005 Pyro limiter 7 mm from baro, 10.6 mm from mag|B1 FND-005]]); [[Barometer|BMP581]] 33-57 mm from heat sources; carrier TC row ≥ 30 mm from U1, D1, [[Teensy 4.1|Teensy]] ([[CV3 TMP-002 Carrier heat sources do not bias the cold-junction sensors|CV3 TMP-002]]).

## Sources
- [[TI SNOA967A Temperature sensor PCB guidelines]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Zone management (13.12.2a)]]

## Related
- [[Analog and digital zoning]]
- [[Board 1 layout walkthrough]]
- [[Critical analog track]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
