---
aliases:
  - "LC1 FND-040"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-040 Continuity sense current vs no-fire data in the new library

**Board:** [[LC1]]  
**Record:** `FND-040` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[Continuity sense]] current vs [[All-fire and no-fire current\|no-fire]] data in the new library (lowest MNFC: HiRMI 0.10 A; some [[igniter\|igniters]] fire below 60 mA) |
| Source | SRC-140 p.2-3; SRC-141 p.2; SRC-138 item 5; SRC-139 sec 3.9.1 p.15; [[LC1 FND-021 Continuity test current vs the range-safety limit (110 of\|FND-021]] |
| Requirements | [[LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire\|LC1-007]] |
| Current implementation | R40 [[LCP D6 ABORT press-and-release test at every arming instead of\|D6]] R41 continuity sense |
| Action to close | No change. 1.6 mA max vs 0.15 x 0.10 A = 15 mA (16.5 dB) and vs 60 mA: margin 36 dB / 31 dB. Matches Steeman ~1 mA (SRC-143 p.11) |
| Status | ANALYSIS DONE 2026-11-14, no board change |
