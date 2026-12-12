---
aliases:
  - "B2B VER-REQ-B2B-002"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-002 check of REQ-B2B-002 J2 pin map and CAN circuit identical

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-002 CAN-FD 1 Mbits node on Board 1 J_SIG1 pinout; Board 2|REQ-B2B-002]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-002 CAN-FD 1 Mbits node on Board 1 J_SIG1 pinout; Board 2\|REQ-B2B-002]] |
| Check | J2 pin map and CAN circuit identical to rev A (netlist compare by inspection) |
| Kind | executed (inspection) |
| Result | PASS: same nets and parts as board2/gen/design.py CAN block |
| Evidence | [[Board generator pipeline\|design.py]] CAN block |
