---
aliases:
  - "LC1 LC1-008"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-008 USB charger present (VBUS) forces ARM off in hardware

**Board:** [[LC1]]  
**Record:** `LC1-008` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | USB charger present (VBUS) forces ARM off in hardware |
| Source | spec [[LCP D48 Charger in any armed state is ABORTED; arming in SAFE is\|D48]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | VBUS high holds ARM_EN low |
| Verification method | Test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
