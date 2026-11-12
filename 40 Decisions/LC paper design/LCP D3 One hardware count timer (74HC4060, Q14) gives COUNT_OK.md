---
aliases:
  - "LCP D3"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D3 One hardware count timer (74HC4060, Q14) gives COUNT_OK

**Board:** [[LC paper design]]  
**Record:** `D3` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | One hardware count timer ([[Ripple counter timer\|74HC4060]], Q14) gives [[Hardware sequencer\|COUNT_OK]] after about 10 s of continuous press |
| Reason | Counter resets instantly on release, uses a small [[C0G dielectric\|C0G]] capacitor, and a stopped oscillator fails safe |
