---
aliases:
  - "tin whiskers"
  - "whiskers"
tags:
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Metal whiskers

> [!abstract] Definition
> Hair-like metal crystals (tin, zinc, cadmium) that grow spontaneously from plated surfaces under internal stress and can short adjacent conductors.

## On our boards

![[whisker_carrier_pcb.png]]
**Carrier v3 PCB.** Board finish is leaded HASL (Pb in Sn slows whiskers); part finishes like U1 (LP2985) are not controlled.

![[whisker_carrier_3d.png]]
**Carrier v3 3D.**

![[metal_whisker_growth.gif]]
**GIF.** Whiskers grow slowly on pure tin; lead in the finish suppresses (not removes) them.

## How it works (3 layers of "how?")

- **How?** Compressive stress in the plating (from intermetallic growth, scratches, bending) is relieved by extruding a filament.

  - **And how does that work?** Pure tin finishes are most prone.

    - **And how does that work?** Whiskers can grow mm long over years.

## Why it matters (3 layers of "why?")

- **Why?** NASA's whisker appreciation paper documents satellite failures from them.

  - **But why?** Lead-free finishes raised the risk.

    - **But why?** For this project: a background risk, reviewed and recorded as not applicable to design rules.

## Sources
- [[NASA The art of metal whisker appreciation]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA The art of metal whisker appreciation#Pb in Sn is a mitigation, not an elimination]]

## Related
- [[Electrochemical migration]]
- [[Surface finish]]
- [[NASA The art of metal whisker appreciation]]
