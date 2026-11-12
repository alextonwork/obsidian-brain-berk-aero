---
aliases:
  - "LC1 FND-035"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-035 R-11 one 10 Ohm gate resistor shared by Q4 and Q5 (DEC-003

**Board:** [[LC1]]  
**Record:** `FND-035` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-11: one 10 Ohm gate resistor shared by Q4 and Q5 ([[LC1 DEC-003 Low-side switch IRLHS6342 replaced by two AO3400A in\|DEC-003]] says one each) |
| Source | SRC-131 R-11; [[AOS AO3400A datasheet\|SRC-113]] |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| Current implementation | R31 Q4 Q5 |
| Action to close | [[LC1 DEC-030 Q6 (HOT lamp) and Q7 (buzzer) are AO3400A instead of 2N7002\|DEC-030]]: Q5 gate on R126 10 Ohm with R127 100k [[Pull-up resistor\|pull-down]] (net LS_G2); Q4 keeps R31/R32 |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
