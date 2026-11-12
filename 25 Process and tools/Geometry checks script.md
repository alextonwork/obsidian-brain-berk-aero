---
aliases:
  - "checks.py"
  - "geometry checks"
  - "sexp.py"
  - "dfm_r36_gap_check.py"
tags:
  - tooling
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Geometry checks script

> [!abstract] Definition
> Python scripts that read the `.kicad_pcb` S-expression directly and measure things [[DRC]] does not: trace lengths of critical nets, layers and [[Via|vias]] used, fill fractions per layer, distances from heat sources to sensors, same-net vs different-net gaps behind [[JLC DFM|DFM]] flags.

## How it works (3 layers of "how?")

- **How?** Parse the board file (carrier `evidence/tools/sexp.py`, `checks.py`).

  - **And how does that work?** Compute geometry (segment lengths, polygon areas, point distances).

    - **And how does that work?** Write a JSON report and compare against the rule (e.g. THR-002 ≤ 25 mm, 1 layer, 0 vias).

## Why it matters (3 layers of "why?")

- **Why?** DRC knows [[Clearance|clearances]], not "is the [[Load cell|load-cell]] pair short and over solid ground?".

  - **But why?** They turned audit claims into numbers: 106 mm → 9.5 mm, 76 % → 89 % bottom ground.

    - **But why?** They explained every JLC DFM danger row on r36 as same-net (`dfm_r36_gap_check.py`).

## How we used it
Carrier checks.py R1-R6, M1/M2; [[Board 1]] rework/scripts; [[LC1]] [[Board generator pipeline|gen_pcb.py]] checks.

## Related
- [[DRC passes is not the same as good]]
- [[JLC DFM]]
- [[Critical analog track]]
