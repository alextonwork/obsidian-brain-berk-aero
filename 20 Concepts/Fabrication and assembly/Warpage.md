---
aliases:
  - "warp"
  - "board warp"
  - "bow and twist"
  - "PCB warpage"
tags:
  - mechanical
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Warpage

> [!abstract] Definition
> A board that stays bowed or twisted with no load on it. IPC calls it **bow and twist**. Different from [[Board flex]], which springs back when the load goes away.

## Visual

![[warpage_bow.gif]]
**GIF.** A warped board stays bowed with no load on it. Bow $= h/L \times 100\,\%$; IPC-6012 allows 0.75 % with SMT parts.

## How it works (3 layers of "how?")

- **How?** Bow: the board curves like part of a cylinder. Twist: one corner lifts off a flat surface.

  - **And how does that work?** Common causes: copper spread unevenly between layers, an unbalanced [[Stackup|stackup]], and heat from reflow or hot-plate assembly.

    - **And how does that work?** The board settles into whatever shape relieves its internal stresses.

## Why it matters (3 layers of "why?")

- **Why?** A warped board can lift parts off their paste during reflow, giving open or weak joints.

  - **But why?** Screwing a warped board down flat flexes it the whole time, a steady load on every [[MLCC]] ([[MLCC cracking]]).

    - **But why?** So balanced copper and a symmetric stackup matter mechanically, not just electrically.

## The math
Bow and twist is given as a percentage of board length: $$\text{bow} = \frac{h_{max}}{L} \times 100\,\%$$ [[IPC classes|IPC-6012]] allows 0.75 % for boards with surface-mount parts (1.5 % otherwise). For a 140 mm board that is about 1 mm.

## How we used it
[[Board 1]] is 74 × 140 mm, so about 1 mm of bow along its length is the IPC limit.

## Related
- [[Board flex]]
- [[MLCC cracking]]
- [[Stackup]]
- [[Reflow soldering]]
- [[Copper pour]]
