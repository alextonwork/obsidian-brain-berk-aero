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

## On our boards

![[lihv_board1_pcb.png]]
**Board 1 PCB.** LIHV_BAT_POS (green) from J_BATT1 (BT2.0 pigtail) to U8 (BQ25622).

![[lihv_board1_sch.png]]
**Board 1 schematic.** "1S LIHV charger + power path (set 4.35 V termination)"; battery noted as BETAFPV Lava II 1S 680 mAh LiHV.

![[lihv_board1_3d.png]]
**Board 1 3D.**

![[lihv_vs_liion.gif]]
**GIF.** A LiHV cell stores more by charging higher; the charger must be set to 4.35 V, never more.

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
