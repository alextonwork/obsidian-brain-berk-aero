---
aliases:
  - "LC1 FND-011"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-011 Adafruit 4694 header pin order not fetched; J13 is a cable

**Board:** [[LC1]]  
**Record:** `FND-011` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[Memory LCD\|Adafruit 4694]] header pin order not fetched; J13 is a cable header |
| Source | [[Adafruit 4694 Sharp memory display\|SRC-116]] |
| Requirements | [[LC1 LC1-010 View knob (rotary encoder) pages the display between live\|LC1-010]] |
| Current implementation | J13 7-pin XH: V3V3 GND [[SPI\|SCK]] MOSI CS EN EXTCOM |
| Action to close | Confirm from the Adafruit pinout page when wiring |
| Status | ACCEPTED (review thread, delegated by bro, 2026-11-12) |
