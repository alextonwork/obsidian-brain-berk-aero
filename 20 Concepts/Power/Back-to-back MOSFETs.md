---
aliases:
  - "common-drain FETs"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Back-to-back MOSFETs

> [!abstract] Definition
> Two N-channel [[MOSFET|MOSFETs]] in series with their drains (or sources) joined, so their body diodes point opposite ways and the pair can block current in **both** directions.

## How it works (3 layers of "how?")

- **How?** A single MOSFET always conducts through its body diode in one direction.

  - **And how does that work?** Putting a second one reversed blocks that diode path.

    - **And how does that work?** The protection IC drives each gate separately: one for charge, one for discharge.

## Why it matters (3 layers of "why?")

- **Why?** A pack must be able to stop both charging and discharging.

  - **But why?** Common-drain lets both sources sit at the low side for easy gate drive.

    - **But why?** [[LC1]] uses 2 × CSD17577Q3A ([[LC1 DEC-004 Pack protection FETs SiS444DN replaced by CSD17577Q3A (SON|LC1 DEC-004]]).

## Related
- [[Battery protection IC]]
- [[MOSFET]]
