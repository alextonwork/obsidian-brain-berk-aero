---
aliases:
  - "B3B B3B-009"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-009 Logic runs from Board 1 J_PWR2 (TPS2557 limit 1.39-1.82 A)

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-009` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Logic runs from [[Board 1]] J_PWR2 ([[TPS2557]] limit 1.39-1.82 A) well below its limit |
| Source | [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | Calculated logic load ~0.19 A (03_analysis/power_budget.md) |
| Verification_method | Analysis + bench current measurement |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
