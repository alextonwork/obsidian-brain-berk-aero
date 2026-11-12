---
aliases:
  - "LC1 FND-034"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-034 R-10 counter reset CNT_MR was RELEASED minus a 1N4148 drop

**Board:** [[LC1]]  
**Record:** `FND-034` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-10: counter reset CNT_MR was RELEASED minus a 1N4148 drop, about 2.8 V against VIH 2.31 V |
| Source | SRC-131 R-10; SRC-134 |
| Requirements | [[LC1 LC1-003 Hardware count timer high side cannot enable earlier than\|LC1-003]] |
| Current implementation | [[LCP D8 Loop current is measured from V(FIRE-)R_R rather than\|D8]] |
| Action to close | [[LC1 DEC-030 Q6 (HOT lamp) and Q7 (buzzer) are AO3400A instead of 2N7002\|DEC-030]]: [[LCP D8 Loop current is measured from V(FIRE-)R_R rather than\|D8]] is now 1N5819HW [[Schottky diode\|Schottky]] on the same SOD-123 land; CNT_MR about 3.1 V at microamp current |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
