---
aliases:
  - "B3 FND-301"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-301 Worst-tolerance peak 5V_IN load 1.29 A (all four motors

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-301` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | analysis |
| Finding | Worst-tolerance peak 5V_IN load 1.29 A (all four motors stalled at full voltage, coils at -7 %, 5.25 V) exceeds [[Board 1]]'s 1.19 A allowance for Board 3, though it stays below the 1.39 A minimum port limit |
| Source | 03_analysis/power_budget.md; [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]]; [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Req_ids | [[B3 B3-004 Run from Board 1 J_PWR2 (5V_B3, TPS2557 limit 1.39-1.82 A)\|B3-004]] |
| Current implementation | Nominal peak 1.17 A |
| Action to close | Firmware: cap IRUN at about 110 mA, use standstill current reduction (the worm gear self-locks). Or bro accepts the 0.1 A overshoot of the allowance. bro's call |
| Status | OPEN |
