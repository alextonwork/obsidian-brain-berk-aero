---
aliases:
  - "LC1 FND-027"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-027 R-03 shunt sense not Kelvin; R34 tapped SHUNT_P at Q5

**Board:** [[LC1]]  
**Record:** `FND-027` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-03: shunt sense not Kelvin; R34 tapped SHUNT_P at Q5 source, 7.6 mOhm of copper before the 10 mOhm shunt |
| Source | SRC-131 R-03 |
| Requirements | [[LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire\|LC1-007]] |
| Current implementation | R33 R34 SHUNT_ADC |
| Action to close | [[LC1 DEC-027 Shunt sense is Kelvin R34 now connects to R33 pad 1 by a\|DEC-027]]: R34 now taps R33 pad 1 through a 0.2 mm track that touches no other SHUNT_P copper. C17 ground still returns through the plane, not to R33 pad 2 (small error, disclosed) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
