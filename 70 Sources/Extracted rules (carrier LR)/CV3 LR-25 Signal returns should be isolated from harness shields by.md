---
aliases:
  - "CV3 LR-25"
tags:
  - rule
  - library-rule
  - cv3
type: rule
cssclasses:
  - bk-rule
boards:
  - "[[Carrier v3]]"
---

# CV3 LR-25 Signal returns should be isolated from harness shields by

**Board:** [[Carrier v3]]  
**Record:** `LR-25` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | HDBK-4001A §5.2.3 |
| Rule (as written) | Signal returns should be isolated from harness shields by ≥ 1 MΩ |
| Applies here | [[Load cell\|Load-cell]] 5th wire is currently tied to signal GND. **Finding [[CV3 FND-04 Load-cell shield (5th wire) is tied to signal GND at J8.5\|FND-04]]** |
| Verification | Schematic + [[Continuity sense\|continuity test]] |
