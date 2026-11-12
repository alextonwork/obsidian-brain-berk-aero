---
aliases:
  - "LCP D70"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D70 CD74HC4060 oscillator drawn with its RC node Rt to RTC, Ct

**Board:** [[LC paper design]]  
**Record:** `D70` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Ripple counter timer\|CD74HC4060]] oscillator drawn with its RC node: Rt to RTC, Ct to CTC, Rs 115 kΩ to RS |
| Reason | The timer must be checkable against the drawing (round 3 B12) |
