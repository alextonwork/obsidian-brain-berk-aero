---
aliases:
  - "LCP D67"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D67 Lamp and display rules ARMED stays lit by hardware in

**Board:** [[LC paper design]]  
**Record:** `D67` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Lamp and display rules: ARMED stays lit by hardware in ABORTED until the key is in SAFE, display KEY TO SAFE; SAFE with key in ARM and [[Key switch and ABORT\|ABORT]] latched reads TWIST ABORT OUT; [[Launch controller state machine\|LOCKOUT]] with the key back in ARM goes to ABORTED; SAFE lamp stays off until the lockout ends |
| Reason | Removes lamp and state ambiguities (round 3 B5, B6, B7) |
