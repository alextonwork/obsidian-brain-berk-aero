---
aliases:
  - "layout walkthrough"
tags:
  - layout
  - board1
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Board 1 layout walkthrough

> [!abstract] Definition
> The guided tour of [[Board 1]]: why each block sits where it does (from `board1/LAYOUT_WALKTHROUGH.md`).

![[board1_full_after.png]]

## How it works (3 layers of "how?")

- **How?** [[Stackup]] first: F.Cu signals + [[Copper pour|pour]], In1 solid GND, In2 signals + pour, B.Cu signals + pour.

  - **And how does that work?** Then [[Placement by noise and function|placement]] top to bottom: ports, [[SYNC link Board 1 to box|J_BOX1]], radio, sensors, GPS at the right edge, pyro middle-right, power at the bottom, [[Teensy 4.1|Teensy]] lower-left.

    - **And how does that work?** Then routing: [[Freerouting]] on F/In2/B, a path-finder for leftovers, signals 0.2 mm, power 0.5 mm or pours, pyro 1.0 mm (0.6 min).

## Why it matters (3 layers of "why?")

- **Why?** Each placement shortens one loop or increases one distance.

  - **But why?** [[DRC]] only proves legality, so the walkthrough has an "honest list" of what still needs a human look.

    - **But why?** The rework superseded parts of it; where it disagrees, the board and the rework doc win.

**[[KiCad 7 versus KiCad 10|KiCad]] keys used while reading:** Ctrl+Shift+F find a ref · Ctrl+click a pad to highlight its net · +/− step layers · Ctrl+H high-contrast · Ctrl+B unfill zones, B refill · Alt+3 3D view.

## Related
- [[Placement by noise and function]]
- [[Solid ground plane]]
- [[Autorouter blind spots]]
- [[KiCad hotkeys]]
