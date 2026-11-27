---
aliases:
  - "autorouter"
  - "autorouting"
tags:
  - layout
  - process
  - lesson
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Autorouter blind spots

> [!abstract] Definition
> What an autorouter ([[Freerouting]] here) does not know: [[Hot loop|hot loops]], [[Return current path|return paths]], analog criticality, current capacity, thermal, mechanical stress.

## On our boards

![[autorouter_board1_pcb.png]]
**Board 1 PCB.** The boost hot loop (U9, L_BOOST1 (1 µH), C17 (22 µF)) was kept small by hand; an autorouter does not rank loop area.

![[autorouter_board1_3d.png]]
**Board 1 3D.**

![[autorouter_loop_area.gif]]
**GIF.** A DRC-clean autorouted path can still enclose a large current loop.

## How it works (3 layers of "how?")

- **How?** It sees nets and clearance rules only.

  - **And how does that work?** It treats a 5 A net like a signal unless told.

    - **And how does that work?** It optimises completion and length, not [[Loop inductance|loop area]] or layer changes.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] rev A passed [[DRC]] but failed its datasheets ([[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces|B1 FND-001]]–[[B1 FND-003 Charger no VBUS cap; SW as thin traces across layers|B1 FND-003]]).

  - **But why?** Root cause in the audit: "the autorouter treated power nets like signals".

    - **But why?** So power and analog are placed and routed by script or hand first, then the router fills in.

## Related
- [[Freerouting]]
- [[DRC passes is not the same as good]]
- [[Hot loop]]
