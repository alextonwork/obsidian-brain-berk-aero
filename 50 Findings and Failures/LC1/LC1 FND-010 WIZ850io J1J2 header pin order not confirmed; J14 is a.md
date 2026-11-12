---
aliases:
  - "LC1 FND-010"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-010 WIZ850io J1J2 header pin order not confirmed; J14 is a

**Board:** [[LC1]]  
**Record:** `FND-010` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[LC1 UDP link\|WIZ850io]] J1/J2 header pin order not confirmed; J14 is a cable header so only the harness depends on it |
| Source | [[WIZnet WIZ850io docs\|SRC-115]] |
| Requirements | [[LC1 LC1-011 Live thrust and pressure arrive from the static test box\|LC1-011]] |
| Current implementation | J14 8-pin XH: V3V3 GND [[SPI\|SCK]] MOSI MISO CS INT RST |
| Action to close | Confirm from WIZnet drawing when wiring the harness |
| Status | ACCEPTED (review thread, delegated by bro, 2026-11-12) |
