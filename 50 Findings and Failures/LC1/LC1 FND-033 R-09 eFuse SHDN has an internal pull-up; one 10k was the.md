---
aliases:
  - "LC1 FND-033"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-033 R-09 eFuse SHDN has an internal pull-up; one 10k was the

**Board:** [[LC1]]  
**Record:** `FND-033` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-09: [[eFuse]] SHDN has an internal [[Pull-up resistor\|pull-up]]; one 10k was the only thing holding the high side off with ARM dead |
| Source | SRC-131 R-09; [[TI TPS2663x eFuse datasheet\|SRC-102]] sec 8.3 |
| Requirements | [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch\|LC1-005]] |
| Current implementation | R30 [[Hardware sequencer\|HS_EN]] |
| Action to close | [[LC1 DEC-029 Three small protections R128 10k in series from CHG_STAT to\|DEC-029]]: R125 10k in parallel (5k total); fault already bounded at 8.4 mA by the 1k return |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
