---
aliases:
  - "B3 DEC-312"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-312 Layout 90 x 56 mm, M3 holes in the corners. Power and the

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-312` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Layout: 90 x 56 mm, [[Mounting holes\|M3 holes]] in the corners. Power and the [[Board 1]] link on the left edge, SWD on the right edge, motor + encoder connector pairs for channels 1-2 on the top edge and 3-4 on the bottom edge, each driver right behind its motor connector and each ESD array right behind its encoder connector. All parts on the top side |
| Why | Short motor and cable runs; one side for stencil + hot-plate assembly like Board 1. Connectors are surface-mount at the edge, so [[MLCC\|ceramic capacitors]] are kept away from connector mating force |
| Sources | [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] sec. 3 (board-level handling: [[Flex crack\|flex cracks]] from connector attachment, probing, handling); [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 2.1; [[ECSS-Q-ST-70-61C High reliability assembly\|SRC-015]] (staking of heavy parts: C1) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
