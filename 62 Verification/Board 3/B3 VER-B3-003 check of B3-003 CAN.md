---
aliases:
  - "B3 VER-B3-003"
tags:
  - verification
  - b3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 VER-B3-003 check of B3-003 CAN

**Board:** [[Board 3 gimbal board]]  
**Record:** `VER-[[B3 B3-003 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (120 ohm|B3-003]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3 B3-003 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (120 ohm\|B3-003]] |
| Check | CAN |
| Acceptance | CANH-CANL = 60 ohm with [[Board 2 perception board\|Board 2]] end connected; frames at 1 Mbit/s with [[Board 1]] |
| Implementation | meter + can_sniffer.py |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
