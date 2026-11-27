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

## On our boards

![[drcgood_board1_pcb.png]]
**Board 1 PCB.** FND-001: rev A boost caps sat ~9 mm from U9 (TPS61088) VOUT and passed DRC. REV-B moved C17/C18/C19 (22 µF) to 1.8/4.1/6.4 mm.

![[drcgood_board1_3d.png]]
**Board 1 3D.** The same output caps beside U9 (TPS61088).

![[drc_vs_review_findings.gif]]
**GIF.** DRC checks geometry only; the Board 1 review still logged 9 must-fix findings on a DRC-clean board.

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
