---
aliases:
  - ".kicad_dru"
  - "kicad_dru"
  - "dru_check.py"
  - "design rules file"
tags:
  - process
  - drc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Custom design rules

> [!abstract] Definition
> A [[KiCad 7 versus KiCad 10|KiCad]] `.kicad_dru` file with extra rules beyond the board-setup defaults, for example per-netclass [[Clearance|clearances]], minimum spoke counts, hole-to-edge distances.

## How it works (3 layers of "how?")

- **How?** S-expression rules: `(rule "name" (condition "A.NetClass == 'FIRE'") (constraint clearance (min 0.2mm)))`.

  - **And how does that work?** KiCad loads it with the board.

    - **And how does that work?** `tools/kicad_dru_check/dru_check.py` parses it the way KiCad 10 does.

## Why it matters (3 layers of "why?")

- **Why?** Any parse error makes KiCad **silently drop the whole file**: rules you think are enforced are not.

  - **But why?** Example: `(constraint min_resolved_spokes (min 1))` is invalid in 10.0.8; it must be `min_resolved_spokes 1`.

    - **But why?** OneDrive copies served stale or locked `.kicad_dru` files, so [[DRC|kicad-cli]] runs on a copy in %TEMP%.

## How we used it
All three boards; [[LC1]] [[Netclass|netclasses]] FIRE 0.8 mm / PWR 0.5 mm / default 0.2 mm ([[LC1 DEC-012 Net classes FIRE 0.8 mm 0.2 mm clearance 1.0-0.5 mm vias|DEC-012]]).

## Related
- [[DRC]]
- [[Netclass]]
- [[Clearance]]
