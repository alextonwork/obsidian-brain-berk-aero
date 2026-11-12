---
aliases:
  - "carrier v2"
  - "v2"
tags:
  - board
type: board
cssclasses:
  - bk-board
---

# Carrier v2

> [!abstract] What it is
> [[Carrier v1]] plus the [[Board 1]] [[SYNC link Board 1 to box|SYNC]] input: J19 JST-GH SM02B-GHS-TB → [[Optocoupler|PC817C]] (U2) → [[Teensy 4.1|Teensy]] pin 7 with a 10k [[Pull-up resistor|pull-up]] and 10 nF (C9), an [[Isolation clearance|ISO netclass]] keeping B1_GND at least 0.8 mm from box copper. Built 2026-11-04, never ordered. Backed up 2026-11-08 (SHA256SUMS).

![[carrier_v2_top.png]]

## Why it was replaced by v3
The geometry check ([[Carrier v3]] `checks.py` on v2) found the [[Load cell|load-cell]] pair ran 106/102 mm across both layers with [[Via|vias]], and both layers carried about 1.5 m of track each, so neither [[Copper pour|GND pour]] was a real plane ([[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the|FND-01]], [[CV3 FND-03 Both layers carry about 1.5 m of track each, so neither GND|FND-03]]).
- **Why does a 100 mm analog trace matter?** The load cell gives 6.6 mV full scale; every mm of trace is antenna and every via a discontinuity ([[Critical analog track]]).
  - **Why does a cut-up ground hurt?** Return current has to detour around cuts, widening the loop that picks up noise ([[Return current path]]).
    - **Why is that worse for a 24-bit ADC?** At [[Programmable gain amplifier|gain 128]], 1 count is about $3.3/2^{23}/128 \approx 3$ nV referred to input, so microvolts of pickup are thousands of counts.

## Related
- [[Carrier v1]]
- [[Carrier v3]]
- [[Optocoupler]]
