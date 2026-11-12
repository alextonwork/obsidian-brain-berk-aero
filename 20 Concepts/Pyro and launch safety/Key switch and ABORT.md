---
aliases:
  - "key switch"
  - "ABORT"
  - "ABORT button"
  - "key"
  - "VINT"
  - "ZB5AS844"
tags:
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Key switch and ABORT

> [!abstract] Definition
> The two mechanical controls in series with the fire current. The **key** (NO contact) must be in ARM; **ABORT** (a latching turn-to-release mushroom, ZB5AS844, NC contact) must be released. The node after them, VINT, also feeds the [[TPS70933|ARM LDO]].

## How it works (3 layers of "how?")

- **How?** POWER → F1 8 A fuse → KEY (NO) → KEY_SENSE tap → ABORT (NC) → VINT → [[eFuse]] and ARM LDO.

  - **And how does that work?** Arming procedure (D47): latch ABORT, turn the key to ARM (firmware sees key in ARM, ABORT NO closed, no ARM rail), then twist ABORT out (ARM rail appears). This proves ABORT works at every arming.

    - **And how does that work?** Pressing ABORT opens the [[Dead bus fire path|fire path]] and kills the ARM rail with the same contact. Key NO and NC contacts are both read; disagreement is FAULT (D36).

## Why it matters (3 layers of "why?")

- **Why?** Mechanical contacts are independent of every electronic failure.

  - **But why?** One action (key out or ABORT) removes both the energy and the logic that could close the switches.

    - **But why?** The [[Formal model checking|formal model]] found a key contact welding *after* boot was a [[Cut set|first-order cut set]]; the NC block has positive opening and does not share the weld, so reading both contacts closes it.

## The math
Contact rating 10 A vs 5.3 A max limited current: $10/5.3 = 1.9\times$ margin.

## How we used it
[[LC1]] J5 KEY NO, J6 ABORT NC (screw terminals), J10 KEY NC / ABORT NO (sense).

## Sources
- [[Berk launch controller paper design]]
- [[NAR safety codes]]

## Related
- [[Dead bus fire path]]
- [[Arming plug]]
- [[Charger interlock]]
- [[Launch controller state machine]]
- [[Cut set]]
