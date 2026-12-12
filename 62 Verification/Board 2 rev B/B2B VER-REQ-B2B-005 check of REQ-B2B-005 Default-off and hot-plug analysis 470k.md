---
aliases:
  - "B2B VER-REQ-B2B-005"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-005 check of REQ-B2B-005 Default-off and hot-plug analysis 470k

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-005 Computer rail is off with a blank or resetting supervisor|REQ-B2B-005]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-005 Computer rail is off with a blank or resetting supervisor\|REQ-B2B-005]] |
| Check | Default-off and hot-plug analysis: 470k [[Pull-up resistor\|pull-down]]; C_GS/C_GD divider couples 0.75 V, under VGS(th) 1.7 V min |
| Kind | executed (analysis) |
| Result | PASS on paper |
| Evidence | [[B2B DEC-256 Q3 gate network 47k gate to source, 22k to Q4 (2N7002), 1\|DEC-256]]; [[B2B DEC-258 The computer rail is OFF with no firmware (470k pull-down\|DEC-258]]; [[B2B SRC-255 AO4407A 30 V P-channel MOSFET\|SRC-255]] |
