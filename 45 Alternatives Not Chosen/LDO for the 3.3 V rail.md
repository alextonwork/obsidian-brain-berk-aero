---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# LDO for the 3.3 V rail

> [!warning] Not chosen
> Make [[Board 1]]'s or [[LC1]]'s 3.3 V with an [[LDO]] instead of a buck.

## Why we did not choose it
On LC1, 8.4 V → 3.3 V linearly wastes over 60 % of the power, draining the pack and heating the board. On Board 1 the efficiency gap is smaller, but the 3.3 V load includes the radio's transmit bursts and GPS.

## What we chose instead
Bucks: [[TLV62569]] (Board 1), [[TPS62177]] (LC1), with a ferrite-filtered branch for analog on Board 1. LDOs are kept for the small, quiet rails: [[LP2985]] (carrier analog 5 V), [[TPS70933]] (LC1 ARM rail).

## When it would be the right choice
Small currents or where switching noise is unacceptable.

## Related
- [[Buck converter]]
- [[LDO]]
- [[LDO dissipation calculation]]
