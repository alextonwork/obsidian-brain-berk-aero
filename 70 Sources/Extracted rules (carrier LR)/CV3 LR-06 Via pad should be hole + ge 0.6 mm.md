---
aliases:
  - "CV3 LR-06"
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

# CV3 LR-06 Via pad should be hole + ge 0.6 mm

**Board:** [[Carrier v3]]  
**Record:** `LR-06` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 7.5.3f |
| Rule (as written) | [[Via]] pad should be hole + ≥ 0.6 mm |
| Reason | Same |
| Applies here | v2 vias are 0.3 / 0.6 (+0.3). **Fails** |
| Verification | `checks.py` R2 |
