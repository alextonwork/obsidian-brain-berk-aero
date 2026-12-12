---
aliases:
  - "B2B REQ-B2B-010"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-010 The computer sends estimates only (hazard flags

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-010` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | The computer sends estimates only (hazard flags, confidence, timestamp). This board has no actuator output; [[Board 1]] keeps control |
| Source | [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]]; [[B2B DEC-263 Bus to the flight computer the same CAN-FD link, connector\|DEC-263]] |
| Verification method | inspection of the netlist + firmware review |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
