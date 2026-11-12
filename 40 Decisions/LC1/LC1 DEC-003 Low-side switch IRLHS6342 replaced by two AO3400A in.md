---
aliases:
  - "LC1 DEC-003"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-003 Low-side switch IRLHS6342 replaced by two AO3400A in

**Board:** [[LC1]]  
**Record:** `DEC-003` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[MOSFET\|Low-side switch]] IRLHS6342 replaced by two AO3400A in parallel ([[Package types\|SOT-23]]), 10 Ω gate resistors and a 100k [[Pull-up resistor\|pull-down]] |
| Why | The IRLHS6342 [[Footprint\|land pattern]] was not in the [[KiCad 7 versus KiCad 10\|KiCad]] library. Two AO3400A share the 1 s pulse current |
| Sources | [[AOS AO3400A datasheet\|SRC-113]]; [[Berk launch controller paper design\|SRC-101]] [[LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM\|D23]]/[[LCP D38 Keep one IRLHS6342 and the S-8252AAH (0.200 V)\|D38]] |
| Status | PROPOSED |
