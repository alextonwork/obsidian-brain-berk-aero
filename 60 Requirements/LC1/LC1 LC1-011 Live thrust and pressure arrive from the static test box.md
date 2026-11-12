---
aliases:
  - "LC1 LC1-011"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-011 Live thrust and pressure arrive from the static test box

**Board:** [[LC1]]  
**Record:** `LC1-011` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Live thrust and pressure arrive from the [[Static test measurement box\|static test box]] over [[Ethernet]] [[LC1 UDP link\|UDP]] (box broadcasts on port 9000) |
| Source | carrier thread interface, [[LC1 UDP packet spec\|SRC-119]] |
| Acceptance | Packets decoded and [[CRC32\|CRC]]-checked; stale > 0.5 s shows NO DATA |
| Verification method | Integration test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
