---
aliases:
  - "LC1 FND-032"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-032 R-08 POWER switch harness (J4) unfused; only the pack

**Board:** [[LC1]]  
**Record:** `FND-032` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-08: POWER switch harness (J4) unfused; only the pack protector (about 15 A) behind the panel cable |
| Source | SRC-131 R-08; SRC-133 |
| Requirements | [[LC1 LC1-012 No galvanic connection to Board 1 or to the box ground\|LC1-012]] |
| Current implementation | J4 |
| Action to close | [[LC1 DEC-029 Three small protections R128 10k in series from CHG_STAT to\|DEC-029]]: F2 Bourns SF-1206F100-2 (1 A fast) between BAT_P and J4 pin 1 (BAT_SWF) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
