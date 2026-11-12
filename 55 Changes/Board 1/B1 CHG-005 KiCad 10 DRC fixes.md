---
aliases:
  - "B1 CHG-005"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-005 KiCad 10 DRC fixes

**Board:** [[Board 1]]  
**Record:** `CHG-005` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** r33. **Result:** r34. Fixes [[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7|FND-019]].
- **Change:** the [[TPS2557|U12]]/U13 exposed-pad GND [[Via|vias]] now use a solid [[Copper pour|zone]] connection (they had 1 thermal spoke); TP7 moved 0.12 mm right and the CHG_INT_N track beside it 0.18 mm right, so the R8 and TP7 [[Courtyard|courtyards]] no longer touch.
- **Checks executed ([[KiCad 7 versus KiCad 10|KiCad 7]].0.11):** [[DRC]] 0 errors, 0 unconnected; netlist vs PCB 0 differences.
- **Not executed:** KiCad 10 DRC re-run (bro).
