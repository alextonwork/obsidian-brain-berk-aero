---
aliases:
  - "B2B VER-REQ-B2B-006"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-006 check of REQ-B2B-006 ADC scaling dividers 470k82k (16.8 V

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-006 Supervisor measures battery voltage, computer-rail voltage|REQ-B2B-006]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-006 Supervisor measures battery voltage, computer-rail voltage\|REQ-B2B-006]] |
| Check | ADC scaling: dividers 470k/82k (16.8 V reads 2.50 V); current 0.5 V/A, full scale 6.6 A |
| Kind | executed (analysis) |
| Result | PASS on paper |
| Evidence | [[Board generator pipeline\|design.py]]; [[B2B SRC-256 INA180 low- and high-side voltage output current-sense\|SRC-256]] |
