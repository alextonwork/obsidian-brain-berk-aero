---
aliases:
  - "UVLO"
tags:
  - power
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Under-voltage lockout

> [!abstract] Definition
> A circuit that keeps a device off until its supply is above a threshold, and turns it off if the supply falls below.

## On our boards

![[uvlo_lc1_pcb.png]]
**LC1 PCB.** EF_UVLO (green) divider R25/R26 keeps U5 off below ~5.5 V.

![[uvlo_lc1_sch.png]]
**LC1 schematic.**

![[uvlo_divider_lc1.gif]]
**GIF.** Below the UVLO point the eFuse stays off, so a flat 2S pack (cutoff 6.0 V) cannot half-fire.

## How it works (3 layers of "how?")

- **How?** A comparator watches the supply (often through an external divider on a UVLO/EN pin).

  - **And how does that work?** Hysteresis prevents chatter.

    - **And how does that work?** [[LC1]] [[eFuse]]: 360k/100k divider → about 5.5 V.

## Why it matters (3 layers of "why?")

- **Why?** A switch half-on at low voltage dissipates a lot.

  - **But why?** Logic at low voltage can misbehave.

    - **But why?** LC1 does not let the eFuse conduct below about 5.5 V; the [[Battery protection IC|pack protection]] cuts at 6.0 V.

## The math
$V_{UVLO} = V_{th}\left(1 + \frac{R_{top}}{R_{bot}}\right) = 1.2\times(1+3.6)\approx 5.5$ V (threshold class 1.2 V).

## Related
- [[eFuse]]
- [[Voltage divider]]
