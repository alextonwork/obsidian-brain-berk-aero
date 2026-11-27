---
aliases:
  - "tented vias"
  - "tenting"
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

# Tented via

> [!abstract] Definition
> A via covered by [[Solder mask|solder mask]] instead of left with exposed copper.

## On our boards

![[tent_board1_pcb.png]]
**Board 1 PCB.** Every Board 1 via is tented (r37 fab README, "Via covering: Tented"), including the residual via by C28.

![[tent_board1_3d.png]]
**Board 1 3D.** Tented vias show as bumps under green mask.

![[tented_vs_open_via.gif]]
**GIF.** Mask over a via keeps solder and contamination out of the hole.

## How it works (3 layers of "how?")

- **How?** The mask layer simply has no opening over the via.

  - **And how does that work?** JLC tents [[Via|vias]] by default when asked.

    - **And how does that work?** Holes may still be partly open from below.

## Why it matters (3 layers of "why?")

- **Why?** Prevents solder bridging to nearby [[Pad size|pads]] during [[Hand soldering|hand assembly]].

  - **But why?** Protects the plane from scratches.

    - **But why?** ECSS says no tented vias in space (trapped contaminants and outgassing), so [[Carrier v3|the carrier]] records it as a deviation ([[CV3 DEV-01 ECSS 70-12C vias not tented unless agreed deviation|CV3 DEV-01]]).

## Alternatives we did not choose
- [[Untented vias per ECSS]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Solder mask web and tented vias (7.8.2.2)]]

## Related
- [[Via]]
- [[Solder mask]]
- [[Via in pad]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
