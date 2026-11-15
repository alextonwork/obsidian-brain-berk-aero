---
aliases:
  - "B3B FND-B03"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B03 Buck thermal about +30 C at 3.4 A, about +78 C at 6 A

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B03` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Buck thermal: ~+30 C at 3.4 A, ~+78 C at 6 A estimated from RthJA(eff) 51 C/W on a 2 oz EVM; this board is 1 oz |
| Source | [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] 6.4; 03_analysis/power_budget.md |
| Req_ids | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]] |
| Current implementation | Estimate only |
| Action to close | Bench: run each rail at 3.4 A for 5 min and 6 A for 5 s; IC case < 100 C |
| Status | OPEN; does not block a gate (2026-11-14, review thread, delegated by bro) |
