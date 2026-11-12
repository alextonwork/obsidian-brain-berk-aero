---
aliases:
  - "LC1 FND-015"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-015 Static test box firmware for UDP does not exist yet

**Board:** [[LC1]]  
**Record:** `FND-015` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | disclose |
| Finding | [[Static test measurement box\|Static test box]] firmware for [[LC1 UDP link\|UDP]] does not exist yet; [[Carrier v1\|carrier v1]] being assembled has no [[SYNC link Board 1 to box\|SYNC]] input |
| Source | [[LC1 UDP packet spec\|SRC-119]] |
| Requirements | [[LC1 LC1-011 Live thrust and pressure arrive from the static test box\|LC1-011]] |
| Current implementation | Spec drafted |
| Action to close | Carrier thread implements per spec |
| Status | OPEN |
