---
aliases:
  - "netlist as code"
  - "design.py"
  - "build.sh"
  - "gen_pcb.py"
  - "check_net.py"
tags:
  - tooling
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Board generator pipeline

> [!abstract] Definition
> [[LC1]]'s schematic and PCB are **generated** from Python: `lc1/gen/design.py` is the netlist (netlist as code), generators write the `.kicad_sch` and `.kicad_pcb`, `build.sh` runs them, and `check_net.py` compares [[KiCad 7 versus KiCad 10|KiCad]]'s netlist export with design.py ([[LC1 DEC-001 The KiCad schematic and PCB are generated from|DEC-001]]).

## How it works (3 layers of "how?")

- **How?** Every part, value, footprint, net and voltage rating is a line in design.py.

  - **And how does that work?** gen_pcb.py places parts (HOT_NETS [[Bulk capacitance|bulk caps]] first, aimed at their IC pins) and sets [[Netclass|netclasses]]; routing uses the [[Grid router|grid router]] / [[Autorouter blind spots|autorouter]].

    - **And how does that work?** Rerun build.sh after any change; hand edits are fine only once bro takes the board over (then stop regenerating).

## Why it matters (3 layers of "why?")

- **Why?** One reviewed source for every connection: the netlist cannot drift from the review.

  - **But why?** Changes (part swaps for stock) become one-line diffs.

    - **But why?** This vault generator borrows the same idea: notes are generated from the evidence records, so they can be rebuilt every night.

## How we used it
LC1 (berk-launch-controller lc1/gen).

## Related
- [[Grid router]]
- [[Freerouting]]
- [[Autorouter blind spots]]
- [[LC1]]
