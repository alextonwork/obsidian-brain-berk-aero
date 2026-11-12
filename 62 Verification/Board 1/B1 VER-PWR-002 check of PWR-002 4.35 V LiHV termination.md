---
aliases:
  - "B1 VER-PWR-002"
tags:
  - verification
  - b1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 1]]"
---

# B1 VER-PWR-002 check of PWR-002 4.35 V LiHV termination

**Board:** [[Board 1]]  
**Record:** `VER-[[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell|PWR-002]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| requirement (short) | 4.35 V [[LiHV cell\|LiHV]] termination |
| acceptance criterion | TBD tolerance |
| design implementation | U8 [[BQ25622]]; firmware must set VREG over [[I2C]] |
| verification method | Test + firmware review |
| evidence reference | none |
| configuration | - |
| result | not executed |
| reviewer | bro |
| status | open |
