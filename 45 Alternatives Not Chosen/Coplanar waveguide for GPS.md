---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
---

# Coplanar waveguide for GPS

> [!warning] Not chosen
> Route the [[GPS antenna feed|GPS feed]] as [[Coplanar waveguide|grounded coplanar waveguide]] (signal with ground [[Copper pour|pour]] on both sides) instead of plain microstrip.

## Why we did not choose it
At 6.1 mm long (λ/17) the feed is too short for the difference to matter, and microstrip is simpler to calculate against the JLC stackup (51.0 Ω at 0.36 mm). No [[Via fence|via fence]] was added.

## What we chose instead
[[Microstrip impedance|Microstrip]] at 0.36 mm over In1 ([[B1 DEC-004 Stackup is JLC04161H-7628 with 1 oz inner copper (bro|DEC-004]]).

## When it would be the right choice
Longer RF runs, or where a pour must run close to the trace anyway.

## Related
- [[Coplanar waveguide]]
- [[GPS antenna feed]]
- [[Via fence]]
