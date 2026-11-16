---
aliases:
  - "B3B UNK-B03"
tags:
  - unknown
  - b3b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B UNK-B03 Mounting holes

**Board:** [[Board 3 rev B servo board]]  
**Record:** `UNK-B03` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | [[Mounting holes]] |
| Current value / assumption | M3 holes at the corners (x 21 and 154.4 mm, 3.6 mm from the long edges) are final ([[B3B DEC-323 Freeze the mechanical interface as drawn in 66277e5 M3\|DEC-323]], bro 2026-11-15; were placeholders) |
| Why it matters | Hunter has not set standoff locations yet |
| Owner | Hunter via bro |
| Resolution plan | Move H1-H4 when the bay drawing exists; holes are FIXED in [[Board generator pipeline\|gen_pcb.py]] |
| Status | OPEN |
