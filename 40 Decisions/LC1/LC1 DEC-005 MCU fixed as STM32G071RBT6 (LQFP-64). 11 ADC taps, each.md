---
aliases:
  - "LC1 DEC-005"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-005 MCU fixed as STM32G071RBT6 (LQFP-64). 11 ADC taps, each

**Board:** [[LC1]]  
**Record:** `DEC-005` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | MCU fixed as STM32G071RBT6 (LQFP-64). 11 ADC taps, each through 1k + 100 nF. Readbacks of [[Hardware sequencer\|COUNT_OK]], USED, NOT_EXPIRED, [[Window watchdog\|WDOG_OK]], HS_EN, LS_GATE and [[eFuse]] FLT through 1k |
| Why | Enough ADC channels and pins for every readback the [[LC paper design\|paper design]] asks for |
| Sources | [[ST STM32G071RB datasheet\|SRC-117]]; [[Berk launch controller paper design\|SRC-101]] [[LCP D66 LAUNCH contact A (PRESSED) also reaches an MCU input\|D66]] |
| Status | PROPOSED |
