---
aliases:
  - "B2B UNK-253"
tags:
  - unknown
  - b2b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B UNK-253 XT30 polarity of the real J7J8 parts and of the battery lead

**Board:** [[Board 2 rev B perception board]]  
**Record:** `UNK-253` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | [[Arming plug\|XT30]] polarity of the real J7/J8 parts and of the battery lead |
| Assumption used | [[KiCad 7 versus KiCad 10\|KiCad]] footprint: pad 1 (square) = minus, pad 2 = plus; silkscreen marks + and - |
| How to close | meter the pack plug against the silkscreen before the first plug-in; first power-up from a [[Current limiting\|current-limited]] bench supply |
| Owner | bro |
| Status | OPEN |
