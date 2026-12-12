---
aliases:
  - "B2B DEC-269"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-269 Stock-driven choices (LCSC 2026-11-29, JLC 2026-11-30) 330

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-269` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Stock-driven choices (LCSC 2026-11-29, JLC 2026-11-30): 330 Ohm is YAGEO RC0603FR-07330RL (C105881) because the usual C23138 shows 0; J2 SM08B-GHS-TB (C265111) shows 0 at LCSC and 1 at JLC, so J2 is hand-soldered and left out of the JLC files; [[STM32G431\|STM32G431CBT6]] (C529355) shows 44 at LCSC and 283 at JLC (JLC figure is a 2026-11-02 snapshot), enough for a 2 to 5 board run, re-check at order time |
| Why | Bro's standing rule: check live stock on every line before hand-off |
| Sources | [[B2B SRC-264 LCSC product API (wmsc.lcsc.com product detail) per BOM\|SRC-264]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
