---
aliases:
  - "LC1 FND-007"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-007 Buzzer BZ1 part and pin pitch not verified against a

**Board:** [[LC1]]  
**Record:** `FND-007` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Buzzer BZ1 part and pin pitch not verified against a datasheet |
| Source | none yet |
| Requirements | [[LC1 LC1-016 POWER, ARMED, HOT and CHG lamps are hardware-driven\|LC1-016]] |
| Current implementation | Generic 12 mm active buzzer footprint |
| Action to close | Pick the exact part before ordering |
| Status | OPEN, not blocking fabrication; pick the buzzer before the [[Parts order\|parts order]] (review thread, delegated by bro, 2026-11-12) |
