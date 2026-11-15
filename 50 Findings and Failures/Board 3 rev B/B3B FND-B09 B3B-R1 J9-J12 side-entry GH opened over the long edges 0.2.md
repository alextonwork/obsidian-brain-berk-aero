---
aliases:
  - "B3B FND-B09"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B09 B3B-R1 J9-J12 side-entry GH opened over the long edges 0.2

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B09` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | review |
| Finding | B3B-R1: J9-J12 side-entry GH opened over the long edges 0.2 mm from the edge; a mated plug cannot fit in the 2 in bore |
| Source | review 2026-11-14 |
| Req_ids | [[B3B B3B-011 Fit inside the 2 in airframe tube with every connector\|B3B-011]],[[B3B B3B-007 Read four remote AS5048A absolute encoders over SPI on 305\|B3B-007]] |
| Current implementation | Fixed in re-spin: top-entry BM06B-GHS-TBT, courtyard 0.6 mm from the edge ([[B3B DEC-322 Re-spin for review B3B-R1..R10 (commit 86348a3 review) (1)\|DEC-322]]) |
| Action to close | Review re-check of Gate 4/5 |
| Status | CLOSED (2026-11-14, review thread, delegated by bro), re-check of board 66277e5 |
