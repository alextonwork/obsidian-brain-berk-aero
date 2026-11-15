---
aliases:
  - "B3B VER-B3B-006"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-006 check of B3B-006 ADC channels

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-006 Measure the servo battery voltage, the servo supply current|B3B-006]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-006 Measure the servo battery voltage, the servo supply current\|B3B-006]] |
| Check | ADC channels |
| Acceptance | VBAT, ISERVO, VSA, VSB read within 3 % of a meter |
| Implementation | firmware log + meter |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
