---
aliases:
  - "split plane"
  - "plane split"
  - "slots in the plane"
tags:
  - layout
  - grounding
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Plane splits

> [!abstract] Definition
> Gaps or slots that divide a ground (or power) plane into separate regions.

## On our boards

![[plane_split_return.gif]]
**GIF.** A gap in the reference plane forces the return current around it.

![[split_board1_pcb.png]]
**Board 1 PCB.** Board 1 keeps In1 as one GND plane and splits only the supply copper: 3V3_A (magenta) and 3V3_D (green) joined through FB1 (600 Ω bead).

![[split_board1_3d.png]]
**Board 1 3D.**

## How it works (3 layers of "how?")

- **How?** A signal crossing a split has no plane under it for that stretch.

  - **And how does that work?** Its [[Return current path|return current]] must go around the end of the split, enlarging the loop.

    - **And how does that work?** The two plane halves also form a slot antenna driven by that detour.

## Why it matters (3 layers of "why?")

- **Why?** SCAA082A: do not split planes, never route over a gap; place blocks so no split is needed.

  - **But why?** [[Carrier v2]] was effectively split by 1.5 m of track on each layer: SCK1 was 40 of 41 mm not over a plane ([[CV3 FND-03 Both layers carry about 1.5 m of track each, so neither GND|CV3 FND-03]]).

    - **But why?** v3 measured: SCK0 70 mm (was 91) not over plane.

## Alternatives we did not choose
- [[Split AGND and DGND planes]]

## Sources
- [[TI SCAA082A High speed layout guidelines]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Mixed analog and digital boards (13.14)]]

![[TI SCAA082A High speed layout guidelines#Do not split ground planes or route over a gap]]

## Related
- [[Solid ground plane]]
- [[Return current path]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[TI SCAA082A High speed layout guidelines]]
