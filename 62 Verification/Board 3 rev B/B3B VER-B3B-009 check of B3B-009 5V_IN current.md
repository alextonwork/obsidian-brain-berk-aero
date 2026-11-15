---
aliases:
  - "B3B VER-B3B-009"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-009 check of B3B-009 5V_IN current

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-009 Logic runs from Board 1 J_PWR2 (TPS2557 limit 1.39-1.82 A)|B3B-009]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-009 Logic runs from Board 1 J_PWR2 (TPS2557 limit 1.39-1.82 A)\|B3B-009]] |
| Check | 5V_IN current |
| Acceptance | <= 0.3 A with servos running |
| Implementation | bench supply on J1 |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
