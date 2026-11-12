---
aliases:
  - "LCP D1"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D1 Keep the dead-bus architecture two series switches

**Board:** [[LC paper design]]  
**Record:** `D1` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | Keep the dead-bus architecture: two series switches ([[TPS26636\|high-side eFuse]], [[MOSFET\|low-side MOSFET]]) with separate enables |
| Reason | Removes every first-order path to the [[igniter\|initiator]] that a relay-and-MCU design has |
