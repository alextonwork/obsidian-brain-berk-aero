---
aliases:
  - "STM32"
  - "STM32G071"
  - "LC1 MCU"
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[LC1]]"
---

# STM32G071RB

> [!info] Part
> ST Cortex-M0+ microcontroller, 64 MHz, 128 KB flash, 12-bit ADC (up to 16 channels), LQFP-64.

## What it does on our boards
- LC1 MCU ([[LC1 DEC-005 MCU fixed as STM32G071RBT6 (LQFP-64). 11 ADC taps, each|DEC-005]]): 11 ADC taps (each 1k + 100 nF), readbacks of [[Hardware sequencer|COUNT_OK]], USED, NOT_EXPIRED, [[Window watchdog|WDOG_OK]], HS_EN, LS_GATE and [[eFuse]] FLT through 1k. SWD on J9.

## Why this part
Enough ADC channels and GPIO for every readback the [[LC paper design|paper design]] asks for, with an IWDG and RTC backup registers (lockout timer, watchdog-test flag).

## What to watch
- It is the "information" side: it cannot fire alone ([[Dead bus fire path]]).
- Startup must drive FIRE_REQ and FIRE_CMD low first.

## Sources
- [[ST STM32G071RB datasheet]]

## Related
- [[Launch controller state machine]]
- [[Window watchdog]]
- [[Hardware sequencer]]
