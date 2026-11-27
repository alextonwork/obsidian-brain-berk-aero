---
aliases:
  - "POR"
  - "POR_N"
tags:
  - logic
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Power-on reset

> [!abstract] Definition
> A circuit that holds logic in a known state for a moment after power comes up. [[LC1]]'s POR_N is an RC (100 kΩ, 1 µF) from the ARM rail, holding USED cleared for the first ~100 ms of each ARM power-up, with a diode to discharge it when the rail falls.

## On our boards

![[por_lc1_pcb.png]]
**LC1 PCB.** POR_N (green) RC on U7 (74LVC1G74) clear.

![[por_lc1_sch.png]]
**LC1 schematic.**

![[por_rc_lc1.gif]]
**GIF.** ~70 ms below threshold after power-up, so USED always starts cleared; D9 empties C26 when ARM drops.

## How it works (3 layers of "how?")

- **How?** The cap starts at 0 V when ARM appears, so POR_N is low (clear active).

  - **And how does that work?** It charges through 100 kΩ ($\tau = 0.1$ s) and releases the clear.

    - **And how does that work?** The diode empties it when ARM falls so the next arming starts fresh.

## Why it matters (3 layers of "why?")

- **Why?** A flip-flop powers up in a random state; USED must start cleared.

  - **But why?** A slow edge on an asynchronous clear is harmless: it can only clear, never set.

    - **But why?** This is what makes "one window per ARM power cycle" true.

## The math
$\tau = RC = 100\,\text{k}\Omega\times1\,\mu\text{F} = 0.1$ s.

## Related
- [[Hardware sequencer]]
- [[Fire window one-shot]]
