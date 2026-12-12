---
aliases:
  - "B2B FND-255"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-255 No hardware under-voltage cut-off. If firmware leaves the

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-255` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-29 |
| Finding | No hardware under-voltage cut-off. If firmware leaves the computer on, the pack can be run flat. With the rail off the board still draws about 0.1 mA from the pack |
| Severity | low |
| Disposition | Proposed: firmware low-battery cut ([[B2B REQ-B2B-009 Before cutting computer power the supervisor raises the\|REQ-B2B-009]]), unplug the pack after every session (BRO_ATTENTION.md) |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) with the firmware low-battery cut (B2B-FW-02) and unplugging the pack after every session |
