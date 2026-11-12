---
aliases:
  - "LC1 LC1-019"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-019 LC1 sends a FIRE event to the box (log only, UDP 9001); the

**Board:** [[LC1]]  
**Record:** `LC1-019` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | LC1 sends a FIRE event to [[Static test measurement box\|the box]] (log only, [[LC1 UDP link\|UDP]] 9001); the box never commands LC1 |
| Source | carrier thread interface, [[LC1 UDP packet spec\|SRC-119]] |
| Acceptance | LC1 has no code path acting on received commands |
| Verification method | Firmware review |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
