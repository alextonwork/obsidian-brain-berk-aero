---
aliases:
  - "B1 VER-PWR-003"
tags:
  - verification
  - b1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 1]]"
---

# B1 VER-PWR-003 check of PWR-003 5V_SYS 3.13 A peak

**Board:** [[Board 1]]  
**Record:** `VER-[[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated|PWR-003]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| requirement (short) | 5V_SYS 3.13 A peak |
| acceptance criterion | TBD |
| design implementation | U9 [[TPS61088]], C17-C19, 5V_SYS pours; [[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces\|FND-001]]/002/012/013 |
| verification method | Analysis + test |
| evidence reference | REWORK doc measurements; bench test proposed (DOCS_REVIEW verification 1-2) |
| configuration | Board 1 rev B r35 ([[B1 CHG-001 Teardrops\|CHG-001]]..006) |
| result | analysis only |
| reviewer | bro |
| status | analysis-supported |
