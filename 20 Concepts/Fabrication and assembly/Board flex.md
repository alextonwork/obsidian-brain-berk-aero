---
aliases:
  - "board flexure"
  - "PCB flex"
  - "PCB flexure"
  - "PCB bending"
  - "board bending"
tags:
  - mechanical
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Board flex

> [!abstract] Definition
> Bending of a PCB under a load that springs back when the load is removed. Also called **board flexure**. The capacitor damage it causes is a **[[Flex crack|flex crack]]** ([[MLCC cracking]]).

## Visual

![[board_flex_strain.gif]]
**GIF.** Bending stretches the outside of the curve (tension) and squeezes the inside (compression). Surface strain $\varepsilon \approx t/(2R)$.

## How it works (3 layers of "how?")

- **How?** Bending stretches the outside of the curve and squeezes the inside; the middle of the board (the neutral axis) does neither.

  - **And how does that work?** Surface strain grows as the bend gets tighter: $\varepsilon \approx t/(2R)$ for board thickness $t$ and bend radius $R$.

    - **And how does that work?** Strain is highest where the board is held, snapped or pushed: edges, [[V-score]] and [[Breakaway tabs|breakaway]] lines, screw holes and connectors.

## Why it matters (3 layers of "why?")

- **Why?** Common causes: snapping boards out of a panel ([[Depanelization]]), screwing a board onto uneven standoffs, pushing connectors in, test fixtures pressing on it, and prying during rework.

  - **But why?** Parts that cannot bend with the board (ceramic chips, big solder joints) take the strain instead.

    - **But why?** The result is [[Flex crack|flex cracks]] in capacitors and cracked [[Solder joint fatigue|solder joints]], often invisible until later.

## The math
Surface strain for a board of thickness $t$ bent to radius $R$: $$\varepsilon \approx \frac{t}{2R}$$ A 1.6 mm board bent to $R = 500$ mm gives $\varepsilon \approx 0.0016$ (0.16 %). The stretch across a chip of length $L$ is $\Delta L \approx \varepsilon L$, so longer chips get stretched more.

## How we used it
[[Board 1]]: no [[MLCC]] 1210 or larger, and no prying the board during assembly. [[Placement by noise and function|Placement]] rules are in [[MLCC placement for board flex]].

## How it fails if done wrong
Flex cracks in MLCCs, cracked solder joints, lifted [[Pad size|pads]]. The board usually still works on the bench, which is what makes it dangerous.

## Related
- [[Warpage]]
- [[MLCC cracking]]
- [[MLCC placement for board flex]]
- [[Ceramic compression vs tension]]
- [[Mounting holes]]
- [[Staking]]
