---
aliases:
  - "LCP D64"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D64 U6 MR gets a power-up pulse (100 nF from ARM, 100 kohm to

**Board:** [[LC paper design]]  
**Record:** `D64` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | U6 MR gets a power-up pulse (100 nF from ARM, 100 kΩ to ground, RELEASED joins through a diode); SAFE → ARMED also needs [[Dead-man LAUNCH button\|LAUNCH]] released |
| Reason | Without it the counter could start from any value if LAUNCH is held as ARM comes up (reviewer round 3 B1) |
