---
aliases:
  - "B2B DEC-258"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-258 The computer rail is OFF with no firmware (470k pull-down

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-258` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The computer rail is OFF with no firmware (470k [[Pull-up resistor\|pull-down]] on the switch driver gate). 100 Ohm from the MCU pin and 2.2 uF hold the state for about 0.5 s through a supervisor reset. JP1 solder jumper forces the rail on for bench work and stays open for flight |
| Why | Rev A's Pi switch was fail-on. Here the load is a 25 W computer on a LiPo: plugging in the pack should not start it, and the supervisor must be able to cut it at low voltage so the pack is not run flat. The hold network stops a watchdog reset of the MCU from crashing the computer's file system. Before cutting power the supervisor raises the shutdown-request line and waits (firmware, [[B2B REQ-B2B-009 Before cutting computer power the supervisor raises the\|REQ-B2B-009]]) |
| Sources | [[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]], [[B2B SRC-250 Board 2 rev A design decisions DEC-201..223, findings, CI\|SRC-250]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
