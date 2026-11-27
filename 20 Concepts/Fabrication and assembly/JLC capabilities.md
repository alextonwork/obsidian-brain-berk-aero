---
aliases:
  - "JLC limits"
  - "JLCPCB capabilities"
  - "JLC standard capability"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# JLC capabilities

> [!abstract] Definition
> JLCPCB's published manufacturing limits for standard orders: minimum track/space, drill, [[Annular ring|annular ring]], via-to-via, copper-to-edge, silkscreen size and slot widths.

## On our boards

![[jlccap_lc1_pcb.png]]
**LC1 PCB.** U13 (STM32G071, 0.5 mm pitch) is the densest area; tracks and gaps must stay above JLC limits (track/gap $\ge 0.09$ mm).

![[jlc_capabilities_board1_vs_limits.gif]]
**GIF.** Board 1 smallest track, via pad, drill and ring beside the JLC published minimums.

## How it works (3 layers of "how?")

- **How?** Published as a capabilities table on their website.

  - **And how does that work?** `tools/jlc_precheck` encodes the limits that matter and checks every push in CI.

    - **And how does that work?** Board rules ([[LC1 DEC-012 Net classes FIRE 0.8 mm 0.2 mm clearance 1.0-0.5 mm vias|LC1 DEC-012]]): 0.15 mm minimum clearance and track, 0.3 mm minimum hole.

## Why it matters (3 layers of "why?")

- **Why?** JLC has no public [[JLC DFM|DFM]] API, so a local check catches capability hits before the one web upload per [[Release package|release candidate]].

  - **But why?** Designing at the limit invites yield problems; designing comfortably inside it is free on these boards.

    - **But why?** Some flags are expected (stock [[Footprint|footprints]], same-net features) and get explained, not fixed.

## How we used it
All three boards (CI [[Continuous integration|jlc_precheck]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-61C High reliability assembly#Lead-free soldering is out of scope]]

![[GSFC-STD-8001 QA requirements for PCBs#IPC-2221 Class 3 design (5.1.1)]]

## Related
- [[JLC DFM]]
- [[Custom design rules]]
- [[Continuous integration]]
- [[ECSS-Q-ST-70-61C High reliability assembly]]
- [[GSFC-STD-8001 QA requirements for PCBs]]
