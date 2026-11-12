---
aliases:
  - "LC1 LC1-001"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and

**Board:** [[LC1]]  
**Record:** `LC1-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Dead bus fire path\|Fire path]] is a dead bus: high-side [[Current limiting\|current-limited]] [[eFuse]] and [[MOSFET\|low-side MOSFET]] in series, each with its own enable |
| Source | spec [[LCP D1 Keep the dead-bus architecture two series switches\|D1]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | Two switches on schematic, separate enable logic packages |
| Verification method | Inspection + test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
