---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Carrier v3]]"
---

# ADP7118 low-noise LDO

> [!warning] Not chosen
> An ultra-low-noise, high-PSRR [[LDO]] class (e.g. ADI ADP7118) for [[Carrier v3|the carrier]]'s analog 5 V rail.

## Why we did not choose it
The [[Load cell|load cell]] is read ratiometrically, so supply noise and drift common to excitation and reference cancel in the ratio ([[Ratiometric measurement]]). The rail carries about 17 mA. A premium LDO would add cost and a new footprint for little measurable gain (Claude's reasoning; not tested on the bench).

## What we chose instead
[[LP2985]]-5.0 with C5 = 4.7 µF for stability ([[CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985|FND-12]]).

## When it would be the right choice
Non-ratiometric precision measurements, or references fed from the rail.

## Related
- [[LDO]]
- [[Ratiometric measurement]]
- [[LP2985]]
