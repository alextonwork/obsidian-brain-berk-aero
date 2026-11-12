---
aliases:
  - "CV3 LR-23"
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

# CV3 LR-23 Use ground planes; route clock signals over unbroken

**Board:** [[Carrier v3]]  
**Record:** `LR-23` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 13.12.2d–g; SCAA082A §"split ground planes" |
| Rule (as written) | Use ground planes; route clock signals over unbroken planes; minimise [[Loop inductance\|loop area]]; don't split planes, and never route over a gap |
| Applies here | SPI0/SPI1 clocks |
| Verification | `checks.py` M2 (length not over plane) |
