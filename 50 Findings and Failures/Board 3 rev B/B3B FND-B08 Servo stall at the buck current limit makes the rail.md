---
aliases:
  - "B3B FND-B08"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B08 Servo stall at the buck current limit makes the rail

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B08` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | risk |
| Finding | Servo stall at the buck [[Current limiting\|current limit]] makes the rail hiccup; both servos on that rail lose power for the hiccup period |
| Source | [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] 7.3.6 |
| Req_ids | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]] |
| Current implementation | Two rails so one stalled pair cannot brown out the other |
| Action to close | Firmware: watch VSA_ADC / VSB_ADC and ISERVO_ADC; vane hinge loads must stay below servo stall (mech team) |
| Status | OPEN; does not block a gate (2026-11-14, review thread, delegated by bro) |
