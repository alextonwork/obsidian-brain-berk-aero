---
aliases:
  - "TSD"
tags:
  - power
  - thermal
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Thermal shutdown

> [!abstract] Definition
> A built-in temperature sensor that turns an IC off near its junction limit (TPS2663x: about 154 °C).

## On our boards

![[tsd_lc1_pcb.png]]
**LC1 PCB.** U5 (TPS26636) protects the FIRE_P path (green); its thermal shutdown is a last-line limit.

![[tsd_lc1_sch.png]]
**LC1 schematic.**

![[thermal_shutdown_cycle.gif]]
**GIF.** A die that keeps overheating cycles off and on; LC1 sets latch-off (MODE open, DEC-002) for faults.

## How it works (3 layers of "how?")

- **How?** A diode-based sensor on the die.

  - **And how does that work?** Above the trip, the output turns off.

    - **And how does that work?** Latch or retry per MODE.

## Why it matters (3 layers of "why?")

- **Why?** In a sustained short an [[eFuse]] in [[Current limiting|current limit]] heats fast.

  - **But why?** Thermal shutdown is the backstop that ends the event.

    - **But why?** [[LC1]] latches off (MODE open), so a shorted loop stays off ([[LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM|LCP D23]]).

## Related
- [[eFuse]]
- [[Junction temperature]]
