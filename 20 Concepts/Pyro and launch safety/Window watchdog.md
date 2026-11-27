---
aliases:
  - "watchdog"
  - "TPS3430"
  - "WDOG_OK"
  - "IWDG"
tags:
  - safety
  - firmware
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Window watchdog

> [!abstract] Definition
> A supervisor that expects a "kick" pulse inside a time **window**: too late *or too early* means the processor is not running correctly, and it asserts reset/fault. [[LC1]] uses a TI TPS3430 (WDOG_OK open-drain on MAIN).

## On our boards

![[wdog_lc1_pcb.png]]
**LC1 PCB.** U11 (TPS3430): WDOG_OK feeds both AND gates and resets U13 via D12.

![[wdog_lc1_sch.png]]
**LC1 schematic.** "BLOCK: watchdog".

![[window_watchdog_tps3430.gif]]
**GIF.** A crashed loop that kicks too fast is caught as well as one that stops; both drop HS_EN and LS_GATE.

## How it works (3 layers of "how?")

- **How?** Firmware kicks every 50 ms, only after a full checked pass of the 1 ms [[Launch controller state machine|super-loop]].

  - **And how does that work?** The TPS3430 flags a kick earlier than its lower bound (11.0 ms max) or later than its upper bound (72.9 ms min); target window 20-80 ms.

    - **And how does that work?** WDOG_OK feeds both [[Hardware sequencer|HS_EN]] and LS_GATE, and also resets the MCU; the MCU's own IWDG (100 ms) is a second layer.

## Why it matters (3 layers of "why?")

- **Why?** An ordinary watchdog only catches a hung MCU; a window watchdog also catches a runaway loop that kicks too fast.

  - **But why?** Putting WDOG_OK into the fire AND gates means a confused MCU can't hold the [[Dead bus fire path|fire path]] open.

    - **But why?** At power-up, firmware tests the watchdog: a backup-register flag marks an expected reset; a watchdog reset without it is a hard fault (D49).

## Sources
- [[TI TPS3430 window watchdog datasheet]]

## Related
- [[Hardware sequencer]]
- [[Launch controller state machine]]
