---
aliases:
  - "comparator"
  - "TLV7031"
  - "TLV3201"
tags:
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Window comparator

> [!abstract] Definition
> A comparator whose output changes when an input crosses a reference. In [[LC1]] one comparator turns the fire-window capacitor's voltage into the [[Hardware sequencer|NOT_EXPIRED]] logic level.

## On our boards

![[wcomp_lc1_pcb.png]]
**LC1 PCB.** U8 (TLV7031) with CW (green), VREF_HALF and NOT_EXPIRED.

![[wcomp_lc1_sch.png]]
**LC1 schematic.** IN+ = ARM/2, IN− = CW.

![[comparator_not_expired.gif]]
**GIF.** The comparator turns a slow RC ramp into a clean logic edge; offset (≤6 mV) shifts the time only slightly.

## How it works (3 layers of "how?")

- **How?** Two inputs, one output; output high when IN+ > IN−.

  - **And how does that work?** IN− = capacitor voltage, IN+ = ARM/2 from a divider.

    - **And how does that work?** Push-pull output (TLV7031) needs no [[Pull-up resistor|pull-up]]; input bias must be tiny (pA) so it does not load the 9.76 MΩ timing node.

## Why it matters (3 layers of "why?")

- **Why?** A logic gate threshold drifts with supply and temperature; a comparator against a ratio is precise.

  - **But why?** Input bias current flows through R_W and would shift the time.

    - **But why?** A "stuck high" comparator is one of the modelled faults (WINDOW_STUCK_HIGH).

## The math
Timing error from bias current $I_b$: equivalent voltage $I_b R_W$. At 15 nA total leakage and 9.76 MΩ: 146 mV against a 1.65 V threshold, about 9 % (included in the 1.37-1.73 s worst case).

## Related
- [[Fire window one-shot]]
- [[Voltage divider]]
