---
aliases:
  - "1 oz copper"
  - "oz copper"
  - "inner copper"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Copper weight

> [!abstract] Definition
> PCB copper thickness given as ounces per square foot: 1 oz ≈ 35 µm, 0.5 oz ≈ 17.5 µm.

## How it works (3 layers of "how?")

- **How?** Outer layers start thin and are plated up.

  - **And how does that work?** Inner layers are laminated foil, often 0.5 oz by default at JLC.

    - **And how does that work?** Resistance and current capacity scale with thickness.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] charger SW runs on In2, so inner weight matters: 0.5 oz ≈ 3.5 mΩ, 30 mW at 3 A.

  - **But why?** bro chose 1 oz inner at order (2026-11-08) ([[B1 UNK-011 Inner copper weight at the fab|B1 UNK-011]]).

    - **But why?** The GPS [[Microstrip impedance|50 Ω]] calculation also assumes the outer copper thickness.

## Related
- [[Trace current capacity]]
- [[Stackup]]
- [[JLC04161H-7628 stackup]]
