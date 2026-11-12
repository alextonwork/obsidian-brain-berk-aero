---
aliases:
  - "lamps"
  - "HOT lamp"
  - "LEDs"
  - "lamp row"
tags:
  - ui
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Status lamps

> [!abstract] Definition
> [[LC1]]'s twelve front-panel LEDs in one row, in panel order: POWER, CHG, ARMED, HOT, SAFE, CONT green, CONT red, READY, HOLD, COUNTDOWN, [[Key switch and ABORT|ABORT]], FAULT.

## How it works (3 layers of "how?")

- **How?** Four are hardware-driven: POWER (MAIN rail), ARMED (ARM rail), HOT (FIRE+ above about 4.5 V) and CHG (charger STAT).

  - **And how does that work?** Seven are firmware-driven state lamps (CONT is bicolour, so eight LEDs).

    - **And how does that work?** They sit on the board edge so light pipes line up with one panel row.

## Why it matters (3 layers of "why?")

- **Why?** Hardware lamps tell the truth even if firmware is wrong: if HOT is lit, the terminals are live, whatever the display says.

  - **But why?** This follows "hardware owns energy, firmware owns information".

    - **But why?** Lamps work in low light where the reflective display does not.

## How we used it
LC1 D1-D20, [[LC1 DEC-016 Front-panel lamp row of 12 LEDs on the board edge, in panel|DEC-016]], [[LC paper design|paper design]] changes item 5.

## Figures
![[lcp_fig_panel.svg]]

## Related
- [[LC1]]
- [[Memory LCD]]
- [[Launch controller state machine]]
