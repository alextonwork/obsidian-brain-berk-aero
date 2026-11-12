---
aliases:
  - "LCP D61"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D61 Lockout start kept in an RTC backup register that survives

**Board:** [[LC paper design]]  
**Record:** `D61` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Lockout start kept in an RTC backup register that survives MCU resets; after battery loss the full wait runs at power-up before arming |
| Reason | Reviewer round 2 B6 |
