---
aliases:
  - "charger lockout"
  - "VBUS interlock"
tags:
  - safety
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Charger interlock

> [!abstract] Definition
> On [[LC1]] the ARM rail cannot exist while USB charging power (VBUS) is present: a 2N7002 pulls the [[TPS70933|ARM LDO]]'s EN low when VBUS is detected (D48).

## On our boards

![[chgint_lc1_pcb.png]]
**LC1 PCB.** Q3 (2N7002) pulls ARM_EN (green) low whenever VBUS_G is high.

![[chgint_lc1_sch.png]]
**LC1 schematic.** ARM LDO enable with the charger interlock (spec D48).

![[charger_interlock_lc1.gif]]
**GIF.** No ARM rail while charging, so the sequencer and fire switches cannot work with USB plugged in.

## How it works (3 layers of "how?")

- **How?** ARM LDO EN is pulled up from MAIN 3.3 V.

  - **And how does that work?** VBUS present turns on the 2N7002, which pulls EN low.

    - **And how does that work?** Firmware also sees it: any armed state goes to ABORTED with "CHARGING".

## Why it matters (3 layers of "why?")

- **Why?** A charger adds a second energy source and a ground connection to a laptop or wall supply.

  - **But why?** Arming while plugged in would mean the operator is standing at the controller, cable attached, during a fire.

    - **But why?** It is enforced in hardware so a firmware bug cannot arm while charging.

## How we used it
LC1 Q-series 2N7002, TPS70933 EN; paper D48.

## Sources
- [[TI TPS709 LDO datasheet]]
- [[TI BQ25886 datasheet]]

## Related
- [[Key switch and ABORT]]
- [[Hardware sequencer]]
- [[BQ25886]]
- [[TPS70933]]
