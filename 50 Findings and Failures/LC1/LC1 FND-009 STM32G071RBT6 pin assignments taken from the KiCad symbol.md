---
aliases:
  - "LC1 FND-009"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-009 STM32G071RBT6 pin assignments taken from the KiCad symbol

**Board:** [[LC1]]  
**Record:** `FND-009` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | STM32G071RBT6 pin assignments taken from the [[KiCad 7 versus KiCad 10\|KiCad]] symbol; alternate functions ([[SPI\|SPI1]], USART, ADC channels) not cross-checked with DS12232 |
| Source | [[ST STM32G071RB datasheet\|SRC-117]] |
| Requirements | [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch\|LC1-005]] |
| Current implementation | Pin map in [[Board generator pipeline\|design.py]] |
| Action to close | Cross-check with STM32CubeMX or DS12232 tables before firmware |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12; ADC PA0-PA4/PB0-PB2/PB10-PB12, SPI1 PA5-PA7, USART1 PC4/PC5, SWD PA13/PA14 consistent; from memory of DS12232, not re-read) |
