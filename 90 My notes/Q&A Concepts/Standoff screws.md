---
aliases:
  - "standoff"
  - "standoffs"
  - "PCB standoffs"
  - "M3 standoff"
  - "spacer"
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

# Standoff screws

> [!abstract] Definition
> Threaded spacers (brass, steel or nylon) that hold a PCB at a fixed height off a chassis or another board, fastened with screws through the board's [[Mounting holes|mounting holes]].

## On our boards

![[mount_board1.png]]
**Board 1 render (r37).** MH1-MH4 (M3 mounting holes), 3.5 mm from each corner. The longest unsupported span, MH1 to MH3, is 133 mm.

![[mount_lc1.png]]
**LC1 render (run 26).** H1-H4 (M3 mounting holes), 3.5 mm in from each corner, 123 × 93 mm apart.

![[standoff_uneven.gif]]
**GIF.** Four standoffs, one 0.5 mm short. Tightening its screw pulls that corner down and bends the board.

## How it works (3 layers of "how?")

- **How?** A screw goes through the mounting hole into the standoff, and the standoff screws or threads into the chassis.

  - **And how does that work?** The standoff face (and a washer under the screw head) spreads the clamping force over the pad around the hole.

    - **And how does that work?** Male-female standoffs stack boards on top of each other.

## Why it matters (3 layers of "why?")

- **Why?** If standoffs are different heights or the surface is not flat, tightening the screws bends the board to meet them ([[Board flex]]).

  - **But why?** Over-tightening bends the board locally around the hole ([[PCB edge strain]]), cracking nearby MLCCs and resin webs.

    - **But why?** Metal standoffs can tie board ground to the chassis ([[Chassis bond]]); use nylon or insulating washers where that must not happen.

## How we used it
[[Board 1]]: four M3 holes MH1-MH4 (M3 mounting holes), 3.5 mm in from each corner. [[LC1]]: H1-H4 (M3 mounting holes), also 3.5 mm in. [[Carrier v3]]: H1-H4 (M3 mounting holes); H3 is the plated one.

## Related
- [[Mounting holes]]
- [[Mounting a board in a rigid chassis]]
- [[Heat-set brass insert]]
- [[PCB edge strain]]
- [[Chassis bond]]
- [[Board flex]]
