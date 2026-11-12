---
aliases:
  - "LC1 FND-005"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-005 TPS26636 RON (about 30-53 mOhm) and two AO3400A in parallel

**Board:** [[LC1]]  
**Record:** `FND-005` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | disclose |
| Finding | [[TPS26636]] RON (about 30-53 mOhm) and two [[MOSFET\|AO3400A]] in parallel add resistance to the fire loop, lowering fire-current margin by roughly 2 % |
| Source | [[TI TPS2663x eFuse datasheet\|SRC-102]]; [[AOS AO3400A datasheet\|SRC-113]]; [[Berk launch controller paper design\|SRC-101]] [[LCP D27 Headline fire current is the countdown-abort corner (6.8 V\|D27]] |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| Current implementation | [[LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP\|DEC-002]]/003 |
| Action to close | Recompute worst corner in analysis/ with the new RON |
| Status | OPEN, not blocking fabrication (review thread, delegated by bro, 2026-11-12) |
