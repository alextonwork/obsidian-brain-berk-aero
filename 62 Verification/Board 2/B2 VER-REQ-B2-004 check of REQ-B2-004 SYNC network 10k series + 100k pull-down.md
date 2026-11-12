---
aliases:
  - "B2 VER-REQ-B2-004"
tags:
  - verification
  - b2
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 perception board]]"
---

# B2 VER-REQ-B2-004 check of REQ-B2-004 SYNC network 10k series + 100k pull-down

**Board:** [[Board 2 perception board]]  
**Record:** `VER-[[B2 REQ-B2-004 SYNC input high-Z (no pull-down stronger than 10k) to both|REQ-B2-004]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2 REQ-B2-004 SYNC input high-Z (no pull-down stronger than 10k) to both\|REQ-B2-004]] |
| Check | [[SYNC link Board 1 to box\|SYNC]] network: 10k series + 100k [[Pull-up resistor\|pull-down]] |
| Kind | executed (inspection) |
| Result | PASS |
| Evidence | [[Board generator pipeline\|design.py]] R12/R13/R14 |
