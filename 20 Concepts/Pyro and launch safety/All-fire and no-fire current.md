---
aliases:
  - "all-fire"
  - "no-fire"
  - "all-fire current"
  - "no-fire current"
tags:
  - pyro
  - safety
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# All-fire and no-fire current

> [!abstract] Definition
> The two currents that bound an [[igniter|initiator]]: **all-fire** is the lowest current that fires 99.9 % (at a stated confidence) within a stated time; **no-fire** is the highest current it can carry indefinitely without firing.

## On our boards

![[allfire_lc1_pcb.png]]
**LC1 PCB.** PAD_P/PAD_N (green/magenta) to J7 (PAD LEADS), where the igniter sees either ~1.5 mA (test) or ~4.8 A (fire).

![[allfire_lc1_sch.png]]
**LC1 schematic.** Pad output with D3 (SMBJ10CA).

![[allfire_nofire_currents.gif]]
**GIF.** Test current must sit far below no-fire; fire current far above all-fire. Spec values are hobby-source assumptions (spec/design.yaml).

## How it works (3 layers of "how?")

- **How?** Makers test lots of initiators at stepped currents (Bruceton or similar up-down tests).

  - **And how does that work?** Statistics give the 0.1 % and 99.9 % points.

    - **And how does that work?** The designer then keeps fire current above all-fire with margin, and every other current below no-fire with margin.

## Why it matters (3 layers of "why?")

- **Why?** They turn "does it fire?" into a margin you can calculate.

  - **But why?** They decide the [[Continuity sense|continuity test]] current and the sense resistor size.

    - **But why?** They are why [[LC1]] raised R_S/R_R from 680 Ω to 1.0 kΩ: the worst single-fault current fell from about 12 mA to 8.7 mA, under the strictest 10 mA test limit (D15).

## The math
$$\frac{I_{fire,worst}}{I_{allfire}} = \frac{2.18}{2.0} = 1.09\ (9\%),\qquad \frac{I_{test,max}}{I_{nofire}} = \frac{1.60\,\text{mA}}{100\,\text{mA}} = 1.6\%$$

## Related
- [[igniter]]
- [[Continuity sense]]
- [[Fire current worst case calculation]]
