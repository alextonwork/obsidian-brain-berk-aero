---
aliases:
  - "B3B FND-B14"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B14 B3B-R10 BOM marked THT parts 'stencil + hot plate'; shunt

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B14` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | review |
| Finding | B3B-R10: [[BOM]] marked THT parts 'stencil + hot plate'; shunt described as 1 W and 4 W; C17/C26 5-8 mm from the bucks |
| Source | review 2026-11-14 |
| Req_ids | [[B3B B3B-012 Manufacturable at JLCPCB with Board 1's stackup and finish\|B3B-012]] |
| Current implementation | Fixed in re-spin: BOM THT wording incl. [[Arming plug\|XT30]] and iron/preheat note; shunt 4 W everywhere; C17/C26 under pin 1 |
| Action to close | Review re-check |
| Status | CLOSED (2026-11-14, review thread, delegated by bro), re-check of board 66277e5 |
