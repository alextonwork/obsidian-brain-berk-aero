---
aliases:
  - "Single 2.2 Ω pyro limiter"
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
---

# Single 2.2 ohm pyro limiter

> [!warning] Not chosen
> One 2.2 Ω [[Package types|2512]] resistor per [[Pyro channel|pyro channel]], as the original [[Board 1]] spec said ("2.2 Ω 3 W pulse 2512").

## Why we did not choose it
About 34 W for 50 ms is about 12 % margin on the [[Pyro current limiting resistor|CRM2512]] [[Pulse power rating|pulse curve]] (39 W at 50 ms) and fails outright for the CRCW-HP ([[B1 FND-006 Pyro limiter had no real part; single 2.2R parts|FND-006]]). The other option, one part with a 20 ms firmware limit (1.8× margin), depends on firmware and on the [[igniter|e-match]] firing in 20 ms.

## What we chose instead
2× CRM2512-JW-4R7ELF in parallel (2.35 Ω), 16.8 W each, about 2.3× margin ([[B1 DEC-001 The pyro limiter is 2x Bourns CRM2512-JW-4R7ELF in parallel|DEC-001]]).

## When it would be the right choice
Shorter pulses (fast initiators with a hardware time limit).

## Sources
- [[Bourns CRM2512 datasheet]]

## Related
- [[Pyro current limiting resistor]]
- [[Pulse power rating]]
