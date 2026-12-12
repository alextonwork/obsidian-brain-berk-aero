---
aliases:
  - "B2B REQ-B2B-003"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-003 Switch a 9-17.4 V perception battery to the computer; carry

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-003` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Switch a 9-17.4 V perception battery to the computer; carry 25 W continuously (2.8 A at 9 V) with the path rated for the 5 A fuse |
| Source | [[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]]; [[B2B SRC-253 NVIDIA Jetson Orin Nano Super Developer Kit product page\|SRC-253]]; [[B2B DEC-254 Battery path order J7 XT30PW-M, F1 5 A very fast fuse, Q2\|DEC-254]] |
| Verification method | trace_check + bench load test |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
