---
aliases:
  - "LC1 LC1-002"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-002 Key NO contact and ABORT NC contact carry fire current in

**Board:** [[LC1]]  
**Record:** `LC1-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Key NO contact and [[Key switch and ABORT\|ABORT]] NC contact carry fire current in series ahead of the [[eFuse]]; same node feeds the [[TPS70933\|ARM LDO]] |
| Source | spec [[LCP D5 Key NO contact and ABORT NC contact sit in series in the\|D5]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | J5/J6 terminals in series FUSED->KEY_SENSE->VINT |
| Verification method | Inspection + test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
