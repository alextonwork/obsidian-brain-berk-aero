---
aliases:
  - "LC1 DEC-001"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-001 The KiCad schematic and PCB are generated from

**Board:** [[LC1]]  
**Record:** `DEC-001` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | The [[KiCad 7 versus KiCad 10\|KiCad]] schematic and PCB are generated from `lc1/gen/design.py` ([[Board generator pipeline\|netlist as code]]). `check_net.py` compares the KiCad netlist export with design.py |
| Why | One reviewed source for every connection; regenerating can't drift from it |
| Sources | [[Berk launch controller paper design\|SRC-101]] (paper netlist and part values) |
| Status | PROPOSED |
