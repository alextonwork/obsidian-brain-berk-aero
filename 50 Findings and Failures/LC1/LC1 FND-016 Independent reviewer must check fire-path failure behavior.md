---
aliases:
  - "LC1 FND-016"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-016 Independent reviewer must check fire-path failure behavior

**Board:** [[LC1]]  
**Record:** `FND-016` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | safety |
| Finding | Independent reviewer must check fire-path failure behavior before any live [[igniter]] is connected; until then [[Dummy load\|dummy loads]] only |
| Source | [[Berk launch controller paper design\|SRC-101]] |
| Requirements | [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and\|LC1-001]]..008 |
| Current implementation | - |
| Action to close | Reviewer (same rule as [[Board 1]] pyro) |
| Status | OPEN: safety boundary, needs an experienced human reviewer; dummy loads only until then |
