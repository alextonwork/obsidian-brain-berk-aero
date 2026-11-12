---
aliases:
  - "sliver"
tags:
  - fab
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Slivers

> [!abstract] Definition
> Very thin copper or solder-mask features that can peel or break off during fabrication.

## How it works (3 layers of "how?")

- **How?** Created where pours squeeze between [[Pad size|pads]].

  - **And how does that work?** ECSS 70-12C 7.7a: copper and dielectric features ≥ 0.1 mm.

    - **And how does that work?** [[Copper pour|Zone]] minimum width (carrier 0.2 mm) prevents them.

## Why it matters (3 layers of "why?")

- **Why?** A loose sliver can short two nets.

  - **But why?** [[Solder mask|Mask]] slivers lift and expose copper.

    - **But why?** So minimum widths are set in the board rules.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No slivers under 0.1 mm (7.7a)]]

## Related
- [[Copper islands]]
- [[Solder mask]]
- [[CV3 LR-07 Copper and dielectric features ge 0.1 mm]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
