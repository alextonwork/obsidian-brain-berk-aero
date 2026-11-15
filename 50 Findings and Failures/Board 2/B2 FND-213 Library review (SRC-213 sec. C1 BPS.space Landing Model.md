---
aliases:
  - "B2 FND-213"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-213 Library review (SRC-213 sec. C1 BPS.space Landing Model

**Board:** [[Board 2 perception board]]  
**Record:** `FND-213` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Finding | Library review ([[B2 SRC-213 Video transcript excerpts rocket flight computers and test\|SRC-213]] sec. C1 BPS.space Landing Model Rockets Ep. 3 ts 466-497): socketed / non-soldered parts can break contact under flight vibration and shock. On Board 2 this is the Pi microSD (friction slot) and the Pi on its 2x20 socket |
| Severity | assembly + firmware, no PCB change |
| Disposition | Pi clamped by 4x M2.5 standoffs in its own holes ([[B2 DEC-215 Pi Zero 2 WH (pre-soldered header) mounted face-down on a\|DEC-215]]) with threadlocker; tape the microSD in; Pi is non-critical ([[Board 1]] owns flight), Pi should log to RAM/flash and copy to SD after landing; [[STM32G071RB\|STM32]] power-cycles a hung Pi ([[B2 REQ-B2-006 STM32 can cut and restore Pi 5 V (power-cycle on missed\|REQ-B2-006]]) |
| Status | OPEN (bench / assembly) |
