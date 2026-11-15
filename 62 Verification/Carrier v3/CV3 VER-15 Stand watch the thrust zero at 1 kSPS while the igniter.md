---
aliases:
  - "CV3 VER-15"
tags:
  - verification
  - cv3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Carrier v3]]"
---

# CV3 VER-15 Stand watch the thrust zero at 1 kSPS while the igniter

**Board:** [[Carrier v3]]  
**Record:** `VER-15` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Requirements | [[CV3 THR-003 Zero-load noise on the PCB is no worse than on the\|THR-003]] |
| Check | Stand: watch the thrust zero at 1 kSPS while the [[igniter]] circuit fires into a [[Dummy load\|dummy load]] (no motor). Pass = no offset step or spike above the [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline\|VER-08]] noise band ([[CV3 FND-17 library review 2026-11-14) Load-cell inputs LC_SIG+- have\|FND-17]] b) |
| Method | test |
| Who | bro |
| Evidence | - |
| Result | - |
| Status | PROPOSED, not run |
