---
aliases:
  - "hotkeys"
  - "KiCad shortcuts"
tags:
  - tooling
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# KiCad hotkeys

> [!abstract] Definition
> The PCB editor shortcuts used in the walkthroughs.

## How it works (3 layers of "how?")

- **How?** **Ctrl+Shift+F** find a reference (e.g. U9). **Ctrl+click** a pad highlights its net (again to clear). **+ / −** step through copper layers. **Ctrl+H** high-contrast (only the active layer bright).

  - **And how does that work?** **B** refill [[Copper pour|zones]], **Ctrl+B** unfill to see tracks underneath. **X** route, **U** select whole trace, **Delete** remove it. **Inspect > Design Rules Checker** for [[DRC]]; in the schematic **Inspect > Electrical Rules Checker**.

    - **And how does that work?** Typical review: Ctrl+click the U9 SW net and check it is short and fat; check the output caps sit beside the pins; select In1 + Ctrl+H to confirm no tracks on the [[Solid ground plane|ground plane]].

## Why it matters (3 layers of "why?")

- **Why?** bro asked for hotkeys in every instruction.

  - **But why?** They make each audit claim checkable in seconds.

    - **But why?** High-contrast layer view is how you see plane cuts.

## Related
- [[Board 1 layout walkthrough]]
- [[DRC]]
