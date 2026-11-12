---
aliases:
  - "LC1 FND-003"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-003 S-8252 VDD filter (470 ohm 100 nF) placement follows the

**Board:** [[LC1]]  
**Record:** `FND-003` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[S-8252]] VDD filter (470 ohm / 100 nF) [[Placement by noise and function\|placement]] follows the application circuit as read; VC filter assumed identical |
| Source | [[ABLIC S-8252 datasheet\|SRC-104]] application circuit |
| Requirements | [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V\|LC1-017]] |
| Current implementation | R/C on VDD and VC |
| Action to close | Re-read ABLIC application circuit figure |
| Status | OPEN, not blocking fabrication (review thread, delegated by bro, 2026-11-12) |
