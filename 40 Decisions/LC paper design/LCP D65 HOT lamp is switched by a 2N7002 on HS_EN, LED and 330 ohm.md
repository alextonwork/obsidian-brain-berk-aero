---
aliases:
  - "LCP D65"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D65 HOT lamp is switched by a 2N7002 on HS_EN, LED and 330 ohm

**Board:** [[LC paper design]]  
**Record:** `D65` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Status lamps\|HOT lamp]] is switched by a 2N7002 on [[Hardware sequencer\|HS_EN]], LED and 330 Ω from MAIN; it no longer hangs from FIRE+ |
| Reason | FIRE+ sits near 3 V from the sense source with the leads open, and can be low while the [[eFuse]] limits into a low loop (round 3 B3) |
