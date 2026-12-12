---
aliases:
  - "flex crack"
  - "flex cracks"
  - "flex cracking"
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

# Flex crack

> [!abstract] Definition
> A crack in a [[MLCC|ceramic chip capacitor]] caused by the board bending ([[Board flex]]), as opposed to a thermal-shock crack from soldering. It starts at the edge of a [[MLCC terminations|termination]] and runs diagonally into the ceramic.

## Visual

![[flex_crack_45deg.gif]]
**GIF.** Bending pulls the chip's ends apart; the crack starts at the termination edge and runs about 45° into the ceramic.

## How it works (3 layers of "how?")

- **How?** Bending pulls the two ends of the chip apart, and the strain piles up at the termination edge under the solder fillet.

  - **And how does that work?** Ceramic is weak in tension ([[Ceramic compression vs tension]]), so a crack starts there and runs at about 45° into the body.

    - **And how does that work?** If it crosses plates of opposite polarity, moisture and voltage slowly grow a conductive path through it.

## Why it matters (3 layers of "why?")

- **Why?** You often cannot see it: it hides under the solder and the end cap.

  - **But why?** The cap may test fine, then short weeks later with heat or vibration, shorting whatever rail it sits on.

    - **But why?** So prevention (chip size, [[Placement by noise and function|placement]], handling) matters more than inspection ([[MLCC placement for board flex]]).

## The math
The stretch across a chip of length $L$ on a board of thickness $t$ bent to radius $R$: $$\Delta L \approx \frac{t\,L}{2R}$$ Double the length ([[Package types|0603]] → 1210) and the stretch doubles.

## How we used it
[[Board 1]] rule: no MLCC 1210 or larger. [[LC1]] C28 (220 nF [[C0G dielectric|C0G]] capacitor) is a 1210, the most flex-sensitive chip on that board.

## Related
- [[MLCC cracking]]
- [[Board flex]]
- [[MLCC terminations]]
- [[Ceramic compression vs tension]]
- [[MLCC placement for board flex]]
- [[V-score]]
