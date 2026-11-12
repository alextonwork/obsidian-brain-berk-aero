---
aliases:
  - "LCP D43"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D43 The lockout timer starts on FIRE entry; ABORTED returns to

**Board:** [[LC paper design]]  
**Record:** `D43` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | The lockout timer starts on FIRE entry; ABORTED returns to SAFE only after it expires if the attempt reached FIRE |
| Reason | Formal finding 4: FIRE to ABORTED otherwise skipped the [[Range safety codes\|NAR]] misfire wait |
