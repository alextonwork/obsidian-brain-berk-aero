---
aliases:
  - "dead-man"
  - "LAUNCH button"
  - "LAUNCH"
  - "dead man switch"
tags:
  - safety
  - ui
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Dead-man LAUNCH button

> [!abstract] Definition
> LAUNCH must be **held** through the hold, the countdown and the fire pulse; releasing it at any time stops the sequence in hardware. This replaced the baseline's HOLD_DONE timer and LATCH flip-flop.

## How it works (3 layers of "how?")

- **How?** LAUNCH contact A is SPDT: common = ARM 3.3 V, NO → PRESSED, NC → RELEASED, each with a 100 kΩ [[Pull-up resistor|pull-down]].

  - **And how does that work?** RELEASED resets the [[Ripple counter timer|4060 counter]] at once, dropping [[Hardware sequencer|COUNT_OK]]; PRESSED is an input to LS_GATE.

    - **And how does that work?** Contact B goes to firmware; A and B must agree or it is a FAULT.

## Why it matters (3 layers of "why?")

- **Why?** The operator's hand is the most reliable abort.

  - **But why?** It removed two timing elements and the ABORT_REQ line from the design.

    - **But why?** Firmware: hold 3.0 s, then 10.0 s countdown (fire command at 13.0 s after press); hardware floor 8.3 s, so a firmware error with LAUNCH held could at most fire 4.7 s early.

## The math
Early-fire gap $= t_{fw} - T_{count,min} = 13.0 - 8.3 = 4.7$ s. Firmware margin after the latest COUNT_OK: $13.0 - 12.5 = 0.5$ s.

## Figures
![[anim_sequencer.gif]]

## Related
- [[Hardware sequencer]]
- [[Ripple counter timer]]
- [[Launch controller state machine]]
- [[Key switch and ABORT]]
