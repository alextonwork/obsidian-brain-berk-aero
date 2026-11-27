---
aliases:
  - "lead-free HASL"
  - "hot air solder levelling"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# HASL

> [!abstract] Definition
> Hot-air solder levelling: the board is dipped in molten (lead-free) solder and excess blown off with hot air knives.

## On our boards

![[hasl_carrier_pcb.png]]
**Carrier v3 PCB.** J6 (2.54 mm pitch socket): big pads and holes that suit leaded HASL.

![[hasl_carrier_3d.png]]
**Carrier v3 3D.** J6 and its neighbours.

![[hasl_vs_enig_pad_profile.gif]]
**GIF.** A HASL pad is domed, ENIG is flat: HASL is fine for through-hole and coarse pitch, not for fine-pitch parts.

## How it works (3 layers of "how?")

- **How?** Solder wets all exposed copper.

  - **And how does that work?** Air knives level it, imperfectly.

    - **And how does that work?** The result is a solder-coated pad with a domed profile.

## Why it matters (3 layers of "why?")

- **Why?** Cheapest and most robust finish; JLC default.

  - **But why?** Fine for through-hole and coarse SMD ([[Carrier v3|carrier v3]]).

    - **But why?** Domes cause problems on fine-pitch [[Package types|LGA]]/QFN.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA The art of metal whisker appreciation#Pb in Sn is a mitigation, not an elimination]]

## Related
- [[Surface finish]]
- [[ENIG]]
- [[NASA The art of metal whisker appreciation]]
