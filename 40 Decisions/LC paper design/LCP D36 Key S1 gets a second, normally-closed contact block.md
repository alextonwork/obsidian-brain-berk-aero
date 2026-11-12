---
aliases:
  - "LCP D36"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D36 Key S1 gets a second, normally-closed contact block

**Board:** [[LC paper design]]  
**Record:** `D36` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Key S1 gets a second, normally-closed contact block (Schneider ZBE102) read by the MCU as KEY_SAFE; ARM requires NO closed and NC open, any disagreement is FAULT (hard) |
| Reason | [[Formal model checking\|Formal model]]: a key contact that welds after boot was a [[Cut set\|first-order cut set]]; the NC block has positive opening and does not share the weld |
