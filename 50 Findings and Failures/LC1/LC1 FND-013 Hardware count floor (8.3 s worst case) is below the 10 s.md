---
aliases:
  - "LC1 FND-013"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-013 Hardware count floor (8.3 s worst case) is below the 10 s

**Board:** [[LC1]]  
**Record:** `FND-013` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | disclose |
| Finding | Hardware count floor (8.3 s worst case) is below the 10 s minimum dial setting; a firmware fault with [[Dead-man LAUNCH button\|LAUNCH]] held can fire early but not without the press |
| Source | [[Berk launch controller paper design\|SRC-101]] [[LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware\|D71]] |
| Requirements | [[LC1 LC1-003 Hardware count timer high side cannot enable earlier than\|LC1-003]]; [[LC1 LC1-009 Countdown dial sets the launch countdown; no position gives\|LC1-009]] |
| Current implementation | Unchanged from [[LC paper design\|paper design]] |
| Action to close | bro to accept or ask for a longer hardware timer (Rt change) |
| Status | ACCEPTED with FW-02 (review thread, delegated by bro, 2026-11-12) |
