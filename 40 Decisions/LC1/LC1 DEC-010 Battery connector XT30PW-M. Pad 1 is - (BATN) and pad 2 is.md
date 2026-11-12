---
aliases:
  - "LC1 DEC-010"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-010 Battery connector XT30PW-M. Pad 1 is - (BATN) and pad 2 is

**Board:** [[LC1]]  
**Record:** `DEC-010` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Battery connector XT30PW-M. Pad 1 is "−" (BATN) and pad 2 is "+" (BAT_P) |
| Why | Matches the [[KiCad 7 versus KiCad 10\|KiCad]] footprint's marking; avoids a reversed pack |
| Sources | [[ABLIC S-8252 datasheet\|SRC-104]] (pack wiring); KiCad footprint XT30PW-M |
| Status | PROPOSED |
