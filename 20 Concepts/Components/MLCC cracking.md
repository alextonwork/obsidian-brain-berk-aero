---
aliases:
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

- **How?** Ceramic is strong in compression, weak in tension ([[Ceramic compression vs tension]]).

  - **And how does that work?** Board bending or a fast temperature change puts the body in tension at the termination edge.

    - **And how does that work?** A crack between electrodes of opposite polarity becomes a leakage path, then a short: on a power rail, a fire.

## Why it matters (3 layers of "why?")

- **Why?** Teverovsky's NASA papers show bigger cases (1210+) and high-CV parts crack more easily.

  - **But why?** [[Board 1]] rule: no MLCC 1210 or larger; [[LC1]] avoids maximum-CV parts.

    - **But why?** Assembly rules: preheat, cool naturally, iron on the pad, no prying the board.

## The math
Bending a board of thickness $t$ to radius $R$ stretches its surface by a strain $\varepsilon \approx \dfrac{t}{2R}$. A chip of length $L$ on that surface has its terminations pulled apart by about $$\Delta L \approx \varepsilon L = \frac{t\,L}{2R}$$ so at the same bend a 1210 ($L \approx 3.2$ mm) gets about twice the stretch of an [[Package types|0603]] ($L \approx 1.6$ mm). Ceramic takes roughly ten times more compression than tension, $\sigma_{comp} \approx 10\,\sigma_{tens}$, so the stretched side is where it breaks.

## How we used it
Board 1 FND-022 rules; [[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of|LC1 DEC-022]] (SRC-024).

## Flex cracks in plain words
- **What a [[Flex crack|flex crack]] is.** A crack caused by the board bending ([[Board flex]]), as opposed to a thermal-shock crack from soldering.
- **Length matters, not surface area.** When the board bends, the chip's two ends get pulled apart. A longer chip spans more of the curve, so its ends move further. That is why a 1210 cracks before an 0603.
- **Thicker is worse, not thinner.** A thick, stiff body can't bend with the board, so it takes the strain instead. Thin chips are not the problem.
- **Which side breaks.** The outside of the curve stretches and the inside squeezes. A cap on the stretched side gets pulled, and ceramic is weak when pulled ([[Ceramic compression vs tension]]).
- **Where it starts.** At the edge of a [[MLCC terminations|termination]] (the metal end cap that gets soldered), under the solder, running diagonally at about 45° into the ceramic.
- **Why it's dangerous.** You often can't see it. It can cross the internal plates and short the cap, which shorts whatever rail it sits on. Sometimes that only shows up later, with heat or vibration.

## Where to put big MLCCs
Short version of [[MLCC placement for board flex]]:
- Big MLCCs go **away from edges, toward the middle**. "Small parts in the middle, big parts at the edges" is backwards.
- Keep them clear of board edges, [[V-score]] and [[Breakaway tabs|breakaway]] lines, [[Mounting holes|mounting holes]] and connectors, where strain is highest.
- Turn the long axis **parallel** to any nearby bend or snap line, so both ends sit at the same point on the curve.
- If a big cap has to sit somewhere risky, use a soft-termination ("flex-term") part or split it into several smaller caps.

## Flex versus warpage
[[Board flex]] (board flexure) is bending that springs back. [[Warpage]] is a board that stays bowed. A warped board screwed down flat is being flexed the whole time.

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
- [[Board flex]]
- [[Warpage]]
- [[MLCC terminations]]
- [[Ceramic compression vs tension]]
- [[MLCC placement for board flex]]
- [[Flex crack]]
- [[V-score]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
- [[Teverovsky Cracking failures in ceramic capacitors and screening]]
