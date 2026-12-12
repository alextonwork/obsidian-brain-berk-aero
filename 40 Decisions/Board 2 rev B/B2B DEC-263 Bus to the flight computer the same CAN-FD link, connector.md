---
aliases:
  - "B2B DEC-263"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-263 Bus to the flight computer the same CAN-FD link, connector

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-263` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Bus to the [[Board 1\|flight computer]]: the same CAN-FD link, connector and pinout as rev A. The computer talks to the supervisor over UART; the supervisor puts hazard estimates on CAN with a confidence value and a [[SYNC link Board 1 to box\|SYNC]]-based timestamp. Board 1 keeps control authority and range-checks every value. No actuator command comes from this board |
| Why | A vision computer can hang, restart or be wrong. If it sent control inputs, a frozen frame would steer the vehicle. As estimates, a stale or implausible message is dropped and Board 1 flies on its own sensors. No Board 1 hardware change is needed |
| Sources | [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]], [[B2B SRC-250 Board 2 rev A design decisions DEC-201..223, findings, CI\|SRC-250]], [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
