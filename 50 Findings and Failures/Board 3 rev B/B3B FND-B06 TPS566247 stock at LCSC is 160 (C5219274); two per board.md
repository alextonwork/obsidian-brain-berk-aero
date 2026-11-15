---
aliases:
  - "B3B FND-B06"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B06 TPS566247 stock at LCSC is 160 (C5219274); two per board

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B06` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | TPS566247 stock at LCSC is 160 (C5219274); two per board |
| Source | [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]]; lcsc.com C5219274 (2026-11-14) |
| Req_ids | [[B3B B3B-013 Every BOM line in stock at an authorized distributor and\|B3B-013]] |
| Current implementation | Pin-compatible TPS566242 (Eco-mode, C5219277, 1,928 in stock) is the fallback; with Eco-mode the rail can rise slightly when servos back-drive |
| Action to close | Check stock at order time; prefer TPS566247 |
| Status | OPEN; does not block a gate (2026-11-14, review thread, delegated by bro) |
