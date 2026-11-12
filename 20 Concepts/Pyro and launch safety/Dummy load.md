---
aliases:
  - "1 Ω dummy load"
  - "dummy loads"
  - "simulated load"
tags:
  - test
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Dummy load

> [!abstract] Definition
> A power resistor (1 Ω here) wired in place of the [[igniter]] for testing, so the [[Dead bus fire path|fire path]] can be exercised at full current with nothing energetic connected.

## How it works (3 layers of "how?")

- **How?** Wire a 1 Ω power resistor to the pyro terminals.

  - **And how does that work?** Fire as normal; scope the current (voltage across the resistor) and log sensors.

    - **And how does that work?** Check timing, current and side effects (mag glitch about 15 µT, no reset on [[Static test measurement box|the box]]).

## Why it matters (3 layers of "why?")

- **Why?** Until an independent reviewer checks the pyro failure behaviour, [[Board 1]] pyro testing stays on 1 Ω dummy loads.

  - **But why?** [[LC1]] test plan TP15 states which tests use a non-energetic simulated load.

    - **But why?** It turns safety claims into measurements with no risk.

## How we used it
Board 1 [[Bring-up procedure|bring-up]]; combined box/Board 1 test list item 5 (pyro dry fire, no spike on box channels).

## Related
- [[Pyro channel]]
- [[Bring-up procedure]]
- [[igniter]]
- [[FNIRSI 2C53T scope]]
