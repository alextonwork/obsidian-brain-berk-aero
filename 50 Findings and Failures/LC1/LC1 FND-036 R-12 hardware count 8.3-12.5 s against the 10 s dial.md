---
aliases:
  - "LC1 FND-036"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-036 R-12 hardware count 8.3-12.5 s against the 10 s dial

**Board:** [[LC1]]  
**Record:** `FND-036` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-12: hardware count 8.3-12.5 s against the 10 s dial position only holds if firmware still adds the 3 s hold |
| Source | SRC-131 R-12; [[Berk launch controller paper design\|SRC-101]] [[LCP D52 Timing allowance applies to the E96 nominal; count target\|D52]]/[[LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware\|D71]]; [[LC1 DEC-008 Countdown dial a 12-position selector on J12. Positions 1\|DEC-008]] |
| Requirements | [[LC1 LC1-003 Hardware count timer high side cannot enable earlier than\|LC1-003]] |
| Current implementation | firmware |
| Action to close | [[LC1 DEC-008 Countdown dial a 12-position selector on J12. Positions 1\|DEC-008]] now states it; firmware_requirements.md FW-02 |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |

## What this means
The hardware counter floor (8.3 s) is below the 10 s dial minimum. It only works because firmware adds the 3 s LAUNCH hold first, so that hold is now a written firmware requirement (FW-02). See [[Dead-man LAUNCH button]].
