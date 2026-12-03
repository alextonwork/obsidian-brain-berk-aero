---
aliases:
  - "board mounting"
  - "PCB mounting"
  - "mounting a board"
  - "mounting in a chassis"
tags:
  - concept
  - qa
  - mechanical
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# Mounting a board in a rigid chassis

> [!abstract] Definition
> Fixing a PCB to a stiff frame so it is held firmly without being bent: flat, equal-height standoffs, holes near the corners, extra support where needed, and a sensible screw order and torque.

## On our boards

![[mount_board1.png]]
**Board 1 render (r37).** Four corner holes MH1-MH4 (M3 mounting holes); 133 mm unsupported along the long side.

![[mount_cv3.png]]
**Carrier v3 render.** H1-H4 (M3 mounting holes). H1/H2 sit on the left edge 40 mm apart, H3/H4 at the right, leaving the right-hand connector column cantilevered past H3/H4.

![[mount_sequence.gif]]
**GIF.** Left: one short standoff, the board is bent as the screws tighten. Right: coplanar standoffs and a cross-pattern tightening, the board stays flat.

## How it works (3 layers of "how?")

- **How?** All standoffs the same height and the mounting surface flat, so the screws pull the board down onto them without bending it.

  - **And how does that work?** Screws at the corners, plus extra support near heavy parts and connectors. Tighten in a cross pattern: all snug first, then final torque.

    - **And how does that work?** Leave room for different thermal expansion on long boards: one hole fixed, the others slightly oversized.

## Why it matters (3 layers of "why?")

- **Why?** Mounting that bends the board loads every MLCC and solder joint all the time ([[Board flex]]).

  - **But why?** More support points shorten the unsupported span, which raises the board's natural frequency and cuts flexing in vibration.

    - **But why?** Heavy parts (big caps, modules, connectors) need support or [[Staking|staking]] so they do not rock and flex the board.

## The math
A plate's lowest natural frequency scales as $$f \propto \frac{t}{a^2}\sqrt{\frac{E}{\rho}}$$ for span $a$ and thickness $t$. Halving the span (adding a middle support) roughly quadruples $f$.

## How we used it
[[Board 1]] (74 × 140 mm, 1.6 mm) is held only at its four corners, so its longest unsupported span is 133 mm (MH1 to MH3 (M3 mounting holes)). A middle support or stiffener would be the first fix if vibration testing shows trouble ([[PCB stiffening]]).

## Related
- [[Rigid chassis]]
- [[Standoff screws]]
- [[Mounting holes]]
- [[PCB stiffening]]
- [[Flexible 3D-printed chassis]]
- [[Staking]]
- [[Board flex]]
