---
aliases:
  - "LC1 DEC-015"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-015 Fine-pitch fire pins (U5 0.65 mm, Q1Q2 SON, Q4Q5 SOT-23)

**Board:** [[LC1]]  
**Record:** `DEC-015` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Fine-pitch fire pins (U5 0.65 mm, Q1/Q2 SON, Q4/Q5 [[Package types\|SOT-23]]) get pad-width stubs to a locked 0.6 mm bar. The router lands full-width fire track only on the bar |
| Why | The [[Autorouter blind spots\|autorouter]] has no neck-down; a 0.8 mm track can't enter a 0.4 mm pad at 0.65 mm pitch |
| Sources | [[TI TPS2663x eFuse datasheet\|SRC-102]] (layout example); [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] |
| Status | PROPOSED |
