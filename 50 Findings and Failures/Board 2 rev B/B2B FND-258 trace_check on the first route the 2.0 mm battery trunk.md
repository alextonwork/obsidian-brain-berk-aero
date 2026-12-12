---
aliases:
  - "B2B FND-258"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-258 trace_check on the first route the 2.0 mm battery trunk

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-258` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-29 |
| Finding | trace_check on the first route: the 2.0 mm battery trunk carried 3.95 A at a 10 C rise, under the 5 A fuse rating; the 0.9 mm pin bars 2.22 A against 2.49 A |
| Severity | medium |
| Disposition | Fixed before the first commit: trunk 3.0 mm (5.3 A), pin bars 1.3 mm ([[B2B DEC-259 The battery path is laid by hand before autorouting\|DEC-259]]); see ci_runs.md for the CI trace_check result |
| Status | CLOSED 2026-11-30 (review thread, delegated by bro): reviewer's own copper numbers, about 9.9 mOhm total |
