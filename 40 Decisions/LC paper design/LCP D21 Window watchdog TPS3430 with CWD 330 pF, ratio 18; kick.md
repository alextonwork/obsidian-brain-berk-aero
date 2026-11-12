---
aliases:
  - "LCP D21"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D21 Window watchdog TPS3430 with CWD 330 pF, ratio 18; kick

**Board:** [[LC paper design]]  
**Record:** `D21` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | [[Window watchdog]] TPS3430 with CWD 330 pF, ratio 1:8; kick every 50 ms |
| Reason | TPS3430 cannot make 20 to 80 ms; this gives about 11 to 73 ms worst case |
