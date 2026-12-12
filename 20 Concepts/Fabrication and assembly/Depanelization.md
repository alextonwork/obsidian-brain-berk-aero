---
aliases:
  - "depanelling"
  - "depaneling"
  - "depanelisation"
  - "depanel"
  - "panel separation"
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

# Depanelization

> [!abstract] Definition
> Separating individual boards from the production panel after assembly: snapping [[V-score]] lines, breaking [[Breakaway tabs|breakaway tabs]], or cutting with a router, saw or laser.

## Visual

![[depanelization_methods.gif]]
**GIF.** Relative board bending by method (illustrative): hand snapping is worst, routing barely bends the board.

## How it works (3 layers of "how?")

- **How?** Hand snapping is fast and free but bends the board the hardest.

  - **And how does that work?** Wheel ("pizza cutter") depanelers roll along V-score lines and bend the board much less.

    - **And how does that work?** Router or laser depaneling cuts the tabs with almost no bending, the gentlest option.

## Why it matters (3 layers of "why?")

- **Why?** It is often the single biggest flex event in a board's life ([[Board flex]]).

  - **But why?** Hand-snapping near big [[MLCC|MLCCs]] is a classic way to get [[Flex crack|flex cracks]].

    - **But why?** So either keep big caps away from separation lines or use a low-stress method.

## Related
- [[V-score]]
- [[Breakaway tabs]]
- [[Board flex]]
- [[Flex crack]]
- [[MLCC placement for board flex]]
