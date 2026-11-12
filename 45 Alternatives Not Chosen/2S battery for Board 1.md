---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
---

# 2S battery for Board 1

> [!warning] Not chosen
> Run the [[VTVL avionics system|VTVL]] [[Board 1|flight computer]] from a [[Li-ion 2S pack|2S pack]] and buck down to 5 V and 3.3 V instead of boosting from 1S.

## Why we did not choose it
The VTVL vehicle's battery is a [[LiHV cell|1S LiHV]] (the BETAFPV [[BETAFPV Lava II 680 mAh LiHV|Lava II]]), the BQ25622 charges 1S from USB directly, and the airframe budget favours one small cell. A 2S pack would need a [[BQ25886|2S charger]] and balance, and a different connector in the vehicle.

## What we chose instead
1S LiHV → [[BQ25622]] power path → [[TPS61088]] boost to 5 V, [[TLV62569]] buck to 3.3 V. The cost is the boost's large input current (5-7 A) and the layout care it needs.

## When it would be the right choice
If Board 1 had to drive servos or higher-voltage loads, or if boost layout problems could not be fixed.

## Sources
- [[VTVL Avionics architecture and interface spec]]

## Related
- [[Boost converter]]
- [[LiHV cell]]
- [[Battery current vs BATFET limit]]
