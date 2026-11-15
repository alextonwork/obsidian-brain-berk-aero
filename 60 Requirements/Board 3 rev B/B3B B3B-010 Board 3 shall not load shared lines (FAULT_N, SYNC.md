---
aliases:
  - "B3B B3B-010"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-010 Board 3 shall not load shared lines (FAULT_N, SYNC

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-010` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Board 3 gimbal board\|Board 3]] shall not load shared lines (FAULT_N, [[SYNC link Board 1 to box\|SYNC]], MOTOR_EN) when unpowered; report faults on FAULT_N; capture SYNC (rev A B3-006..008) |
| Source | [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | FAULT_N through a FET, 10k series on SYNC and MOTOR_EN readback, PB14 capture |
| Verification_method | Test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
