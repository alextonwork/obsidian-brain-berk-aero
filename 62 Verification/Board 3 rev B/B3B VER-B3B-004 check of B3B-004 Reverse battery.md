---
aliases:
  - "B3B VER-B3B-004"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-004 check of B3B-004 Reverse battery

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a|B3B-004]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a\|B3B-004]] |
| Check | Reverse battery |
| Acceptance | No current and no damage with a reversed 8.4 V supply (1 A limit) |
| Implementation | bench supply reversed on J4 |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
