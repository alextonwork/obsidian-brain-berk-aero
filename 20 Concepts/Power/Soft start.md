---
aliases:
  - "soft-start"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Soft start

> [!abstract] Definition
> A converter or switch feature that ramps its output up slowly at turn-on.

## How it works (3 layers of "how?")

- **How?** A capacitor on the SS pin is charged by a small current source.

  - **And how does that work?** The reference the regulator follows rises with the SS voltage.

    - **And how does that work?** So the output climbs over milliseconds instead of microseconds.

## Why it matters (3 layers of "why?")

- **Why?** It limits inrush into output capacitors.

  - **But why?** It prevents the input from sagging and resetting the system at turn-on.

    - **But why?** [[Board 1]]: 47 nF on [[TPS61088]] SS gives about 11 ms.

## Related
- [[Inrush current]]
- [[Boost converter]]
