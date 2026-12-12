---
aliases:
  - "B2B VER-REQ-B2B-013-2"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-013-2 check of REQ-B2B-013 Live stock on every assembled line

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-013 Manufacturable at JLCPCB 4-layer JLC04161H-7628, KiCad 10|REQ-B2B-013]]-2` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-013 Manufacturable at JLCPCB 4-layer JLC04161H-7628, KiCad 10\|REQ-B2B-013]] |
| Check | Live stock on every assembled line |
| Kind | executed (LCSC API 2026-11-29) |
| Result | PASS except J2 (0) and [[STM32G071RB\|STM32]] (44): [[B2B DEC-269 Stock-driven choices (LCSC 2026-11-29, JLC 2026-11-30) 330\|DEC-269]] |
| Evidence | fab/jlc_pcba.py |
