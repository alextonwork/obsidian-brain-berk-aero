---
aliases:
  - "eFuses"
  - "electronic fuse"
tags:
  - power
  - protection
  - pyro
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# eFuse

> [!abstract] Definition
> An "electronic fuse": an integrated high-side [[MOSFET]] with a precise, fast **active [[Current limiting|current limit]]**, [[Under-voltage lockout|under-voltage lockout]], enable/shutdown pin and [[Thermal shutdown|thermal shutdown]]. Unlike a fuse it does not blow; it limits, and then either retries or latches off.

## On our boards

![[efuse_lc1_pcb.png]]
**LC1 PCB.** U5 (TPS26636) on the fire path, with R27 (ILIM) and R28 (IMON current monitor).

![[efuse_lc1_sch.png]]
**LC1 schematic.** SHDN driven by HS_EN; MODE open → latch-off (DEC-002).

![[efuse_limit_latch.gif]]
**GIF.** The eFuse clamps current at $I_{LIM}$ instead of letting a short pull the pack down, then latches off.

## How it works (3 layers of "how?")

- **How?** A sense element measures load current; above $I_{LIM}$ (set by R_ILIM) the gate is throttled so current stays at the limit.

  - **And how does that work?** While limiting, the FET drops $V_{in} - I_{LIM}R_{load}$ and heats; a thermal sensor shuts it off near 154 °C.

    - **And how does that work?** MODE selects auto-retry or latch-off; [[LC1]] leaves MODE open for latch-off, so a loop that stays shorted ends off.

## Why it matters (3 layers of "why?")

- **Why?** On LC1 the eFuse is the high-side switch of the [[Dead bus fire path]]: it both switches and limits fire current to about 4.8 A.

  - **But why?** Limiting matters because [[igniter|igniters]] need only about 2 A; a 15 A eFuse that never limits would push contacts, fuse and shunt past their ratings for no benefit ([[LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM|LCP D23]]).

    - **But why?** And it latches off a sustained short instead of cooking the loop.

## The math
TPS26636: $R_{ILIM} = 3.74$ kΩ → $I_{LIM}\approx 4.81$ A ±7 %. Power while limiting into the lowest PRESENT loop ([[LC paper design|paper design]]): $P = (V_{in} - I_{LIM}R)\,I_{LIM} \approx 25$ W, short: about 39 W, energy over the 1.8 s window up to 70 J. See [[eFuse limit dissipation calculation]].

## How we used it
LC1 U5 [[TPS26636]] (replaced TPS259470L, [[LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP|LC1 DEC-002]]); SHDN driven by [[Hardware sequencer|HS_EN]] with a 10k [[Pull-up resistor|pull-down]] ([[LC1 FND-004 TPS26636 SHDN internal pull-up default state not confirmed|LC1 FND-004]]); UVLO 360k/100k ≈ 5.5 V.

## Alternatives we did not choose
- [[15 A eFuse that never limits]]
- [[TPS259470L eFuse]]
- [[Relay and MCU launch controller]]

## Sources
- [[TI TPS2663x eFuse datasheet]]
- [[Berk launch controller paper design]]

## Related
- [[Current limiting]]
- [[Load switch]]
- [[Thermal shutdown]]
- [[Under-voltage lockout]]
