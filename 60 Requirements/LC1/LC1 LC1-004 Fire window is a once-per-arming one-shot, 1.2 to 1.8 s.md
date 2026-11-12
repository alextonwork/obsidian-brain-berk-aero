---
aliases:
  - "LC1 LC1-004"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-004 Fire window is a once-per-arming one-shot, 1.2 to 1.8 s

**Board:** [[LC1]]  
**Record:** `LC1-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Fire window one-shot\|Fire window]] is a once-per-arming one-shot, 1.2 to 1.8 s |
| Source | spec [[LCP D4 Fire window is a once-per-arming one-shot USED flip-flop\|D4]]/[[LCP D19 USED flip-flop cleared by a plain RC on its asynchronous\|D19]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | Window measured 1.2-1.8 s; second press cannot fire |
| Verification method | Analysis + test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
