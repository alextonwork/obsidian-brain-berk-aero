---
aliases:
  - "B3B DEC-307"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-307 Capacitor voltage derating le 60 % every ceramic on 5V_IN

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-307` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Capacitor [[Derating\|voltage derating]] ≤ 60 %: every ceramic on 5V_IN, the battery nets (BAT_RAW … VS_IN), the 6 V rails, the switch nodes and QSW_G is 25 V (8.7 V max → 35 %); 3.3 V parts 10 V or more; small caps 50 V. The 100 µF electrolytics are 16 V (54 % at 8.7 V) |
| Why | Same project rule as [[Board 1]] and rev A |
| Sources | [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] sec. 5.3.1; [[B3B SRC-019 Instructions for EEE Parts Selection, Screening\|SRC-019]] (ceramic factor 0.60) |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
