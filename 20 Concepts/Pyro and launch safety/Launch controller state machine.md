---
aliases:
  - "state machine"
  - "FSM"
  - "firmware state machine"
  - "LOCKOUT"
  - "super-loop"
tags:
  - firmware
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Launch controller state machine

> [!abstract] Definition
> The LC firmware's transition table: POWER_UP, SAFE, ARMED (NOT READY), READY, HOLD, COUNTDOWN, FIRE, LOCKOUT, ABORTED, FAULT. One 1 ms super-loop, no RTOS; state stored with its bitwise complement; `write_outputs(state)` is the only writer of FIRE_REQ and FIRE_CMD.

## On our boards

![[fsm_lc1_pcb.png]]
**LC1 PCB.** U13 (STM32G071) and the lamp drivers that show the current state.

![[fsm_lc1_sch.png]]
**LC1 schematic.**

![[lc1_state_machine.gif]]
**GIF.** The 10 states and a normal launch path; FIRE needs HOLD 3 s, COUNTDOWN 10 s and COUNT_OK from hardware.

## How it works (3 layers of "how?")

- **How?** SAFE → ARMED needs the D47 arming procedure, no charger, VBAT ≥ 7.0 V. ARMED → READY needs continuity PRESENT for 1 s. A fresh [[Dead-man LAUNCH button|LAUNCH]] press (released ≥ 100 ms before) → HOLD; held 3.0 s → COUNTDOWN; 10.0 s → FIRE (only if [[Hardware sequencer|COUNT_OK]] rose inside its window); 1.0 s pulse → LOCKOUT 60 s.

  - **And how does that work?** Any [[Key switch and ABORT|ABORT]], key leaving ARM, charger, VBAT < 6.8 V, continuity lost 200 ms, or failed check → ABORTED. Any FW/HW disagreement → FAULT (soft, hard or critical; critical needs service and shows SERVICE, DO NOT ARM).

    - **And how does that work?** An MCU reset in any state goes to POWER_UP and never resumes. Key in ARM at boot is a soft FAULT. The lockout start lives in an RTC backup register so a reset cannot shorten it (D61).

## Why it matters (3 layers of "why?")

- **Why?** Firmware owns information: it makes the sequence understandable and checks the hardware every pass.

  - **But why?** Storing state with its complement catches a corrupted RAM word; a single writer of the fire outputs makes them easy to review.

    - **But why?** It was model-checked together with the hardware: properties P1-P11 pass, including "no deadlock" and "a reset never resumes a sequence" ([[Formal model checking]]).

## The math
Battery thresholds (2S, 6.0-8.4 V): warn < 7.4 V, NOT READY < 7.0 V, countdown abort < 6.8 V, pack cutoff 6.0 V.

## How we used it
[[LC paper design]]; [[LC1]] firmware not written yet.

## Sources
- [[Berk launch controller paper design]]
- [[NAR safety codes]]

## Figures
![[lcp_fig_states.svg]]
![[lcp_fig_timing.svg]]

## Related
- [[Hardware sequencer]]
- [[Formal model checking]]
- [[Dead-man LAUNCH button]]
- [[Key switch and ABORT]]
- [[Continuity sense]]
- [[Window watchdog]]
- [[Status lamps]]
- [[Countdown dial]]
