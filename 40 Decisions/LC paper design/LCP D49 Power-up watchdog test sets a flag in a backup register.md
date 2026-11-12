---
aliases:
  - "LCP D49"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D49 Power-up watchdog test sets a flag in a backup register

**Board:** [[LC paper design]]  
**Record:** `D49` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Power-up watchdog test sets a flag in a backup register before withholding the kick; the reset that follows with the flag set is a pass, without the flag it is a hard fault |
| Reason | Reviewer B6 |
