---
aliases:
  - "B3 UNK-302"
tags:
  - unknown
  - b3
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 UNK-302 Motor lead housing pin order

**Board:** [[Board 3 gimbal board]]  
**Record:** `UNK-302` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Motor lead housing pin order |
| Current value / assumption | Assumed housing pin 1 = red (A-), 2 white (A+), 3 black (B-), 4 brown (B+) per the maker's wire sequence |
| Why it matters | Swapped coils = motor buzzes but does not turn |
| Owner | bro |
| Resolution plan | Check one motor lead against J4 pinout before plugging in (meter: 39 ohm between pins 1-2 and 3-4) |
| Status | OPEN |
