---
aliases:
  - "B3B FND-B12"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B12 B3B-R5 fab zip was a KiCad 7.0.11 export; the other boards

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B12` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | review |
| Finding | B3B-R5: fab zip was a [[KiCad 7 versus KiCad 10\|KiCad 7]].0.11 export; the other boards order from the KiCad 10.0.8 CI package |
| Source | review 2026-11-14 |
| Req_ids | [[B3B B3B-012 Manufacturable at JLCPCB with Board 1's stackup and finish\|B3B-012]] |
| Current implementation | Re-spin: order file is the CI review-package [[Gerber files\|Gerbers]] with sha256 in fab/README.md |
| Action to close | Review re-check |
| Status | CLOSED (2026-11-14, review thread, delegated by bro), re-check of board 66277e5 |
