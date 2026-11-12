---
aliases:
  - "LCP D69"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D69 Watchdog TPS3430, SET 18, CWD 330 pF, CRST open; open

**Board:** [[LC paper design]]  
**Record:** `D69` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Watchdog: [[Window watchdog\|TPS3430]], SET 1:8, CWD 330 pF, CRST open; open window from at most 11.0 ms to at least 72.9 ms, kick every 50 ms, WDO low 170 to 230 ms |
| Reason | States what "too fast" and "too slow" mean (round 3 B9) |
