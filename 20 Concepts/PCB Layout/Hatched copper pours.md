---
aliases:
  - "hatched pour"
  - "hatching"
tags:
  - layout
  - fab
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Carrier v3]]"
---

# Hatched copper pours

> [!abstract] Definition
> Pours made of a crosshatch grid instead of solid copper.

## On our boards

![[hatched_vs_solid_pour.gif]]
**GIF.** Hatched pours trade copper for flex/weight. Not on our boards: every zone on Board 1, LC1 and Carrier v3 is solid fill.

## How it works (3 layers of "how?")

- **How?** Copper lines in a mesh.

  - **And how does that work?** Less copper area.

    - **And how does that work?** ECSS 70-12C 7.6: large planes should be hatched for venting.

## Why it matters (3 layers of "why?")

- **Why?** In vacuum, solid planes can trap moisture that outgasses and delaminates.

  - **But why?** Hatching raises plane impedance about 2.5× (SRC-010 7.6 note).

    - **But why?** Ground use does not have vacuum, so [[Carrier v3|the carrier]] stays solid ([[CV3 DEV-02 ECSS 70-12C large pours hatched deviation|CV3 DEV-02]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Hatched copper planes (7.6a)]]

## Related
- [[Copper pour]]
- [[Solid ground plane]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
