---
aliases:
  - "B2B REQ-B2B-004"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-004 A reversed battery plug does no damage and does not blow

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | A reversed battery plug does no damage and does not blow the fuse |
| Source | [[B2B DEC-254 Battery path order J7 XT30PW-M, F1 5 A very fast fuse, Q2\|DEC-254]]; [[B2B DEC-255 D7 SMAJ18A and the only capacitance ahead of the switch\|DEC-255]] |
| Verification method | bench test with a [[Current limiting\|current-limited]] supply before any pack |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
