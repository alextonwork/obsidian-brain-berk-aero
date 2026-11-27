---
aliases:
  - "NAR"
  - "NFPA 1127"
  - "range safety"
tags:
  - safety
  - standards
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Range safety codes

> [!abstract] Definition
> Hobby and amateur rocketry safety rules that set the operating envelope: NAR Model and High Power safety codes, NFPA 1127, and (for reference) the US range safety manual AFSPCMAN 91-710.

## On our boards

![[range2_lc1_pcb.png]]
**LC1 PCB.** J12 (countdown dial, 10-60 s, DEC-008) and U13 (STM32G071) firmware lockout.

![[range2_lc1_sch.png]]
**LC1 schematic.**

![[range_safety_lc1_vs_nar.gif]]
**GIF.** Code rules turned into numbers in the LC1 spec (NAR HPR Rule 6, Model Rule 4).

## How it works (3 layers of "how?")

- **How?** They set minimum distances (NAR: 15 ft for small motors), a countdown (NAR HPR: 5 s), and a wait before approaching a misfire (60 s).

  - **And how does that work?** They require the launch system to be safe until armed at the pad, with a removable safety interlock.

    - **And how does that work?** Professional range manuals set stricter rules for inhibits and independent verification.

## Why it matters (3 layers of "why?")

- **Why?** [[LC1]]'s 60 s lockout and 10 s minimum countdown come from these codes (with margin).

  - **But why?** The [[Key switch and ABORT|key switch]] is the removable interlock.

    - **But why?** They are what a launch-site safety officer will check.

## The math
LC1 vs NAR: countdown ≥ 10 s (NAR 5 s); lockout 60 s (NAR wait 60 s).

## Sources
- [[NAR safety codes]]
- [[NFPA 1127 Code for High Power Rocketry]]
- [[AFSPCMAN 91-710 Vol 3 range safety]]

## Related
- [[Launch controller state machine]]
- [[Key switch and ABORT]]
- [[Countdown dial]]
