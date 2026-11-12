---
aliases:
  - "Ioff"
  - "back-powering"
  - "partial power down"
tags:
  - logic
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Partial power-down Ioff

> [!abstract] Definition
> A logic family feature (LV-A, LVC) where an input or output that is unpowered presents high impedance instead of conducting through its ESD diodes. Lets one domain stay off while a powered domain drives its inputs.

## How it works (3 layers of "how?")

- **How?** Normal CMOS inputs have a diode to VCC; drive an unpowered chip and you power it through that diode.

  - **And how does that work?** Ioff parts block that path.

    - **And how does that work?** [[LC1]] feeds MCU outputs (powered from MAIN) into ARM-domain logic through 1 kΩ to Ioff inputs.

## Why it matters (3 layers of "why?")

- **Why?** If the MCU could back-power the ARM domain through an input, the ARM logic would come alive without the key, [[Key switch and ABORT|ABORT]] or [[LDO]].

  - **But why?** That would break the "ARM exists only when key in ARM, ABORT released, no charger" guarantee.

    - **But why?** 1 kΩ also limits current if something does conduct.

## Related
- [[Hardware sequencer]]
- [[Charger interlock]]
