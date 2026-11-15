---
aliases:
  - "B3 B3-004"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-004 Run from Board 1 J_PWR2 (5V_B3, TPS2557 limit 1.39-1.82 A)

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Run from [[Board 1]] J_PWR2 (5V_B3, [[TPS2557]] limit 1.39-1.82 A) with peak load below the minimum limit |
| Source | [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | Calculated peak <= 1.19 A (Board 1 budget) and < 1.39 A |
| Verification_method | Analysis (03_analysis/power_budget.md) + bench current measurement |
| Status | PROPOSED |
