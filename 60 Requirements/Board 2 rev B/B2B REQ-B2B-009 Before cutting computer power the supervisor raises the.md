---
aliases:
  - "B2B REQ-B2B-009"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-009 Before cutting computer power the supervisor raises the

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-009` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Before cutting computer power the supervisor raises the shutdown-request line and waits; it cuts power at a low-battery limit (firmware) |
| Source | [[B2B DEC-258 The computer rail is OFF with no firmware (470k pull-down\|DEC-258]] |
| Verification method | firmware review + bench test |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
