---
aliases:
  - "LC1 FND-038"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-038 R-14 PA8, PB15, PD0, PD2 are UCPD CC pins and can show a

**Board:** [[LC1]]  
**Record:** `FND-038` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-14: PA8, PB15, PD0, PD2 are UCPD CC pins and can show a [[Pull-up resistor\|pull-down]] until UCPDx_STROBE is set |
| Source | SRC-131 R-14; [[ST STM32G071RB datasheet\|SRC-117]] |
| Requirements | [[LC1 LC1-010 View knob (rotary encoder) pages the display between live\|LC1-010]] |
| Current implementation | [[TPS2557\|U13]] |
| Action to close | firmware_requirements.md FW-03 (set UCPD1/2_STROBE in SYSCFG_CFGR1 at start-up) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
