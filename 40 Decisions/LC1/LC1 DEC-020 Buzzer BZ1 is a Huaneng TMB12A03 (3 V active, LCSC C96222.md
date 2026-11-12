---
aliases:
  - "LC1 DEC-020"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-020 Buzzer BZ1 is a Huaneng TMB12A03 (3 V active, LCSC C96222

**Board:** [[LC1]]  
**Record:** `DEC-020` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Buzzer BZ1 is a Huaneng TMB12A03 (3 V active, LCSC C96222, 69k in stock). [[Footprint]] lc1:Buzzer_12mm_RM6.0-7.6_Slot puts pin 2 on a plated slot so either 6.0 mm or 7.6 mm lead pitch fits |
| Why | No 12 mm 3 V buzzer with a confirmed 7.6 mm pitch was found in stock, and the TMB12A03 pitch could not be confirmed from a drawing |
| Sources | [[LCSC Huaneng TMB12A03 buzzer\|SRC-127]] |
| Status | PROPOSED |
