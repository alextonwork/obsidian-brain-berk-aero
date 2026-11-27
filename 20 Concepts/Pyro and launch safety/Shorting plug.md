---
aliases:
  - "shunt plug"
tags:
  - safety
  - pyro
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[Board 1]]"
---

# Shorting plug

> [!abstract] Definition
> A plug that shorts the [[igniter]] leads together (and often to ground) while the vehicle is handled, so no induced current or static can develop a voltage across the bridgewire.

## On our boards

![[short_lc1_pcb.png]]
**LC1 PCB.** J7 (PAD LEADS). LC1 has no on-board shorting plug or relay (FND-022, FND-046); a shorting-clip procedure covers handling.

![[short_lc1_sch.png]]
**LC1 schematic.**

![[shorting_plug_induced.gif]]
**GIF.** A short across the leads leaves no voltage for RF or static to develop across the bridgewire.

## How it works (3 layers of "how?")

- **How?** Leads are shorted at the pad until arming.

  - **And how does that work?** A short across the bridgewire means any induced current goes around it, not through it.

    - **And how does that work?** It is removed as a deliberate last step.

## Why it matters (3 layers of "why?")

- **Why?** RF, static and induced currents are the main unintended-ignition mechanisms in handling.

  - **But why?** It complements an [[Arming plug|arming plug]], which removes energy but leaves the leads floating.

    - **But why?** The [[LC1]] [[LC paper design|paper design]] keeps igniter leads twisted (less induced pickup) and relies on the key and [[Key switch and ABORT|ABORT]] for energy removal.

## How we used it
Recommended field practice; not a board part.

## Sources
- [[NASA LaRC pyro firing circuit design]]
- [[NFPA 1127 Code for High Power Rocketry]]

## Related
- [[Arming plug]]
- [[Static bleed]]
- [[igniter]]
