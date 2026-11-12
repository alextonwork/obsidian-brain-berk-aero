---
aliases:
  - "B1 DEC-003"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-003 Port current limits R21 = 53.6k (1.80-2.28 A) and R23 =

**Board:** [[Board 1]]  
**Record:** `DEC-003` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Port current limits: R21 = 53.6k (1.80–2.28 A) and R23 = 68.1k (1.39–1.82 A). |
| Why | Keeps the battery current below the [[BATFET]]'s 6 A OCP. |
| Sources | [[TI BQ25622 datasheet\|SRC-002]], [[TPS2557]] |
| Requirements | [[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch\|PWR-004]] |
| Status | AI-proposed. Rests on [[B1 UNK-002 Board 23 real 5 V current\|UNK-002]]. |
