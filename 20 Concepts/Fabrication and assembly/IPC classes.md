---
aliases:
  - "IPC Class 2"
  - "IPC Class 3"
  - "IPC-6012"
tags:
  - standards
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

# IPC classes

> [!abstract] Definition
> IPC-A-600/610 product classes: **Class 1** general electronics, **Class 2** dedicated service (most commercial), **Class 3** high-reliability (life support, aerospace). They set workmanship and acceptance criteria.

## On our boards

![[ipc_board1_pcb.png]]
**Board 1 PCB.** All three boards are ordered as IPC Class 2 (JLC standard): dedicated-service electronics, no coupons or Class 3 inspection.

![[ipc_board1_3d.png]]
**Board 1 3D.**

![[ipc_class2_annular_ring_board1.gif]]
**GIF.** Annular ring $=(D_{pad}-D_{hole})/2$ of every Board 1 via; JLC via minimum is 0.05 mm (0.15 mm applies to plated component holes).

## How it works (3 layers of "how?")

- **How?** A class sets minimum [[Annular ring|annular ring]], plating thickness, solder fillet requirements.

  - **And how does that work?** Fabs quote Class 2 by default (JLC).

    - **And how does that work?** Space standards (ECSS, NASA-STD-8739) go beyond Class 3.

## Why it matters (3 layers of "why?")

- **Why?** The project reads ECSS and NASA documents as rationale, not as compliance targets.

  - **But why?** Ordering at Class 2 from JLC is a known, documented gap versus space practice.

    - **But why?** Where a rule is cheap (teardrops, [[Tented via|tented vias]] decisions, [[MLCC]] size limits) the project adopts it anyway.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[GSFC-STD-8001 QA requirements for PCBs#IPC-2221 Class 3 design (5.1.1)]]

## Related
- [[JLC capabilities]]
- [[GSFC-STD-8001 QA requirements for PCBs]]
