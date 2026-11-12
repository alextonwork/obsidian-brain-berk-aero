---
aliases:
  - "DRC is not quality"
tags:
  - lesson
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# DRC passes is not the same as good

> [!abstract] Definition
> The lesson from [[Board 1]]: a board with 0 [[DRC]] errors can still be electrically bad.

## How it works (3 layers of "how?")

- **How?** DRC checks rules you wrote: [[Clearance|clearances]], connections, widths, [[Courtyard|courtyards]].

  - **And how does that work?** It cannot check rules you did not write: datasheet layout guidance, current, thermal, EMI.

    - **And how does that work?** Those need measurement against the datasheet and a human look.

## Why it matters (3 layers of "why?")

- **Why?** Board 1 rev A: DRC 0/0 yet 6 must-fix items.

  - **But why?** Every later board got a datasheet-by-datasheet layout check and geometry scripts.

    - **But why?** The walkthrough states it plainly: "DRC only proves the board is legal, not that it\'s good."

## Related
- [[DRC]]
- [[Autorouter blind spots]]
- [[Geometry checks script]]
- [[PCB evidence workflow]]
