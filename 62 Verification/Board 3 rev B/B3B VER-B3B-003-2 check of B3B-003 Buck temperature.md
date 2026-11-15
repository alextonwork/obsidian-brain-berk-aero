---
aliases:
  - "B3B VER-B3B-003-2"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-003-2 check of B3B-003 Buck temperature

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A|B3B-003]]-2` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]] |
| Check | Buck temperature |
| Acceptance | IC case < 100 C at 3.4 A 5 min and 6 A 5 s ([[B3B FND-B03 Buck thermal about +30 C at 3.4 A, about +78 C at 6 A\|FND-B03]]) |
| Implementation | thermocouple or IR |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
