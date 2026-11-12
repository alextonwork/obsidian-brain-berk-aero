---
aliases:
  - "B1 DEC-009"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-009 Wire strain-relief holes at the pyro battery and arm pads

**Board:** [[Board 1]]  
**Record:** `DEC-009` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Wire strain-relief holes at the pyro battery and arm [[Pad size\|pads]] are deleted instead of moved onto the board. |
| Why | They were outside the [[Board outline\|outline]] ([[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1\|FND-024]]) and there is no free area beside the pads; hold-down is RTV plus strap (bro 2026-11-08). |
| Sources | [[GSFC-STD-8001 QA requirements for PCBs\|SRC-007]] |
| Requirements | [[B1 MECH-001 Four M3 mounting holes with 2 mm keepout\|MECH-001]] |
| Status | AI-proposed, implemented in [[B1 CHG-008 Off-board holes and sensor no-go areas\|CHG-008]] (r36). Not reviewed. |
