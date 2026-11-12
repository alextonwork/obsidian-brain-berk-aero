---
aliases:
  - "LCP D29"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D29 Firmware sets FIRE_CMD (low side) before the FIRE_REQ edge

**Board:** [[LC paper design]]  
**Record:** `D29` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Firmware sets FIRE_CMD (low side) before the FIRE_REQ edge (high side) |
| Reason | Closing the low side first means the [[eFuse]] sees the load as it turns on, so the step cannot fast-trip it (Circuit note) |
