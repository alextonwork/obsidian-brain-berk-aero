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

## On our boards

![[keyabort2_lc1_pcb.png]]
**LC1 PCB.** J5 and J6 carry the fire supply; J10 (elsewhere on the board) brings the spare contacts so firmware can check that each switch agrees with itself.

![[keyabort2_lc1_sch.png]]
**LC1 schematic.**

![[key_abort_truth_table.gif]]
**GIF.** Only key ARM with ABORT released connects the bus; contact disagreement is a FAULT.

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

## How it fails if done wrong
The 2026-11-12 independent review found that all fire current ran through 9.6 mm of 0.2 mm KEY_SENSE track between the key and ABORT terminals ([[LC1 FND-025 R-01 all fire current ran through 9.6 mm of 0.2 mm track on|LC1 FND-025]], R-01). [[DRC]] could not see it because a netclass width is only a preference. Fix [[LC1 DEC-025 KEY_SENSE (key NO to abort NC, carries all fire current) is|LC1 DEC-025]]: J5.2 to J6.1 is one 1.5 mm track (about 3.6 mOhm), and a custom DRC rule now enforces 0.6 mm minimum on fire nets. Other review fixes in the same round: a [[Schottky diode|Schottky]] from FIRE_P to GND ([[LC1 DEC-026 D22 PMEG4030ER (Nexperia, 40 V 3 A Schottky, SOD-123W) from|LC1 DEC-026]]), Kelvin shunt sense ([[LC1 DEC-027 Shunt sense is Kelvin R34 now connects to R33 pad 1 by a|LC1 DEC-027]]) and the window resistor moved next to U8 ([[LC1 DEC-028 R59 (9.76 MOhm window resistor) moved from (113.5, 53) to|LC1 DEC-028]]). Still open: the eFuse limits for 129-202 ms then latches, which may not light a slow [[igniter]] ([[LC1 FND-030 R-06 with MODE open, TPS26636 limits for 129-202 ms then|LC1 FND-030]], decided with UNK-001).

## Sources
- [[Berk launch controller paper design]]
- [[NAR safety codes]]

## Related
- [[Dead bus fire path]]
- [[Arming plug]]
- [[Charger interlock]]
- [[Launch controller state machine]]
- [[Cut set]]
