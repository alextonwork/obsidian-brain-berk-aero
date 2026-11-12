---
aliases:
  - "B1 VER-GPS-001"
tags:
  - verification
  - b1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 1]]"
---

# B1 VER-GPS-001 check of GPS-001 GPS + active antenna

**Board:** [[Board 1]]  
**Record:** `VER-[[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V|GPS-001]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]] |
| requirement (short) | GPS + active antenna |
| acceptance criterion | fix on bench |
| design implementation | U6, J_GPS1, L3 bias, 51 ohm feed |
| verification method | Test |
| evidence reference | z.py calc |
| configuration | Board 1 rev B r35 ([[B1 CHG-001 Teardrops\|CHG-001]]..006) |
| result | analysis only |
| reviewer | bro |
| status | open |
