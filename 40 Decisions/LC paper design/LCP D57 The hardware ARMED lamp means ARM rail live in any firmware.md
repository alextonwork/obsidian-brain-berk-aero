---
aliases:
  - "LCP D57"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D57 The hardware ARMED lamp means ARM rail live in any firmware

**Board:** [[LC paper design]]  
**Record:** `D57` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | The hardware ARMED lamp means "ARM rail live" in any firmware state; SAFE never lights while it is on; [[Launch controller state machine\|LOCKOUT]] shows ARMED until the key is in SAFE |
| Reason | Reviewer round 2 B2 |
