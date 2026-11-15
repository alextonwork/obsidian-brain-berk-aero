---
aliases:
  - "B3B UNK-B05"
tags:
  - unknown
  - b3b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B UNK-B05 XT30 polarity

**Board:** [[Board 3 rev B servo board]]  
**Record:** `UNK-B05` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | [[Arming plug\|XT30]] polarity |
| Current value / assumption | [[Footprint]] pin 1 (square) = '-' = GND, pin 2 = '+' = BAT_RAW, per the [[KiCad 7 versus KiCad 10\|KiCad]] footprint [[Silkscreen\|silk]] |
| Why it matters | A reversed battery is blocked by Q2 but nothing runs |
| Owner | bro |
| Resolution plan | Meter the plug against the battery lead before first power; Q2 blocks a mistake |
| Status | OPEN |
