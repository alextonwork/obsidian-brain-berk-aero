---
aliases:
  - "Schottky"
  - "Schottkys"
  - "SS14"
  - "BAT54W"
  - "BAT54S"
tags:
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Schottky diode

> [!abstract] Definition
> A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode.

## How it works (3 layers of "how?")

- **How?** A metal-semiconductor junction conducts by majority carriers only.

  - **And how does that work?** No minority-carrier storage, so no reverse-recovery delay.

    - **And how does that work?** Leakage rises steeply with temperature.

## Why it matters (3 layers of "why?")

- **Why?** Flyback clamps need fast turn-on ([[Board 1]] D3/D4).

  - **But why?** Low drop matters in the continuity source (BAT54W on [[LC1]]) and OR-ing.

    - **But why?** Leakage is why the fire-window discharge diode is a BAS116 (PN, 5 nA) instead.

## Related
- [[Flyback diode]]
- [[Schottky OR diode]]
- [[TVS diode]]
