---
aliases:
  - "LC1 LC1-003"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-003 Hardware count timer high side cannot enable earlier than

**Board:** [[LC1]]  
**Record:** `LC1-003` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Hardware count timer: high side cannot enable earlier than 8.3 s after [[Dead-man LAUNCH button\|LAUNCH]] press (worst case) |
| Source | spec [[LCP D52 Timing allowance applies to the E96 nominal; count target\|D52]]/[[LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware\|D71]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | >= 8.3 s measured on 3 units, cold and hot |
| Verification method | Analysis + test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
