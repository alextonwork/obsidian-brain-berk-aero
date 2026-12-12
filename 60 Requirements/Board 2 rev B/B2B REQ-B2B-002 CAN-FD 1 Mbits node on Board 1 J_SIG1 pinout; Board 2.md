---
aliases:
  - "B2B REQ-B2B-002"
tags:
  - requirement
  - b2b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B REQ-B2B-002 CAN-FD 1 Mbits node on Board 1 J_SIG1 pinout; Board 2

**Board:** [[Board 2 rev B perception board]]  
**Record:** `REQ-B2B-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | CAN-FD 1 Mbit/s node on [[Board 1]] J_SIG1 pinout; [[Board 2 perception board\|Board 2]] terminates the bus (120 Ohm); [[SYNC link Board 1 to box\|SYNC]] input high-Z; FAULT_N open drain |
| Source | [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]]; [[B2B DEC-268 Carried over from rev A without change J1 and J2 pinouts\|DEC-268]] |
| Verification method | bench CAN test with Board 1 |
| Status | BASELINED 2026-11-30 (review thread, delegated by bro) |
