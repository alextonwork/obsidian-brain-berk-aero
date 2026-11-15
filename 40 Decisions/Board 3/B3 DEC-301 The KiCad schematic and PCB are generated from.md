---
aliases:
  - "B3 DEC-301"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-301 The KiCad schematic and PCB are generated from

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-301` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | The [[KiCad 7 versus KiCad 10\|KiCad]] schematic and PCB are generated from `board3/gen/design.py` ([[Board generator pipeline\|netlist as code]]), with the same generator pipeline as [[LC1]] (gen_sch.py, gen_pcb.py, route.py with [[Freerouting\|Freerouting 1.9]]). `check_net.py` compares the KiCad netlist export with design.py |
| Why | One reviewed source for every connection; regenerating cannot drift from it. Same tooling already reviewed on LC1 |
| Sources | [[B3 SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]] ([[VTVL avionics system\|VTVL]] spec, Board 3 scope); [[B3 SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] ([[Board 1]] interface) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
