---
aliases:
  - "LCP D50"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D50 COUNT_OK latches a diode from Q14 to the oscillator node

**Board:** [[LC paper design]]  
**Record:** `D50` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Hardware sequencer\|COUNT_OK]] latches: a diode from [[Ripple counter timer\|Q14]] to the oscillator node stops the counter until RELEASED resets it. Firmware expects USED high from FIRE entry until ARM power-cycles |
| Reason | Reviewer B7: Q14 toggled on a long hold and USED stays set after a shot |
