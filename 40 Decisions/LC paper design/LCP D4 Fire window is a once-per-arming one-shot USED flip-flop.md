---
aliases:
  - "LCP D4"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D4 Fire window is a once-per-arming one-shot USED flip-flop

**Board:** [[LC paper design]]  
**Record:** `D4` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | [[Fire window one-shot\|Fire window]] is a once-per-arming one-shot: [[Hardware sequencer\|USED flip-flop]] clocked by FIRE_REQ, ended by an RC comparator about 1.5 s later |
| Reason | Bounds energy in time independent of the counter tolerance; a second edge cannot reopen it |
