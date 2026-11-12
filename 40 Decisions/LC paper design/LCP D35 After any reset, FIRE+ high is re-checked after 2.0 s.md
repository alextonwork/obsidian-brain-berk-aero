---
aliases:
  - "LCP D35"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D35 After any reset, FIRE+ high is re-checked after 2.0 s

**Board:** [[LC paper design]]  
**Record:** `D35` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | After any reset, FIRE+ high is re-checked after 2.0 s before it is classed as a critical high-side short |
| Reason | [[Formal model checking\|Formal model]]: an MCU reset inside the 1.8 s [[Fire window one-shot\|fire window]] otherwise latched a no-fault unit into service-only FAULT (P4, P9) |
