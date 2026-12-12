---
aliases:
  - "B2B VER-REQ-B2B-008"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-008 check of REQ-B2B-008 J5 pin map vs TF02-Pro manual (red +5

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-008 Lidar 40 m class (TF02-Pro) on USART2; TF-Luna footprint|REQ-B2B-008]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-008 Lidar 40 m class (TF02-Pro) on USART2; TF-Luna footprint\|REQ-B2B-008]] |
| Check | J5 pin map vs TF02-Pro manual (red +5 V pin 1); J11 pin map vs rev A J5 |
| Kind | executed (inspection) |
| Result | PASS on paper; wire colours to be checked on the real part ([[B2B UNK-254 TF02-Pro plug pin order against J5\|UNK-254]]) |
| Evidence | [[Board generator pipeline\|design.py]] [[TF-Luna\|lidar]] block; [[B2B SRC-259 TF02-Pro LiDAR product manual\|SRC-259]]; [[B2B SRC-201 Benewake TF-Luna Product Manual\|SRC-201]] |
