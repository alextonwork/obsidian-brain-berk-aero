---
aliases:
  - "LC1 FND-029"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-029 R-05 CHG_STAT went straight into U13 pin 41; REGN

**Board:** [[LC1]]  
**Record:** `FND-029` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-05: CHG_STAT went straight into [[TPS2557\|U13]] pin 41; REGN back-feeds about 2 mA into an unpowered MCU while charging with POWER off |
| Source | SRC-131 R-05; [[TI BQ25886 datasheet\|SRC-105]] sec 6; [[ST STM32G071RB datasheet\|SRC-117]] |
| Requirements | [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V\|LC1-017]] |
| Current implementation | U13.41 R14 [[LCP D1 Keep the dead-bus architecture two series switches\|D1]] |
| Action to close | [[LC1 DEC-029 Three small protections R128 10k in series from CHG_STAT to\|DEC-029]]: R128 10k in series (CHG_STAT to CHG_STAT_R), back-feed under 0.3 mA |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
