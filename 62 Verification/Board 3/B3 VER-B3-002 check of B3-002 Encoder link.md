---
aliases:
  - "B3 VER-B3-002"
tags:
  - verification
  - b3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 VER-B3-002 check of B3-002 Encoder link

**Board:** [[Board 3 gimbal board]]  
**Record:** `VER-[[B3 B3-002 Read four remote AS5048A absolute encoders over SPI on 305|B3-002]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3 B3-002 Read four remote AS5048A absolute encoders over SPI on 305\|B3-002]] |
| Check | Encoder link |
| Acceptance | 10k reads per encoder with motors running and no errors |
| Implementation | firmware log |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
