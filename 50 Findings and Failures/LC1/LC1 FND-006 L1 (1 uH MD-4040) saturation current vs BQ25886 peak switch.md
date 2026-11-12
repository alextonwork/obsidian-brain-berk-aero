---
aliases:
  - "LC1 FND-006"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-006 L1 (1 uH MD-4040) saturation current vs BQ25886 peak switch

**Board:** [[LC1]]  
**Record:** `FND-006` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | L1 (1 uH MD-4040) [[Inductor saturation\|saturation current]] vs [[BQ25886]] peak switch current not verified |
| Source | [[TI BQ25886 datasheet\|SRC-105]] inductor selection |
| Requirements | [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V\|LC1-017]] |
| Current implementation | L1 1 uH |
| Action to close | Datasheet asks Isat >= 4 A for 1 uH; MDMK4040T1R0MM is rated 5.0 A max saturation / 36 mOhm max DCR ([[Taiyo Yuden MDMK4040T1R0MM\|SRC-122]]) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
