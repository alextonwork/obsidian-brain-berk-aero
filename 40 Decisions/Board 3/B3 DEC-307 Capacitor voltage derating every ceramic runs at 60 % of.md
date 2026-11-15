---
aliases:
  - "B3 DEC-307"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-307 Capacitor voltage derating every ceramic runs at 60 % of

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-307` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Capacitor [[Derating\|voltage derating]]: every ceramic runs at 60 % of rating or less, with VMOT counted at the 8 V boost option. VMOT and 5V_IN ceramics are 25 V; 3.3 V bulk is 10 V; 100 nF / 4.7 nF / 27 pF are 50 V. The 100 µF input electrolytic is 16 V |
| Why | NASA-STD-8739.10 asks for a derating rule for every part type; EEE-INST-002 ceramic factor 0.60 is the project's existing number ([[Board 1]]) |
| Sources | [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] sec. 5.3.1; [[B3 SRC-019 Instructions for EEE Parts Selection, Screening\|SRC-019]] (C1 ceramic derating 0.60) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
