---
aliases:
  - "B2B FND-259"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-259 Review R1 the SYNC copy to the computer went through 10k

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-259` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Finding | Review R1: the [[SYNC link Board 1 to box\|SYNC]] copy to the computer went through 10k (R22). The kit's 40-pin header input is a TXB0108 that holds its pin through about 4 kOhm, so the header would sit near 0.9 V, under the 2.15 V high threshold: the computer would never see SYNC |
| Severity | high (must-fix before order, value only) |
| Disposition | R22 changed to 330 Ohm in [[Board generator pipeline\|design.py]], schematic, board value text and [[BOM]] ([[B2B DEC-264 Computer link J9 (JST-GH 7-pin) UART both ways, heartbeat\|DEC-264]] amended, [[B2B SRC-267 Output current GPIO Orin Nano dev kit (forum thread) the\|SRC-267]]). No copper change |
| Status | CLOSED 2026-11-30 (review thread, delegated by bro): values re-checked on the 279b764 board |
