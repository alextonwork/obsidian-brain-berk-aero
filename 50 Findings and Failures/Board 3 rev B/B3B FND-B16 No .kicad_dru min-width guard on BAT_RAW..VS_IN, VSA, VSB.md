---
aliases:
  - "B3B FND-B16"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B16 No .kicad_dru min-width guard on BAT_RAW..VS_IN, VSA, VSB

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B16` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | No [[Custom design rules\|.kicad_dru]] min-width guard on BAT_RAW..VS_IN, VSA, VSB (rev A added one after B3-01). Low risk while that copper is hand-drawn polygons |
| Source | independent look 2026-11-15 (other thread, proposal) |
| Req_ids | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]] |
| Current implementation | Hand-drawn polygons, router keepouts ([[B3B DEC-321 High-current copper is drawn by hand\|DEC-321]]) |
| Action to close | Add the guard before any future re-route |
| Status | OPEN; not a gate blocker |
