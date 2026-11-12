---
aliases:
  - "CV3 LR-20"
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

# CV3 LR-20 Low-amplitude, high-resolution analog signals are highly

**Board:** [[Carrier v3]]  
**Record:** `LR-20` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 70-12 13.13.2.3a, 13.13.3a/c |
| Rule (as written) | Low-amplitude, high-resolution analog signals are *highly critical*: they shall have a [[Solid ground plane\|ground plane]] and minimum track length, and get priority in [[Placement by noise and function\|placement]] and routing |
| Applies here | LC_SIG± (about 2 mV/V × 3.3 V = 6.6 mV full scale), AVDD_SEL/REFP |
| Verification | `checks.py` M1, M2 |
