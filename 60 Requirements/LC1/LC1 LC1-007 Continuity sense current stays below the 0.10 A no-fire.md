---
aliases:
  - "LC1 LC1-007"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire

**Board:** [[LC1]]  
**Record:** `LC1-007` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Continuity sense]] current stays below the 0.10 A [[All-fire and no-fire current\|no-fire]] basis under any single fault |
| Source | spec [[LCP D15 Sense resistors R_S and R_R raised from 680 ohm to 1.0 kohm\|D15]]/[[LCP D16 Initiator assumed 0.65 to 2.0 ohm, all-fire budget 2.0 A\|D16]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | <= 12 mA worst single fault |
| Verification method | Analysis |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
