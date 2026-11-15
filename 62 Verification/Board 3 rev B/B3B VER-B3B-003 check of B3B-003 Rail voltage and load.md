---
aliases:
  - "B3B VER-B3B-003"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-003 check of B3B-003 Rail voltage and load

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A|B3B-003]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]] |
| Check | Rail voltage and load |
| Acceptance | 6.00 V +/-3 % at 0, 1, 3.4 A per rail; rail stays up for a 6 A 5 s step |
| Implementation | electronic load on J5-J8 V+ pins |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
