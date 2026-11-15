---
aliases:
  - "B3B B3B-003"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-003` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Supply each servo pair with 6.0 V +/-3 % at up to 3.4 A continuous and 6 A for seconds |
| Source | 03_analysis/power_budget.md; [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] |
| Acceptance_criterion | Two TPS566247 rails, 270k/30k (6.00 V), OCL 6-9 A valley ([[B3B DEC-317 Two TPS566247 6 V 6 A synchronous bucks (U9 to VSA for\|DEC-317]]) |
| Verification_method | Analysis + bench load test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
