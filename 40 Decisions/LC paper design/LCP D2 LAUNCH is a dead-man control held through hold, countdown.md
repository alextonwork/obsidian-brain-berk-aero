---
aliases:
  - "LCP D2"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D2 LAUNCH is a dead-man control held through hold, countdown

**Board:** [[LC paper design]]  
**Record:** `D2` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | [[Dead-man LAUNCH button\|LAUNCH]] is a dead-man control: held through hold, countdown and fire; release stops in hardware |
| Reason | Replaces the HOLD_DONE timer and LATCH flip-flop with the operator's thumb: fewer parts, matches the [[Range safety codes\|NAR]] "returns to off when released" switch, and letting go is always a stop |
