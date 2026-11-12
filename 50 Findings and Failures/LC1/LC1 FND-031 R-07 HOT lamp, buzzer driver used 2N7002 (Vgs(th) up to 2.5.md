---
aliases:
  - "LC1 FND-031"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-031 R-07 HOT lamp, buzzer driver used 2N7002 (Vgs(th) up to 2.5

**Board:** [[LC1]]  
**Record:** `FND-031` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-07: [[Status lamps\|HOT lamp]], buzzer driver used 2N7002 (Vgs(th) up to 2.5 V) from 3.3 V gates |
| Source | SRC-131 R-07; [[AOS AO3400A datasheet\|SRC-113]] |
| Requirements | [[LC1 LC1-009 Countdown dial sets the launch countdown; no position gives\|LC1-009]] |
| Current implementation | Q6 Q7 |
| Action to close | [[LC1 DEC-030 Q6 (HOT lamp) and Q7 (buzzer) are AO3400A instead of 2N7002\|DEC-030]]: Q6 and Q7 are [[MOSFET\|AO3400A]] (Vgs(th) max 1.45 V), same [[Package types\|SOT-23]] pinout. Q3 stays 2N7002 (5 V VBUS drive) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
