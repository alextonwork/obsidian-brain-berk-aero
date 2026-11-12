---
aliases:
  - "LC1 DEC-027"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-027 Shunt sense is Kelvin R34 now connects to R33 pad 1 by a

**Board:** [[LC1]]  
**Record:** `DEC-027` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Shunt sense is Kelvin: R34 now connects to R33 pad 1 by a 0.2 mm track that touches no other SHUNT_P copper (old tap at Q5 source removed). Q4's source leg, which ran only on In2, has a 0.8 mm B.Cu copy in parallel |
| Why | Review R-03 (SHUNT_ADC read about 50 % high through 7.6 mOhm of copper) and R-13 (In2 is 0.5 oz on the [[JLC04161H-7628 stackup\|JLC04161H-7628]] stack) |
| Sources | SRC-131 R-03, R-13; [[JLCPCB JLC04161H-7628 stackup data\|SRC-017]] (stackup) |
| Status | PROPOSED |
