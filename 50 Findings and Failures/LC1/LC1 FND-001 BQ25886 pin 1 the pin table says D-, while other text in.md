---
aliases:
  - "LC1 FND-001"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-001 BQ25886 pin 1 the pin table says D-, while other text in

**Board:** [[LC1]]  
**Record:** `FND-001` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[BQ25886]] pin 1: the pin table says D-, while other text in the datasheet hints NC on some variants |
| Source | [[TI BQ25886 datasheet\|SRC-105]] sec. 6 |
| Requirements | [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V\|LC1-017]] |
| Current implementation | Wired as D- to the USB-C D- pair (harmless if NC) |
| Action to close | Pin 1 = D-, pin 24 = D+ confirmed from the TI pin-functions table via Perplexity search of ti.com (2026-11-12, [[TI BQ25886 datasheet\|SRC-105]]) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
