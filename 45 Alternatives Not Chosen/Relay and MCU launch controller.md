---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# Relay and MCU launch controller

> [!warning] Not chosen
> The common hobby design: a microcontroller runs the countdown and closes a relay (or one [[MOSFET]]) that connects the battery to the [[igniter]].

## Why we did not choose it
Every failure of the MCU (bug, reset glitch, stuck pin) or of the single switch (welded relay, shorted FET) is a direct path to the igniter: a first-order [[Cut set]]. The LC paper's D1 keeps the dead-bus architecture because it "removes every first-order path to the initiator that a relay-and-MCU design has".

## What we chose instead
[[Dead bus fire path]]: two series switches with separate enables from a [[Hardware sequencer]], key and [[Key switch and ABORT|ABORT]] in the fire path, firmware only supplies information. Formal search: no first-order cut set.

## When it would be the right choice
Low-energy model rocketry with a physical safety key and short leads, where simplicity matters more and range rules accept it.

## Sources
- [[Berk launch controller paper design]]
- [[NAR safety codes]]

## Related
- [[Dead bus fire path]]
- [[Formal model checking]]
- [[Cut set]]
