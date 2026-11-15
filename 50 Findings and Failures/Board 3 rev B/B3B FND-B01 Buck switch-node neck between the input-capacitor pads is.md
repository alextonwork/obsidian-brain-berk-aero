---
aliases:
  - "B3B FND-B01"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B01 Buck switch-node neck between the input-capacitor pads is

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B01` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | analysis |
| Finding | Buck [[Switch node\|switch-node]] neck between the input-capacitor [[Pad size\|pads]] is 1.0 mm wide and ~4 mm long on [[Copper weight\|1 oz copper]]. A long-trace chart gives ~2.4 A at 10 C rise; the rail runs 3.4 A continuous (6 A peak) |
| Source | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] 13.6.2; 03_analysis/power_budget.md |
| Req_ids | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]] |
| Current implementation | Neck R ~2 mOhm, 23 mW at 3.4 A and 71 mW at 6 A, between the large SW pin/inductor copper; TI's own SOT-563 layout runs SW between the input caps ([[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] 10.2) |
| Action to close | Review thread: accept as a justified short-neck exception, or ask for a parallel B.Cu SW strap. Bench: IR/thermocouple check at 3.4 A |
| Status | ACCEPTED as a justified exception (2026-11-14, review thread, delegated by bro): reviewer's solver 3.15 mOhm, 36 mW at 3.4 A |
