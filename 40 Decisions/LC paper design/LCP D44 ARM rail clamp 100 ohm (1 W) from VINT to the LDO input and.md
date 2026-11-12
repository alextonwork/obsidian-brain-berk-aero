---
aliases:
  - "LCP D44"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D44 ARM rail clamp 100 ohm (1 W) from VINT to the LDO input and

**Board:** [[LC paper design]]  
**Record:** `D44` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | ARM rail clamp: 100 Ω (1 W) from [[Key switch and ABORT\|VINT]] to the [[LDO]] input and a 3.6 V Zener on the ARM rail; firmware reads the ARM rail and calls above 3.6 V a critical fault |
| Reason | Reviewer B1: a shorted LDO would put the pack voltage on 5.5 V logic |
