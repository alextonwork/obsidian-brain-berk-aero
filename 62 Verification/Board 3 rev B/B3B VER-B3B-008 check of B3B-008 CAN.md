---
aliases:
  - "B3B VER-B3B-008"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-008 check of B3B-008 CAN

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-008 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (unchanged|B3B-008]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-008 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (unchanged\|B3B-008]] |
| Check | CAN |
| Acceptance | CANH-CANL = 60 ohm with the other end connected; frames at 1 Mbit/s with [[Board 1]] |
| Implementation | meter + CAN analyser |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
