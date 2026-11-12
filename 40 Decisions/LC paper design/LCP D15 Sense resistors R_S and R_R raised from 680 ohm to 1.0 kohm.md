---
aliases:
  - "LCP D15"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D15 Sense resistors R_S and R_R raised from 680 ohm to 1.0 kohm

**Board:** [[LC paper design]]  
**Record:** `D15` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | Sense resistors [[Continuity sense\|R_S]] and R_R raised from 680 ohm to 1.0 kohm |
| Reason | Worst single-fault current ([[eFuse]] shorted at 8.4 V) falls from about 12 mA to about 8.4 mA, below the strictest maker's maximum test current found (Daveyfire, 10 mA) |
