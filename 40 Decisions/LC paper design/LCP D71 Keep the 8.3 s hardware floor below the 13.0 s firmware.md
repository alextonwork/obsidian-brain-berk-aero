---
aliases:
  - "LCP D71"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware

**Board:** [[LC paper design]]  
**Record:** `D71` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Keep the 8.3 s hardware floor below the 13.0 s firmware fire time; a firmware fault with [[Dead-man LAUNCH button\|LAUNCH]] held fires early, not unintentionally |
| Reason | The floor must sit below the firmware time at every tolerance; only a held press, which is launch intent, can reach it (round 3 B2, accepted and disclosed) |
