---
aliases:
  - "LC1 FND-042"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-042 MSFC asks for = 1.5 x all-fire at the initiator. With the

**Board:** [[LC1]]  
**Record:** `FND-042` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | MSFC asks for >= 1.5 x [[All-fire and no-fire current\|all-fire]] at the [[igniter\|initiator]]. With the [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] basis (2.0 A all-fire, 2.0 ohm) and 50 ft of 18 AWG leads (0.64 ohm loop) LC1 delivers about 2.2 A at 6.0 V pack, 2.7 A at 7.4 V, 3.1 A at 8.4 V; 3.0 A needs about 8.1 V |
| Source | SRC-139 sec 3.9.1 p.15; SRC-140 p.2-3; SRC-144 (50 ft cable); [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| Current implementation | pack, U5, J7 |
| Action to close | No board change. Real e-matches (all-fire 0.37-1.0 A, SRC-140) get > 2 x at any pack voltage. Firmware arm guard FW-11 (refuse ARM below a pack voltage set from the chosen igniter). Close with [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] and the LC1-022 dummy test. Note: the [[Li-ion 2S pack\|2S pack]] cannot meet 1.5 x at the 2.0 A all-fire basis below about 8.1 V. If [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] turns out to be a 2 A all-fire igniter, the fix is the pack (or lead gauge/length), not firmware |
| Status | OPEN, tracked with [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire\|UNK-001]] |
