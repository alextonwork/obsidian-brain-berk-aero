---
aliases:
  - "B3 VER-B3-006"
tags:
  - verification
  - b3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 VER-B3-006 check of B3-006 Unpowered board

**Board:** [[Board 3 gimbal board]]  
**Record:** `VER-[[B3 B3-006 Board 3 shall not load shared lines (FAULT_N|B3-006]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3 B3-006 Board 3 shall not load shared lines (FAULT_N\|B3-006]] |
| Check | Unpowered board |
| Acceptance | FAULT_N stays high and [[SYNC link Board 1 to box\|SYNC]] unloaded with Board 3 unpowered |
| Implementation | meter on [[Board 1]] FAULT_N |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
