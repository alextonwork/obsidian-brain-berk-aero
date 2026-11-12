---
aliases:
  - "CV3 VER-02"
tags:
  - verification
  - cv3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Carrier v3]]"
---

# CV3 VER-02 Outline 150 x 100, 4 corner holes, keepouts LR-03LR-04

**Board:** [[Carrier v3]]  
**Record:** `VER-02` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Requirements | [[CV3 SYS-002 Board outline = 160 x 100 mm (main design reserves 160 x\|SYS-002]], [[CV3 SYS-003 Four M3 corner holes for nylon standoffs on the 3 mm\|SYS-003]] |
| Check | [[Board outline\|Outline]] 150 x 100, 4 corner holes, keepouts [[CV3 LR-03 Via pad to mechanical hole ge 1.0 mm; track to screw ge 0.5\|LR-03]]/[[CV3 LR-04 Screw hole edge to PCB edge ge 1.0 mm (1.5 mm recommended)\|LR-04]] |
| Method | analysis ([[Geometry checks script\|checks.py]] R4/R5) |
| Who | Claude |
| Evidence | 03_analysis/geometry/v3_checks_final.json |
| Result | see file |
| Status | EXECUTED by Claude, not reviewed |
