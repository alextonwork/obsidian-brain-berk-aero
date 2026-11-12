---
aliases:
  - "LCP D26"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D26 INA333 inputs through 100 kOhm each; FIRE- read by the ADC

**Board:** [[LC paper design]]  
**Record:** `D26` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-06 |
| Decision | [[Instrumentation amplifier\|INA333]] inputs through 100 kOhm each; FIRE- read by the ADC through a 100 k / 33 k divider |
| Reason | With 10 k taps a shorted [[eFuse]] pushed about 0.46 mA per tap through the [[igniter\|initiator]] into the input clamps (Numbers P4, Circuit blocker 1); 100 k keeps the worst single fault at 8.7 mA at the 8.55 V overcharge ceiling |
