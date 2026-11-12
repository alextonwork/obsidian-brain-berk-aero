---
aliases:
  - "B2 DEC-212"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-212 Ceramic caps rated = 16 V on 5 V nets (25 V where the size

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-212` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Ceramic caps rated >= 16 V on 5 V nets (25 V where the size allows), >= 10 V on 3.3 V nets; [[C0G dielectric\|C0G]] for crystal caps |
| Why | [[Derating]] must be specified; EEE-INST-002 ceramic derating 0.60 class: 5.5 V max / 16 V = 0.34 |
| Sources | [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] (5.3.1), [[B2 SRC-019 Instructions for EEE Parts Selection, Screening\|SRC-019]] (C1 Table 4) |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
