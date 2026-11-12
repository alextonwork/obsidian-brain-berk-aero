---
aliases:
  - "LCP D30"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D30 Diode from C_W to the ARM rail

**Board:** [[LC paper design]]  
**Record:** `D30` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | Diode from [[Fire window one-shot\|C_W]] to the ARM rail |
| Reason | Discharges the window capacitor when ARM falls, so a quick re-arm starts from a full window (Circuit note) |
