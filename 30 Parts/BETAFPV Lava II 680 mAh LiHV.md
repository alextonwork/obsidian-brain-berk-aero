---
aliases:
  - "Lava II"
  - "680 mAh LiHV"
  - "Board 1 battery"
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 1]]"
---

# BETAFPV Lava II 680 mAh LiHV

> [!info] Part
> A 1S 680 mAh LiHV (4.35 V full) drone battery on a BT2.0 pigtail.

## What it does on our boards
- [[Board 1]] main battery: about 0.3 A draw, roughly 1.5-2 h runtime (estimate).

## Why this part
Light, high-discharge, already in the [[VTVL avionics system|VTVL]] kit.

## Key numbers
$E = 0.68\,\text{Ah}\times3.8\,\text{V} \approx 2.6$ Wh.

## What to watch
- Charge to 4.35 V only with VREG set ([[LiHV cell]]).
- Check plug polarity with a meter before first connect.
- No charging in the case on test day; LiPos go in fire bags.

## Related
- [[LiHV cell]]
- [[BQ25622]]
- [[Energy budget]]
