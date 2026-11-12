---
aliases:
  - "LC1 LC1-005"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch

**Board:** [[LC1]]  
**Record:** `LC1-005` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Window watchdog]] (TPS3430) must be kicked for either switch to enable |
| Source | spec [[LCP D21 Window watchdog TPS3430 with CWD 330 pF, ratio 18; kick\|D21]]/[[LCP D69 Watchdog TPS3430, SET 18, CWD 330 pF, CRST open; open\|D69]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | Stopping the kick drops [[Hardware sequencer\|HS_EN]] and LS_GATE within 100 ms |
| Verification method | Test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
