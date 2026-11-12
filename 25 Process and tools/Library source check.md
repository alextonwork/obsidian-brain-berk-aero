---
aliases:
  - "source_check"
  - "source register"
  - "source_register.csv"
  - "library_map.csv"
tags:
  - process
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

# Library source check

> [!abstract] Definition
> `tools/source_check` (in CI) fails if a PDF in the library folders ("nasa pcb docs", "more pcb design docs") is not in `source_register.csv` and `library_map.csv`, or if a DEC row cites no SRC/LR/DS id.

## How it works (3 layers of "how?")

- **How?** Scans the library map for every PDF and its per-board SRC id.

  - **And how does that work?** Parses design_decisions.md and checks each row cites a source.

    - **And how does that work?** Fails the build on a miss (warnings for weaker citations).

## Why it matters (3 layers of "why?")

- **Why?** bro's complaint: design threads were not using the library docs. At first check, 19 of 21 docs were uncited on [[Board 1]].

  - **But why?** Making it a CI failure makes using the docs part of the work, not a reminder.

    - **But why?** It is also why every source note in this vault lists which board cites it and under which SRC id.

## Related
- [[Continuous integration]]
- [[PCB evidence workflow]]
- [[MOC Sources]]
