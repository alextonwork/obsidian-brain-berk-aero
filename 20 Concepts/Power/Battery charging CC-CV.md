---
aliases:
  - "CC-CV"
  - "CC/CV"
tags:
  - power
  - battery
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Battery charging CC-CV

> [!abstract] Definition
> The standard lithium charge profile: constant current (CC) until the cell reaches its termination voltage, then constant voltage (CV) while the current tapers, ending when it falls below a termination current.

## How it works (3 layers of "how?")

- **How?** Pre-charge at low current if the cell is deeply discharged.

  - **And how does that work?** CC at the set charge current.

    - **And how does that work?** CV at VREG until current tapers to the termination threshold.

## Why it matters (3 layers of "why?")

- **Why?** CC charges fast while the cell can accept it.

  - **But why?** CV prevents over-voltage, which damages lithium cells and can cause fire.

    - **But why?** The temperature window (NTC/TS) stops charging when the cell is too cold or hot ([[NTC temperature window]]).

## Related
- [[LiHV cell]]
- [[Power path charger]]
- [[BQ25886]]
