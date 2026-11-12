---
aliases:
  - "LC1 DEC-030"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-030 Q6 (HOT lamp) and Q7 (buzzer) are AO3400A instead of 2N7002

**Board:** [[LC1]]  
**Record:** `DEC-030` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Q6 ([[Status lamps\|HOT lamp]]) and Q7 (buzzer) are [[MOSFET\|AO3400A]] instead of 2N7002 (same [[Package types\|SOT-23]] pinout). [[LCP D8 Loop current is measured from V(FIRE-)R_R rather than\|D8]] (counter reset diode) is 1N5819HW [[Schottky diode\|Schottky]] instead of 1N4148W on the same SOD-123 land. Q5 has its own gate resistor R126 10 Ohm and [[Pull-up resistor\|pull-down]] R127 100k (net LS_G2), as [[LC1 DEC-003 Low-side switch IRLHS6342 replaced by two AO3400A in\|DEC-003]] intended. [[LCP D6 ABORT press-and-release test at every arming instead of\|D6]]/[[LCP D12 Answers to Design Questions lettered A to H in listed\|D12]] MPN changed to Nexperia BAT54W,115 for stock |
| Why | Review R-07 (2N7002 Vgs(th) up to 2.5 V from a 3.3 V gate; HOT is a safety lamp), R-10 (CNT_MR about 2.8 V vs VIH 2.31 V; now about 3.1 V), R-11. BAT54W-7-F had no cut-tape stock |
| Sources | SRC-131 R-07, R-10, R-11; [[AOS AO3400A datasheet\|SRC-113]]; SRC-134; SRC-135 |
| Status | PROPOSED |
