---
aliases:
  - "LCP D18"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D18 Count timer is TI CD74HC4060 (k = 2.2, MR also stops the

**Board:** [[LC paper design]]  
**Record:** `D18` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | Count timer is TI [[Ripple counter timer\|CD74HC4060]] (k = 2.2, MR also stops the oscillator); oscillator constant tolerance ±10 % assumed and each unit's count time measured at end-of-line |
| Reason | Vendors disagree on k (2.2 vs 2.5), so the formula is treated as approximate and production test closes the gap |
