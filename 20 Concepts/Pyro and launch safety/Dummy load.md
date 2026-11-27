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

## On our boards

![[dummy_board1_pcb.png]]
**Board 1 PCB.** Silk: "PYRO: DUMMY LOAD ONLY UNTIL REVIEWED"; the channel is bench-tested with a dummy resistor instead of an e-match.

![[dummy_board1_sch.png]]
**Board 1 schematic.**

![[dummy_board1_3d.png]]
**Board 1 3D.**

![[dummy_load_pulse_power2.gif]]
**GIF.** At 12.6 V: ~16.6 W per part in the pair vs ~34 W in the old single 2.2 Ω (DEC-001). The board stays dummy-only until the pyro review (FND-016).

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
