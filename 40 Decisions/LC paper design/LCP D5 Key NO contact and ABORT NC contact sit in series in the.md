---
aliases:
  - "LCP D5"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D5 Key NO contact and ABORT NC contact sit in series in the

**Board:** [[LC paper design]]  
**Record:** `D5` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | Key NO contact and [[Key switch and ABORT\|ABORT]] NC contact sit in series in the [[Dead bus fire path\|fire path]] ahead of the [[eFuse]]; the same node (VINT) feeds the [[TPS70933\|ARM LDO]] |
| Reason | Key out or ABORT pressed removes energy mechanically even if both semiconductor switches fail short; satisfies the [[Range safety codes\|NAR]] series interlock literally |
