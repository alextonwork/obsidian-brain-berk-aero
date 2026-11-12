---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
---

# Linear regulator for 5 V from 1S

> [!warning] Not chosen
> Make 5 V from the single cell with a linear regulator.

## Why we did not choose it
Impossible: a linear regulator can only drop voltage, and the cell is 3.3-4.35 V, below 5 V.

## What we chose instead
A [[Boost converter]] ([[TPS61088]]).

## When it would be the right choice
Only when the source is above the output plus [[Dropout voltage|dropout]], and the current is small ([[LDO]]).

## Related
- [[Boost converter]]
- [[LDO]]
- [[Dropout voltage]]
