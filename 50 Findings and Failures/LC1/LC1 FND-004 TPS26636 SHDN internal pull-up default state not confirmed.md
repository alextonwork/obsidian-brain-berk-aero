---
aliases:
  - "LC1 FND-004"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-004 TPS26636 SHDN internal pull-up default state not confirmed

**Board:** [[LC1]]  
**Record:** `FND-004` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[TPS26636]] SHDN internal [[Pull-up resistor\|pull-up]] / default state not confirmed; 10k pull-down added so the [[eFuse]] is OFF when [[Hardware sequencer\|HS_EN]] floats |
| Source | [[TI TPS2663x eFuse datasheet\|SRC-102]] pin functions |
| Requirements | [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and\|LC1-001]] |
| Current implementation | R pull-down on HS_EN |
| Action to close | Datasheet 8.3.13: SHDN has an internal pull-up (open-circuit 2.48-3.3 V); low < 0.8 V, high > 2 V; pulldown must sink >= 10 uA. The 10k pull-down holds the eFuse OFF when HS_EN floats (10k x 10 uA = 0.1 V). [[Under-voltage lockout\|UVLO]] must not float: LC1 uses a 360k/100k divider |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
