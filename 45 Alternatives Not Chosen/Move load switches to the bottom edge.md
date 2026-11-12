---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
---

# Move load switches to the bottom edge

> [!warning] Not chosen
> Rework option (b) in the [[Board 1]] audit: put the [[TPS2557]] [[Load switch|load switches]] and J_PWR ports at the bottom edge next to the boost, so the 5 V run is short.

## Why we did not choose it
It changes the case cabling (ports move), and the alternative fixed the same problem: wide copper for 5V_SYS and switches next to their ports. The original problem was 107 mm of thin trace to the ports ([[B1 FND-002 5V_SYS ran about 107 mm on thin traces to the ports|FND-002]]).

## What we chose instead
Kept the ports where the harness expects them; widened the 5 V path and placed the switches 8.6 mm from their ports.

## When it would be the right choice
A fresh layout with no fixed harness.

## Related
- [[Load switch]]
- [[IR drop]]
- [[Power pours]]
