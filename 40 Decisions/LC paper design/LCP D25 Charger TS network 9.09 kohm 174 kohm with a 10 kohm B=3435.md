---
aliases:
  - "LCP D25"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D25 Charger TS network 9.09 kohm 174 kohm with a 10 kohm B=3435

**Board:** [[LC paper design]]  
**Record:** `D25` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | Charger [[NTC temperature window\|TS network]] 9.09 kohm / 174 kohm with a 10 kohm B=3435 NTC |
| Reason | Maps the [[BQ25886]] fixed thresholds to about 0 C and 45 C, inside the cell's 0 to 50 C charge range |
