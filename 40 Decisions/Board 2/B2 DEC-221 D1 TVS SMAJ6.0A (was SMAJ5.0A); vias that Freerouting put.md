---
aliases:
  - "B2 DEC-221"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-221 D1 TVS SMAJ6.0A (was SMAJ5.0A); vias that Freerouting put

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-221` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | D1 [[TVS diode\|TVS]] SMAJ6.0A (was SMAJ5.0A); [[Via\|vias]] that [[Freerouting]] put within the 0.5 mm edge rule are moved inward and, where needed, shrunk to 0.5/0.2 mm |
| Why | VRWM 6.0 V clears the 5.25 V rail (review B2-04); stock checked ([[B2 FND-204 SMAJ5.0A and the 2x20 socket stock not verified\|FND-204]]). Freerouting does not see the ECSS edge rule ([[B2 DEC-210 Copper-to-edge rule 0.5 mm (min_copper_edge_clearance)\|DEC-210]]); JLC 4-layer via minimum is 0.25/0.15 mm |
| Sources | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] (8.4 l), [[B2 SRC-211 LCSC product pages + findchips.com distributor table\|SRC-211]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
