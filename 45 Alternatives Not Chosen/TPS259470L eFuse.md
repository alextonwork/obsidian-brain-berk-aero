---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# TPS259470L eFuse

> [!warning] Not chosen
> The [[LC paper design|paper design]]'s original high-side eFuse (TI TPS25947 family, R_ILM 698 Ω, about 4.8 A).

## Why we did not choose it
Its dual exposed-pad [[Footprint|land pattern]] could not be verified for [[KiCad 7 versus KiCad 10|KiCad]], and a wrong thermal pad on the fire switch is a real risk ([[LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP|DEC-002]]).

## What we chose instead
[[TPS26636]] (HTSSOP-20) with a KiCad symbol and footprint and the same active [[Current limiting|current limit]]. Cost: RON 30-53 mΩ, about 2 % of fire-current margin.

## When it would be the right choice
If a verified footprint becomes available; it stays the paper design's part of record.

## Sources
- [[TI TPS2663x eFuse datasheet]]

## Related
- [[eFuse]]
- [[TPS26636]]
- [[Land pattern verification]]
