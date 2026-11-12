---
aliases:
  - "B2 VER-REQ-B2-001"
tags:
  - verification
  - b2
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 perception board]]"
---

# B2 VER-REQ-B2-001 check of REQ-B2-001 J1 pin map vs Board 1 J_PWR1 (board1.py

**Board:** [[Board 2 perception board]]  
**Record:** `VER-[[B2 REQ-B2-001 Run from Board 1 J_PWR1 5V_B2 (4.75-5.25 V) through a 11|REQ-B2-001]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2 REQ-B2-001 Run from Board 1 J_PWR1 5V_B2 (4.75-5.25 V) through a 11\|REQ-B2-001]] |
| Check | J1 pin map vs [[Board 1]] J_PWR1 (board1.py B1-1) |
| Kind | executed (inspection) |
| Result | PASS: 1/2 = 5V |
| Evidence | [[Board generator pipeline\|design.py]] J1; board1/generator/board1.py line ~138 |
