---
aliases:
  - "1 µF film timing capacitor"
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# 1 uF film timing capacitor

> [!warning] Not chosen
> The [[LC paper design|paper design]]'s fire-window capacitor: 1 µF film, ±20 %, with R_W 2.15 MΩ.

## Why we did not choose it
Out of stock at LCSC and ±20 %. bro asked for in-stock parts arriving before month end ([[LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %|DEC-018]]).

## What we chose instead
220 nF [[C0G dielectric|C0G]] 5 % (KEMET, 1210) with R_W 9.76 MΩ and a BAS116 low-leakage discharge diode: nominal 1.49 s, worst case 1.37-1.73 s.

## When it would be the right choice
When available; film caps also have very low leakage and no DC-bias loss.

## Sources
- [[KEMET C0G MLCC catalog]]

## Related
- [[Fire window one-shot]]
- [[C0G dielectric]]
- [[Fire window calculation]]
