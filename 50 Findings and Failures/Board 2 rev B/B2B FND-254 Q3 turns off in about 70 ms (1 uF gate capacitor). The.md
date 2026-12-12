---
aliases:
  - "B2B FND-254"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-254 Q3 turns off in about 70 ms (1 uF gate capacitor). The

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-254` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-29 |
| Finding | Q3 turns off in about 70 ms (1 uF gate capacitor). The switch does not protect against a hard short on the computer side; the fuse does |
| Severity | info |
| Disposition | Accepted by design ([[B2B DEC-256 Q3 gate network 47k gate to source, 22k to Q4 (2N7002), 1\|DEC-256]]); the firmware should not rely on Q3 as a fast breaker |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
