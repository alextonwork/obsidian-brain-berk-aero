---
aliases:
  - "B1 CHG-001"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-001 Teardrops

**Board:** [[Board 1]]  
**Record:** `CHG-001` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** REV-B r31.
- **Change:** 473 teardrop [[Copper pour|zones]] added (`rework/scripts/teardrops.py`).
- **Checks executed:** [[DRC]] 0/0.
- **Not executed:** [[KiCad 7 versus KiCad 10|KiCad 10]] load ([[B1 UNK-010 KiCad 10 shows the scripted teardrops|UNK-010]]).
- **Invalidates:** nothing electrical. The copper area changed, so the earlier DRC report was replaced.
