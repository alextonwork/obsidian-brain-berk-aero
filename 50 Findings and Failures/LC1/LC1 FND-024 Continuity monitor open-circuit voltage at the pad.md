---
aliases:
  - "LC1 FND-024"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-024 Continuity monitor open-circuit voltage at the pad

**Board:** [[LC1]]  
**Record:** `FND-024` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | safety |
| Finding | Continuity monitor open-circuit voltage at the pad terminals is about 3.0 V (3.3 V ARM minus [[Schottky diode\|BAT54W]] drop); AFSPCMAN asks for 1 V or less |
| Source | [[AFSPCMAN 91-710 Vol 3 range safety\|SRC-128]] 13.3.6.12; [[Berk launch controller paper design\|SRC-101]] [[LCP D16 Initiator assumed 0.65 to 2.0 ohm, all-fire budget 2.0 A\|D16]] |
| Requirements | [[LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire\|LC1-007]] |
| Current implementation | R40 [[LCP D6 ABORT press-and-release test at every arming instead of\|D6]] R41 [[Continuity sense\|continuity sense]] |
| Action to close | Energy into a connecting [[igniter]] is about 45 nJ (C15/C16 10 nF at 3 V) and current stays under 1.6 mA ([[LC1 FND-021 Continuity test current vs the range-safety limit (110 of\|FND-021]]), so [[All-fire and no-fire current\|no-fire]] margin holds. Meeting 1 V would cut the sense signal from about 1.5 mA to about 0.35 mA. Not changed. bro to decide: accept as a ground-test deviation, or ask for a 1 V clamp redesign |
| Status | OPEN |
