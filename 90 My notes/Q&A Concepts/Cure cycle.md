---
aliases:
  - "curing"
  - "cure schedule"
  - "B-stage"
  - "lamination cycle"
tags:
  - concept
  - qa
  - material
  - fab
  - process
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Cure cycle

> [!abstract] Definition
> The time-temperature-pressure program that turns resin into a solid, cross-linked thermoset. For PCB laminate it happens in the lamination press. For adhesives and staking compounds it happens in an oven or at room temperature.

## On our boards

![[fr4_board1_pcb.png]]
**Board 1 PCB.** Its four copper layers are bonded by prepreg that finished curing in the fab's lamination press.

![[cure_cycle.gif]]
**GIF.** Press temperature (ramp, hold, cool) and how cured the resin is over time. The resin is runny early on, then gels and cross-links during the hold.

## How it works (3 layers of "how?")

- **How?** Ramp: heat makes the resin runny so it flows and wets the glass and copper.

  - **And how does that work?** Hold: at the cure temperature the cross-linking reaction runs to completion.

    - **And how does that work?** Cool under pressure so the part does not warp. [[Prepreg and core|Prepreg]] arrives partly cured ("B-stage") and finishes curing in this press.

## Why it matters (3 layers of "why?")

- **Why?** Under-cured resin has a low $T_g$, absorbs moisture and can [[Delamination|delaminate]].

  - **But why?** Uneven curing or cooling locks in stress that shows up later as [[Warpage]].

    - **But why?** The same applies to the [[Staking|staking]] and potting compounds used on boards: follow the datasheet cure exactly.

## Sources
- https://www.atlasfibre.com/designing-with-thermoset-composites/
- https://en.wikipedia.org/wiki/Thermoset_polymer_matrix

## Related
- [[Rigid thermoset composite]]
- [[Prepreg and core]]
- [[Staking]]
- [[Warpage]]
- [[Delamination]]
