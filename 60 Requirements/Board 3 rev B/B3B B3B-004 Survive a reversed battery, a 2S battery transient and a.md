---
aliases:
  - "B3B B3B-004"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-004 Survive a reversed battery, a 2S battery transient and a

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Survive a reversed battery, a 2S battery transient and a shorted servo lead without damage beyond the fuse |
| Source | [[B3B SRC-316 AO4407A 30 V P-channel MOSFET (SOIC-8)\|SRC-316]]; [[B3B SRC-320 Battery input parts Amass XT30UPB-M vertical PCB plug; OTW\|SRC-320]] |
| Acceptance_criterion | Q2 P-FET reverse block, SMBJ10A, 10 A fuse, per-buck [[Current limiting\|current limit]] ([[B3B DEC-316 Battery protection and switching, in order along the centre\|DEC-316]]) |
| Verification_method | Analysis + bench test (reversed pack through a current-limited supply) |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
