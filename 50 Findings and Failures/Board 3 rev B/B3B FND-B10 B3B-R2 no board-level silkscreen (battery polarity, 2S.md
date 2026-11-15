---
aliases:
  - "B3B FND-B10"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B10 B3B-R2 no board-level silkscreen (battery polarity, 2S

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B10` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | review |
| Finding | B3B-R2: no board-level silkscreen (battery polarity, 2S only, servo pin order, connector names, board name/rev) |
| Source | review 2026-11-14; [[Board 1]] FND-029 |
| Req_ids | [[B3B B3B-002 Power the servos from their own 2S LiPo through an XT30\|B3B-002]],[[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a\|B3B-004]] |
| Current implementation | Fixed in re-spin: gen/silk.py labels ([[B3B DEC-322 Re-spin for review B3B-R1..R10 (commit 86348a3 review) (1)\|DEC-322]]) |
| Action to close | Review re-check |
| Status | CLOSED (2026-11-14, review thread, delegated by bro), re-check of board 66277e5 |
