---
aliases:
  - "B3B UNK-B01"
tags:
  - unknown
  - b3b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B UNK-B01 Servo model

**Board:** [[Board 3 rev B servo board]]  
**Record:** `UNK-B01` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Servo model |
| Current value / assumption | Assumed standard-size digital servo rated 6 V, <= 1.7 A continuous and <= 3 A stalled each |
| Why it matters | Sets the rail current and fuse sizing; a 7.4 V-only HV servo would be under-driven at 6 V |
| Owner | bro / mech team |
| Resolution plan | Pick the servo; check its stall current <= 3 A at 6 V and that it accepts 6 V. If an HV servo is chosen, [[Feedback divider\|FB divider]] can move to 7.0 V (320k/30k per [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] Table 8-2) |
| Status | OPEN |
