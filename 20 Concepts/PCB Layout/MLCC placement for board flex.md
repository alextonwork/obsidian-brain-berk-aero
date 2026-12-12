---
aliases:
  - "big MLCCs away from edges"
  - "MLCC orientation"
  - "MLCC keepout"
tags:
  - layout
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

# MLCC placement for board flex

> [!abstract] Definition
> Layout rules that keep [[MLCC|ceramic capacitors]], especially big ones, out of the places where the board bends most, so they don't get [[Flex crack|flex cracks]].

## Visual

![[mlcc_placement_flex.gif]]
**GIF.** Strain is highest near edges, V-score lines and screw holes. A big MLCC: first turn it parallel to the line, then move it toward the middle.

## How it works (3 layers of "how?")

- **How?** Strain is highest near board edges, [[V-score]] and [[Breakaway tabs|breakaway]] lines, [[Mounting holes|mounting holes]] and connectors, where the board is held, snapped or pushed.

  - **And how does that work?** A chip whose long axis crosses a bend line has its two ends at different points on the curve, so they get pulled apart. Turning it parallel to the line keeps both ends at the same strain.

    - **And how does that work?** Longer chips cover more of the curve, so size matters as much as position.

## Why it matters (3 layers of "why?")

- **Why?** So: big MLCCs go away from edges, toward the middle. "Small parts in the middle, big parts at the edges" is backwards.

  - **But why?** When a big cap has to go somewhere risky, use a soft-termination part ([[MLCC terminations]]) or split it into several smaller caps.

    - **But why?** [[Board 1]] goes further: no MLCC 1210 or larger anywhere.

## How we used it
[[Board 1]] rule: no MLCC 1210 or larger; the biggest are the [[Package types|1206]] boost caps. [[LC1]] C28 (220 nF [[C0G dielectric|C0G]] capacitor) is a 1210, the most flex-sensitive chip on that board.

## How it fails if done wrong
A 1206 or 1210 placed across the bend line next to a screw hole or snap edge can crack the first time the board is screwed down or depanelled, then short its rail weeks later.

## Related
- [[MLCC cracking]]
- [[Board flex]]
- [[MLCC terminations]]
- [[Mounting holes]]
- [[Edge clearance]]
- [[Placement by noise and function]]
