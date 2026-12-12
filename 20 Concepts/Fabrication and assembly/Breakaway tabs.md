---
aliases:
  - "breakaway tab"
  - "mouse bites"
  - "mouse bite"
  - "tab routing"
  - "perforated tabs"
tags:
  - fab
  - mechanical
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Breakaway tabs

> [!abstract] Definition
> Small bridges of board that hold a PCB in its panel, usually perforated with a row of small holes (**mouse bites**) so they snap off cleanly. Used when the board is not rectangular or [[V-score]] lines will not fit.

## Visual

![[breakaway_tabs.gif]]
**GIF.** Tabs with mouse-bite holes hold the board in its frame until they are snapped or cut.

## How it works (3 layers of "how?")

- **How?** The fab routes around the [[Board outline|board outline]], leaving a few short tabs joining it to the panel frame.

  - **And how does that work?** A row of small drilled holes across each tab weakens it, like perforated paper.

    - **And how does that work?** After assembly the tabs are snapped or cut, leaving small bumps on the edge that can be sanded off.

## Why it matters (3 layers of "why?")

- **Why?** Snapping a tab bends the board locally around it, so the area next to each tab sees high strain ([[Board flex]]).

  - **But why?** [[MLCC|MLCCs]] near a tab can get [[Flex crack|flex cracks]] during [[Depanelization|depanelling]].

    - **But why?** So keep big MLCCs away from tab locations, and cut tabs rather than snap them when parts are close.

## Related
- [[V-score]]
- [[Depanelization]]
- [[Board flex]]
- [[Flex crack]]
- [[Board outline]]
