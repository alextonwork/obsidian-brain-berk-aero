---
aliases:
  - "CV3 UNK-006"
tags:
  - unknown
  - cv3
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Carrier v3]]"
---

# CV3 UNK-006 ADS1220 with AVDD = 5 V and DVDD = 3.3 V (ADS 2, and 1 when

**Board:** [[Carrier v3]]  
**Record:** `UNK-006` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | [[ADS1220]] with AVDD = 5 V and DVDD = 3.3 V (ADS #2, and #1 when J4 = 5VA) |
| Current value / assumption | Believed allowed; not checked |
| Why it matters | Could over-stress the ADS1220 digital I/O |
| Owner | Claude (needs datasheet) |
| Plan | ADS1220 datasheet abs max / rec op |
| Status | OPEN |
