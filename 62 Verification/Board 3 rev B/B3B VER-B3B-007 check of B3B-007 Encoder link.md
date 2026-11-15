---
aliases:
  - "B3B VER-B3B-007"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-007 check of B3B-007 Encoder link

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-007 Read four remote AS5048A absolute encoders over SPI on 305|B3B-007]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-007 Read four remote AS5048A absolute encoders over SPI on 305\|B3B-007]] |
| Check | Encoder link |
| Acceptance | 10k reads per encoder with servos running and no errors |
| Implementation | firmware log |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
