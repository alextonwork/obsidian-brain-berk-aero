---
aliases:
  - "ICT"
  - "bed of nails"
  - "bed-of-nails fixture"
tags:
  - concept
  - qa
  - process
  - test
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# In-circuit test

> [!abstract] Definition
> A factory test (ICT) that presses a "bed of nails" (hundreds of spring pins) onto a board's test pads to check every part and net.

## On our boards

![[test_points_board1.gif]]
**Board 1 test points (existing vault GIF).** Probed by hand rather than on a bed-of-nails fixture.

![[ict_bed_of_nails.gif]]
**GIF.** Spring pins push up while the board is pressed down. Without support posts the board bows between supports.

## How it works (3 layers of "how?")

- **How?** The board sits on a fixture; a press pushes it down onto the spring pins.

  - **And how does that work?** Each pin pushes up with a small force, but hundreds of them add up to a large load.

    - **And how does that work?** Push-down fingers and support posts are meant to balance that load so the board stays flat.

## Why it matters (3 layers of "why?")

- **Why?** If the support is uneven, the pins bend the board between supports: [[MLCC cracking|flex cracks]] and [[FR-4 web fracture|web fractures]].

  - **But why?** The damage is often [[Latent failure|latent]]: the board passes the very test that cracked it.

    - **But why?** Fixes: support posts right under pin clusters and next to big MLCCs, and measuring board strain during fixture setup.

## How we used it
The project boards are tested by hand at [[Test points|test points]], not on a fixture. The same idea applies to hand probing: support the board, don't press a probe hard into the middle of an unsupported span.

## Sources
- https://www.youtube.com/watch?v=M8XuY3RsIKI&t=275

## Related
- [[Test points]]
- [[Board flex]]
- [[MLCC cracking]]
- [[FR-4 web fracture]]
- [[Latent failure]]
