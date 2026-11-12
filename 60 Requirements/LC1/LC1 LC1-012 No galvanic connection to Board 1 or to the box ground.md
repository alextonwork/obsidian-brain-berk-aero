---
aliases:
  - "LC1 LC1-012"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-012 No galvanic connection to Board 1 or to the box ground

**Board:** [[LC1]]  
**Record:** `LC1-012` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | No galvanic connection to [[Board 1]] or to [[Static test measurement box\|the box]] ground; [[Ethernet]] is the only link and is transformer-coupled |
| Source | [[VTVL avionics system\|VTVL]] thread interface (PYRO-006), [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] |
| Acceptance | No shared conductor besides RJ45 magnetics |
| Verification method | Inspection |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
