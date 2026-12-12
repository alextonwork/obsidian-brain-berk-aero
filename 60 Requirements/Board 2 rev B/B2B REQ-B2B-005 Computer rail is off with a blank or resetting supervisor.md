---
aliases:
  - "B2B REQ-B2B-005"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-005 Computer rail is off with a blank or resetting supervisor

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-005` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Computer rail is off with a blank or resetting supervisor; no turn-on blip when the pack is plugged in; [[Soft start\|soft start]] |
| Source | [[B2B DEC-256 Q3 gate network 47k gate to source, 22k to Q4 (2N7002), 1\|DEC-256]]; [[B2B DEC-258 The computer rail is OFF with no firmware (470k pull-down\|DEC-258]] |
| Verification method | scope VJET at pack plug-in and at JET_EN |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
