---
aliases:
  - "LC1 LC1-018"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-018 Fire output terminals have a bidirectional TVS and a

**Board:** [[LC1]]  
**Record:** `LC1-018` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Fire output terminals have a bidirectional [[TVS diode\|TVS]] and a ferrite + capacitor on each leg |
| Source | spec [[LCP D53 POWER switch is not in the fire path; Fig. 1 corrected. One\|D53]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | [[LCP D1 Keep the dead-bus architecture two series switches\|D1]], [[Ferrite bead\|FB1]]/FB2, 10 nF present |
| Verification method | Inspection |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
