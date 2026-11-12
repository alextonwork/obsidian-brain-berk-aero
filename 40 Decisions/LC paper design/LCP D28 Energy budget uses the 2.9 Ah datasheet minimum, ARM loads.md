---
aliases:
  - "LCP D28"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D28 Energy budget uses the 2.9 Ah datasheet minimum, ARM loads

**Board:** [[LC paper design]]  
**Record:** `D28` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Energy budget]] uses the 2.9 Ah datasheet minimum, ARM loads at battery voltage through the [[LDO]], [[Launch controller state machine\|LOCKOUT]] counted as armed, and a 25 % mission margin |
| Reason | Numbers P1, P2, P14; a budget should not rest on typicals |
