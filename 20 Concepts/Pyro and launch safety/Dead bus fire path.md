---
aliases:
  - "dead bus"
  - "hardware owns energy and time"
  - "fire path"
tags:
  - safety
  - architecture
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Dead bus fire path

> [!abstract] Definition
> The [[LC1]] [[LC paper design|paper design]]'s thesis: **the fire path is a dead bus except inside one hardware-bounded window that only a continuous human press can open.** "Hardware owns energy and time; firmware owns information."

## On our boards

![[deadbus_lc1_pcb.png]]
**LC1 PCB.** KEY_SENSE (green, one 1.5 mm track, DEC-025) joins J5 (KEY NO) to J6 (ABORT NC); VINT (magenta) feeds the eFuse and ARM LDO.

![[deadbus_lc1_sch.png]]
**LC1 schematic.**

![[dead_bus_fire_path.gif]]
**GIF.** Contacts carry the fire current itself, so no logic can energise the bus with the key out.

## How it works (3 layers of "how?")

- **How?** Energy: the key's NO contact and ABORT's NC contact are in series with the fire current, ahead of the [[eFuse]], so key out or ABORT pressed removes energy mechanically ([[Key switch and ABORT]]).

  - **And how does that work?** Time: the [[TPS26636|high-side eFuse]] is enabled only by HS_EN = USED ∧ NOT_EXPIRED ∧ COUNT_OK ∧ [[Window watchdog|WDOG_OK]] and the low-side FET only by LS_GATE = COUNT_OK ∧ FIRE_CMD ∧ WDOG_OK ∧ PRESSED, all hardware ([[Hardware sequencer]]).

    - **And how does that work?** Information: firmware runs the countdown, display, lamps and checks, but its outputs (FIRE_REQ edge, FIRE_CMD level) are only two of the inputs to the AND gates; it cannot open the window alone.

## Why it matters (3 layers of "why?")

- **Why?** A firmware bug is the most likely failure in a hobby launch controller; the design makes a bug unable to fire without a human pressing [[Dead-man LAUNCH button|LAUNCH]] for at least 8.3 s.

  - **But why?** Two independent switches (high side and low side) mean one shorted transistor is not enough to fire ([[Cut set]]).

    - **But why?** It was proved, not just argued: the [[Formal model checking]] found no first-order cut set.

## How we used it
LC paper design (frozen Berk submission) and LC1 PCB.

## Alternatives we did not choose
- [[Relay and MCU launch controller]]

## Sources
- [[Berk launch controller paper design]]
- [[NASA LaRC pyro firing circuit design]]
- [[AFSPCMAN 91-710 Vol 3 range safety]]

## Figures
![[lcp_fig_block.svg]]
![[lcp_fig_schematic.svg]]

## Related
- [[Hardware sequencer]]
- [[Key switch and ABORT]]
- [[Fire window one-shot]]
- [[Dead-man LAUNCH button]]
- [[Cut set]]
- [[Separation of measurement and firing]]
