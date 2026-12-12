---
aliases:
  - "B2B FND-253"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-253 F1 interrupts 300 A at 32 VDC. The short-circuit current of

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-253` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-29 |
| Finding | F1 interrupts 300 A at 32 VDC. The short-circuit current of the chosen LiPo is not known and a high-C pack with short leads could exceed it |
| Severity | medium |
| Disposition | Proposed: pick a pack of 1500 mAh or less, keep its own lead length, and add an in-line blade fuse at the pack if the pack's rated burst current is over 300 A |
| Status | OPEN: review R4, in-line 10 A MINI blade fuse in the battery + lead at [[Bring-up procedure\|bring-up]] unless the pack's short-circuit current works out under 300 A |
