---
aliases:
  - "B3B DEC-309"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-309 carried from rev A) Board 1 link J2 = JST-GH SM08B-GHS-TB

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-309` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | (carried from rev A) [[Board 1]] link J2 = JST-GH SM08B-GHS-TB with J_SIG2's pin order; logic power J1 = Micro-Fit 43045-0400 with J_PWR2's order. [[SYNC link Board 1 to box\|SYNC]] and MOTOR_EN readback through 10k; FAULT_N pulled low by a 2N7002. J1 now carries logic only (~0.2 A) |
| Why | Straight-through harness; an unpowered [[Board 3 gimbal board\|Board 3]] cannot clamp FAULT_N |
| Sources | [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]]; [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] sec. 4 |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
