---
aliases:
  - "LCP D19"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D19 USED flip-flop cleared by a plain RC on its asynchronous

**Board:** [[LC paper design]]  
**Record:** `D19` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | [[Hardware sequencer\|USED flip-flop]] cleared by a plain RC on its asynchronous clear; [[Window comparator\|window comparator]] is a single TLV3201 |
| Reason | A slow edge on an asynchronous clear can only clear, so no [[Power-on reset\|POR]] comparator is needed; one fewer part |
