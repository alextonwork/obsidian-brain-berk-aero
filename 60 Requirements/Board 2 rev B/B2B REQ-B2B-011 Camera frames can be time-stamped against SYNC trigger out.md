---
aliases:
  - "B2B REQ-B2B-011"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-011 Camera frames can be time-stamped against SYNC trigger out

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-011` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Camera frames can be time-stamped against [[SYNC link Board 1 to box\|SYNC]]: trigger out and strobe in on J10 |
| Source | [[B2B DEC-261 Camera one global-shutter MIPI CSI camera with a fixed M12\|DEC-261]]; [[B2B DEC-264 Computer link J9 (JST-GH 7-pin) UART both ways, heartbeat\|DEC-264]] |
| Verification method | bench with the chosen camera |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
