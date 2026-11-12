---
aliases:
  - "LiHV"
  - "LiHV pack"
  - "1S LiHV"
tags:
  - power
  - battery
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# LiHV cell

> [!abstract] Definition
> A "lithium high-voltage" lithium-polymer cell that charges to **4.35 V** instead of the standard 4.2 V, for about 5-10 % more energy.

## How it works (3 layers of "how?")

- **How?** A different cathode/electrolyte chemistry tolerates the higher voltage.

  - **And how does that work?** Charging follows CC then CV at 4.35 V.

    - **And how does that work?** Charging a LiHV cell to 4.2 V is safe but leaves capacity unused; charging a standard cell to 4.35 V is dangerous.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] uses a 1S 680 mAh BETAFPV [[BETAFPV Lava II 680 mAh LiHV|Lava II]] LiHV on a BT2.0 pigtail.

  - **But why?** The [[BQ25622]] defaults to 4.2 V, so firmware must set VREG = 4.35 V over [[I2C]] at every boot ([[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell|B1 PWR-002]]).

    - **But why?** If the firmware forgets, nothing dangerous happens — the pack is just under-charged.

## Related
- [[Battery charging CC-CV]]
- [[Power path charger]]
- [[BETAFPV Lava II 680 mAh LiHV]]
