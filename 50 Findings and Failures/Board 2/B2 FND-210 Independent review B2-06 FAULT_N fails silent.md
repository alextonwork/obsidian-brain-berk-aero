---
aliases:
  - "B2 FND-210"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-210 Independent review B2-06 FAULT_N fails silent

**Board:** [[Board 2 perception board]]  
**Record:** `FND-210` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Finding | Independent review B2-06: FAULT_N fails silent (blank/hung/unpowered Board 2 reports no fault) |
| Severity | by design ([[B2 REQ-B2-005 FAULT_N open-drain on the wired-OR bus; never clamps the\|REQ-B2-005]]) |
| Disposition | [[Board 1]] firmware must treat a missing Board 2 CAN heartbeat as a fault |
| Status | OPEN (tracked by review thread) |
