---
tags:
  - emc
  - signals
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Crosstalk

> [!abstract] Definition
> Unwanted signal transfer between neighbouring traces, capacitive and inductive.

## How it works (3 layers of "how?")

- **How?** Capacitive: through mutual C, proportional to dV/dt.

  - **And how does that work?** Inductive: through mutual inductance, proportional to dI/dt.

    - **And how does that work?** [[Clearance|Spacing]], a [[Solid ground plane|ground plane]] and short parallel runs reduce both.

## Why it matters (3 layers of "why?")

- **Why?** [[SPI]] clocks near analog inputs could inject counts into the ADC.

  - **But why?** Carrier [[Analog and digital zoning|zoning]] keeps SPI clocks out of the analog [[Copper pour|zone]].

    - **But why?** SCAA082A: keep clocks over unbroken planes.

## Related
- [[Capacitive coupling]]
- [[Analog and digital zoning]]
