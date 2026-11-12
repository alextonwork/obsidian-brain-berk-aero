---
aliases:
  - "B2 FND-203"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-203 WeAct bench STM32G431 boards use PB8PB9 for CAN; Board 2

**Board:** [[Board 2 perception board]]  
**Record:** `FND-203` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Finding | WeAct bench [[STM32G431]] boards use PB8/PB9 for CAN; Board 2 uses PA11/PA12 ([[B2 DEC-205 FDCAN1 on PA11 (RX) PA12 (TX), not PB8PB9; PB8-BOOT0 held\|DEC-205]]) |
| Severity | firmware |
| Disposition | bench firmware must change its FDCAN pin config before testing on Board 2 |
| Status | OPEN (tracked by review thread) |
