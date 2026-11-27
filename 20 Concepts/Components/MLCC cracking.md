---
aliases:
  - "flex crack"
  - "cracked capacitor"
  - "capacitor cracking"
tags:
  - reliability
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# MLCC cracking

> [!abstract] Definition
> Cracks in a [[MLCC|ceramic capacitor]] body from board flex (flex cracks, at the terminations) or thermal shock (from soldering). A cracked MLCC may work at first, then fail short as moisture and bias grow a conductive path.

## On our boards

![[mlcc_crack_lc1_pcb.png]]
**LC1 PCB.** C28 (220 nF, 1210) is the longest ceramic chip on the board, so the most flex-sensitive.

![[mlcc_crack_lc1_sch.png]]
**LC1 schematic.** C28 (220 nF C0G) in the fire-window timer.

![[mlcc_crack_board1_pcb.png]]
**Board 1 PCB.** C47 (10 µF 1206) near the pyro terminals, the largest MLCC there.

![[mlcc_crack_board1_3d.png]]
**Board 1 3D.** C47 in the r37 render.

![[mlcc_cracking_flex.gif]]
**GIF.** As the board bends, the strain across a chip grows with its length, so the 1210 cracks before the 0603.

## How it works (3 layers of "how?")

- **How?** Ceramic is strong in compression, weak in tension.

  - **And how does that work?** Board bending or a fast temperature change puts the body in tension at the termination edge.

    - **And how does that work?** A crack between electrodes of opposite polarity becomes a leakage path, then a short: on a power rail, a fire.

## Why it matters (3 layers of "why?")

- **Why?** Teverovsky's NASA papers show bigger cases (1210+) and high-CV parts crack more easily.

  - **But why?** [[Board 1]] rule: no MLCC 1210 or larger; [[LC1]] avoids maximum-CV parts.

    - **But why?** Assembly rules: preheat, cool naturally, iron on the pad, no prying the board.

## How we used it
Board 1 FND-022 rules; [[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of|LC1 DEC-022]] (SRC-024).

## Sources
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
- [[Teverovsky Cracking failures in ceramic capacitors and screening]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Larger chips crack more (1210 rule of thumb)]]

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Hand-soldering rules for MLCCs (8.1)]]

![[Teverovsky Cracking failures in ceramic capacitors and screening#Conclusion]]

## Related
- [[MLCC]]
- [[Hand soldering]]
- [[Reflow soldering]]
- [[Solder joint fatigue]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
- [[Teverovsky Cracking failures in ceramic capacitors and screening]]
