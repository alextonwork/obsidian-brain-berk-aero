---
aliases:
  - "hand assembly"
  - "hand-soldering"
  - "soldering iron"
tags:
  - assembly
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Hand soldering

> [!abstract] Definition
> Soldering parts one at a time with an iron. [[Carrier v3|The carrier]] boards are designed for it: through-hole wherever possible, only three SMD parts ([[LP2985]] [[Package types|SOT-23]]-5, [[Schottky diode|BAT54S]] SOT-23, JST-GH).

## How it works (3 layers of "how?")

- **How?** Heat the pad and lead together, feed solder to the joint, not the iron.

  - **And how does that work?** For SMD caps, heat the pad, not the capacitor body (≤ 30 W iron).

    - **And how does that work?** Clean flux with IPA afterwards.

## Why it matters (3 layers of "why?")

- **Why?** bro assembles the boards himself.

  - **But why?** An iron on an [[MLCC]] body is a classic crack [[igniter|initiator]]; residual flux drives electrochemical migration ([[Electrochemical migration]]).

    - **But why?** ECSS-Q-ST-70-61 sets the high-reliability rules; the project takes the practical subset.

## How we used it
Carrier v3 SYS-004; [[Board 1]] FND-022 rules; bench lesson: solder headers, don't use loose jumpers.

## Sources
- [[ECSS-Q-ST-70-61C High reliability assembly]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Track width into a through-hole pad (14.3.5a)]]

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Hand-soldering rules for MLCCs (8.1)]]

## Related
- [[MLCC cracking]]
- [[Reflow soldering]]
- [[Staking]]
- [[Electrochemical migration]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
