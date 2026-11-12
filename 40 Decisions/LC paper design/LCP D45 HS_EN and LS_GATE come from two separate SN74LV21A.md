---
aliases:
  - "LCP D45"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D45 HS_EN and LS_GATE come from two separate SN74LV21A

**Board:** [[LC paper design]]  
**Record:** `D45` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Hardware sequencer\|HS_EN]] and LS_GATE come from two separate SN74LV21A packages, one gate used in each |
| Reason | Reviewer B2: one package was a common cause for both enables |
