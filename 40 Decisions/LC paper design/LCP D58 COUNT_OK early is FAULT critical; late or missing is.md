---
aliases:
  - "LCP D58"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D58 COUNT_OK early is FAULT critical; late or missing is

**Board:** [[LC paper design]]  
**Record:** `D58` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Hardware sequencer\|COUNT_OK]] early is FAULT critical; late or missing is ABORTED (PRESS INTERRUPTED); 1 ms RC on PRESSED/RELEASED against bounce |
| Reason | Reviewer round 2 B3: a glove slip resets the hardware count, which can only delay |
