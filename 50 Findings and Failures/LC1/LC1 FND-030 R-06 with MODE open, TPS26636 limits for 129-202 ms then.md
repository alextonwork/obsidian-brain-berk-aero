---
aliases:
  - "LC1 FND-030"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-030 R-06 with MODE open, TPS26636 limits for 129-202 ms then

**Board:** [[LC1]]  
**Record:** `FND-030` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | disclose |
| Finding | R-06: with MODE open, [[TPS26636]] limits for 129-202 ms then latches off; a loop low enough to reach the 4.47-5.15 A limit (below about 1.5-1.8 Ohm) gets a pulse of 0.2 s at most |
| Source | SRC-131 R-06; [[TI TPS2663x eFuse datasheet\|SRC-102]] Table 8-1, sec 6.6 |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| Current implementation | U5 MODE |
| Action to close | No board change. Fits bridgewire [[igniter\|e-matches]]; may not light slow igniters (0.7 Ohm Estes type). Decide with [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] and test on a 0.7 Ohm dummy. Firmware: fault reset is SHDN low-to-high (firmware_requirements.md) |
| Status | OPEN, tracked by the review thread with [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] |

## What this means
Bridgewire e-matches fire in a few ms, well inside the [[eFuse]]'s current-limit time. A slow, low-resistance igniter may not, so this stays open until the igniter model ([[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire|UNK-001]]) is chosen and tested on a 0.7 Ohm [[Dummy load|dummy load]].
