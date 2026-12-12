---
aliases:
  - "B2B FND-260"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-260 Review R2 1k on the lines this board drives into the header

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-260` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Finding | Review R2: 1k on the lines this board drives into the header (R25 UART to the computer, R29 shutdown request) gives 2.64 V against a 2.15 V threshold: thin margin; TI asks for a driver of at least 2 mA |
| Severity | medium (should-fix, value only) |
| Disposition | R25 and R29 changed to 330 Ohm. R26 and R27 (lines the computer drives) stay 1k |
| Status | CLOSED 2026-11-30 (review thread, delegated by bro): values re-checked on the 279b764 board |
