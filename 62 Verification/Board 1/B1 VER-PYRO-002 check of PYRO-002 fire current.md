---
aliases:
  - "B1 VER-PYRO-002"
tags:
  - verification
  - b1
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 1]]"
---

# B1 VER-PYRO-002 check of PYRO-002 fire current

**Board:** [[Board 1]]  
**Record:** `VER-[[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a|PYRO-002]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| req_id | [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a\|PYRO-002]] |
| requirement (short) | fire current |
| acceptance criterion | TBD A into 1 ohm |
| design implementation | 2x [[Pyro current limiting resistor\|CRM2512-JW-4R7ELF]] per channel; [[MOSFET\|AO3400A]] x2 |
| verification method | Analysis + dummy-load test |
| evidence reference | audit A6 calc (3.78 A) |
| configuration | Board 1 rev B r35 ([[B1 CHG-001 Teardrops\|CHG-001]]..006) |
| result | analysis only |
| reviewer | bro + pyro reviewer |
| status | analysis-supported |
